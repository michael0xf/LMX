# Spatial audio

Spatial audio — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Spatial processing relates a source's position and direction to the listener. Attenuation, directionality and Doppler settings determine changes in gain and pitch; geometry must use a common coordinate system.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L918) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-spatial"></a>
## Spatial audio


<a id="family-audio-gain"></a>
### Gain and panning

**Arguments:** `pan_0_to_1` — Music pan: 0 is left, 1 is right, 0.5 is center.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1110)

  **Call shape [`cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1110):**

  ```lm2
  audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
  ```

  <a id="worked-capi_b76b4c8473298edc"></a>
  **LMX example · `cs_set_global_pan`**

  Place the sound at the centre of the stereo field.

  ```lm2
  float: left := 0.0, right := 1.0
  audio\cute_sound\cs_set_global_pan((left + right) / 2.0)
  ```

  Position 0.5 is halfway between the two extremes.

  **Implementation in header:** [cute_sound.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1160) · [LMX adapter: audio.lm2:1106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1106)

  Source: [cute_sound.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-212) · [LMX adapter: audio.lm2:1106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1106)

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

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1019)

  **Call shape [`cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1019):**

  ```lm2
  audio\cute_sound\cs_sound_get_pan(input_sound)
  ```

  <a id="worked-capi_2f4fc24a5d806b69"></a>
  **LMX example · `cs_sound_get_pan`**

  Measure how far the result of `cs_sound_get_pan` lies from `reference`.

  ```lm2
  float:
      observed := audio\cute_sound\cs_sound_get_pan(sound)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [cute_sound.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2330) · [LMX adapter: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

  Source: [cute_sound.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-328) · [LMX adapter: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2f4fc24a5d806b69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1230)

  **Call shape [`cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1230):**

  ```lm2
  audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2373) · [LMX adapter: audio.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1223)

  Source: [cute_sound.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-333) · [LMX adapter: audio.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1223)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_af8da3a693df7024).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53547)

  **Call shape [`ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53547):**

  ```lm2
  audio\miniaudio\ma_sound_get_attenuation_model(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79321) · [LMX adapter: audio.lm2:53541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53541)

  Source: [miniaudio.h:11445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11445) · [LMX adapter: audio.lm2:53541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53541) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53541)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b723270316d07cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46610)

  **Call shape [`ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46610):**

  ```lm2
  audio\miniaudio\ma_sound_get_cone(input_pSound input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447) · [LMX adapter: audio.lm2:46601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46601)

  Source: [miniaudio.h:11459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11459) · [LMX adapter: audio.lm2:46601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46601) · [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447) · [LMX adapter: audio.lm2:46601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46601)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2dbd98a6b6efb0db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53637)

  **Call shape [`ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53637):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79285) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  Source: [miniaudio.h:11441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11441) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cce8a8f37e4ad9a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53483)

  **Call shape [`ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53483):**

  ```lm2
  audio\miniaudio\ma_sound_get_directional_attenuation_factor(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79495) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11463) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773bd4c043ec8a60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53489)

  **Call shape [`ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53489):**

  ```lm2
  audio\miniaudio\ma_sound_get_doppler_factor(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79477) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11461) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8bb820ff213efbc8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53519)

  **Call shape [`ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53519):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79137) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11427) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a8196153d797637).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53585)

  **Call shape [`ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53585):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan_mode(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79155) · [LMX adapter: audio.lm2:53579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53579)

  Source: [miniaudio.h:11429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11429) · [LMX adapter: audio.lm2:53579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53579) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53579)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c13395f9df238e47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53649)

  **Call shape [`ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53649):**

  ```lm2
  audio\miniaudio\ma_sound_get_position(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79267) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  Source: [miniaudio.h:11439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11439) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eac624510cc8f760).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53595)

  **Call shape [`ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53595):**

  ```lm2
  audio\miniaudio\ma_sound_get_positioning(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79339) · [LMX adapter: audio.lm2:53589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53589)

  Source: [miniaudio.h:11447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11447) · [LMX adapter: audio.lm2:53589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53589) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53589)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8f512d7d72f1f7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53655)

  **Call shape [`ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53655):**

  ```lm2
  audio\miniaudio\ma_sound_get_velocity(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79303) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  Source: [miniaudio.h:11443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11443) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a317f64e154886c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53750)

  **Call shape [`ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53750):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_attenuation_model(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80028) · [LMX adapter: audio.lm2:53744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53744)

  Source: [miniaudio.h:11517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11517) · [LMX adapter: audio.lm2:53744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53744) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53744)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d1d89040ffa5c443).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46571)

  **Call shape [`ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46571):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_cone(input_pGroup input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:80098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80098) · [LMX adapter: audio.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46562)

  Source: [miniaudio.h:11531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11531) · [LMX adapter: audio.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46562) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46562)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b7286e74803926ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53822)

  **Call shape [`ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53822):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80008) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  Source: [miniaudio.h:11513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11513) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0d2a58729ef9e703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53686)

  **Call shape [`ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53686):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_directional_attenuation_factor(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80118) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11535) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc5e3c2ebb0b7143).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53692)

  **Call shape [`ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53692):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_doppler_factor(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80108) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11533) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_02e8ca186de5bda6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53722)

  **Call shape [`ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53722):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79938) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11499) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5101d57d7e7e528).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53776)

  **Call shape [`ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53776):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan_mode(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79948) · [LMX adapter: audio.lm2:53770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53770)

  Source: [miniaudio.h:11501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11501) · [LMX adapter: audio.lm2:53770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53770) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53770)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_708d54b40d5af4a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53834)

  **Call shape [`ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53834):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_position(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79998) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  Source: [miniaudio.h:11511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11511) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d7fd477cf8f010b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53786)

  **Call shape [`ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53786):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_positioning(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80038) · [LMX adapter: audio.lm2:53780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53780)

  Source: [miniaudio.h:11519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11519) · [LMX adapter: audio.lm2:53780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53780) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53780)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94971a97c24b60da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53840)

  **Call shape [`ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53840):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_velocity(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80018) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  Source: [miniaudio.h:11515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11515) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b6accbaee33bc6c2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53766)

  **Call shape [`ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53766):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_spatialization_enabled(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79968) · [LMX adapter: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53754)

  Source: [miniaudio.h:11505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11505) · [LMX adapter: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53754) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53754)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a342486f47f8cf7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51623)

  **Call shape [`ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51623):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_attenuation_model(input_pGroup input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51616)

  Source: [miniaudio.h:11516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11516) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51616) · [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51616)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d0b1bd8b274d343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51549)

  **Call shape [`ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51549):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_cone(input_pGroup input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093) · [LMX adapter: audio.lm2:51540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51540)

  Source: [miniaudio.h:11530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11530) · [LMX adapter: audio.lm2:51540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51540) · [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093) · [LMX adapter: audio.lm2:51540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bf20cb0f0c0b5225).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51562)

  **Call shape [`ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51562):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_direction(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:80003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80003) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553)

  Source: [miniaudio.h:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11512) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_23ebaf1ae4af310b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51435)

  **Call shape [`ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51435):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_directional_attenuation_factor(input_pGroup input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113) · [LMX adapter: audio.lm2:51428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51428)

  Source: [miniaudio.h:11534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11534) · [LMX adapter: audio.lm2:51428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51428) · [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113) · [LMX adapter: audio.lm2:51428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51428)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_388edd3173991910).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51446)

  **Call shape [`ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51446):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_doppler_factor(input_pGroup input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103) · [LMX adapter: audio.lm2:51439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51439)

  Source: [miniaudio.h:11532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11532) · [LMX adapter: audio.lm2:51439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51439) · [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103) · [LMX adapter: audio.lm2:51439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51439)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2e4762f250a482a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51501)

  **Call shape [`ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51501):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan(input_pGroup input_pan)
  ```

  **Implementation in header:** [miniaudio.h:79933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79933) · [LMX adapter: audio.lm2:51494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51494)

  Source: [miniaudio.h:11498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11498) · [LMX adapter: audio.lm2:51494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51494) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1065500386bffa2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51647)

  **Call shape [`ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51647):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan_mode(input_pGroup input_panMode)
  ```

  **Implementation in header:** [miniaudio.h:79943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79943) · [LMX adapter: audio.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51640)

  Source: [miniaudio.h:11500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11500) · [LMX adapter: audio.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51640) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51640)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d4601eb5b39e4a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51571)

  **Call shape [`ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51571):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_position(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79993) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553)

  Source: [miniaudio.h:11510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11510) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2d7f3b06a31fc7ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51660)

  **Call shape [`ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51660):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_positioning(input_pGroup input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:80033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80033) · [LMX adapter: audio.lm2:51652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51652)

  Source: [miniaudio.h:11518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11518) · [LMX adapter: audio.lm2:51652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51652) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51652)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a7751fc2b8e1c70).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51635)

  **Call shape [`ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51635):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_spatialization_enabled(input_pGroup input_enabled)
  ```

  **Implementation in header:** [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963) · [LMX adapter: audio.lm2:51628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51628)

  Source: [miniaudio.h:11504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11504) · [LMX adapter: audio.lm2:51628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51628) · [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963) · [LMX adapter: audio.lm2:51628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51628)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_588ceea65b0b2bcf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51580)

  **Call shape [`ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51580):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_velocity(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:80013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80013) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553)

  Source: [miniaudio.h:11514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11514) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51553)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_774d7582612229dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53575)

  **Call shape [`ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53575):**

  ```lm2
  audio\miniaudio\ma_sound_is_spatialization_enabled(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79195) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  Source: [miniaudio.h:11433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11433) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b005d9caf0a53f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51725)

  **Call shape [`ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51725):**

  ```lm2
  audio\miniaudio\ma_sound_set_attenuation_model(input_pSound input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312) · [LMX adapter: audio.lm2:51718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51718)

  Source: [miniaudio.h:11444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11444) · [LMX adapter: audio.lm2:51718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51718) · [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312) · [LMX adapter: audio.lm2:51718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4502218039b860c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51326)

  **Call shape [`ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51326):**

  ```lm2
  audio\miniaudio\ma_sound_set_cone(input_pSound input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438) · [LMX adapter: audio.lm2:51317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51317)

  Source: [miniaudio.h:11458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11458) · [LMX adapter: audio.lm2:51317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51317) · [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438) · [LMX adapter: audio.lm2:51317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51317)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f83cd270cf52b45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51339)

  **Call shape [`ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51339):**

  ```lm2
  audio\miniaudio\ma_sound_set_direction(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79276) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330)

  Source: [miniaudio.h:11440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11440) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1154da2a655f6808).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51199)

  **Call shape [`ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51199):**

  ```lm2
  audio\miniaudio\ma_sound_set_directional_attenuation_factor(input_pSound input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486) · [LMX adapter: audio.lm2:51192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51192)

  Source: [miniaudio.h:11462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11462) · [LMX adapter: audio.lm2:51192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51192) · [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486) · [LMX adapter: audio.lm2:51192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51192)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93a493f9b20454fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51210)

  **Call shape [`ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51210):**

  ```lm2
  audio\miniaudio\ma_sound_set_doppler_factor(input_pSound input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468) · [LMX adapter: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51203)

  Source: [miniaudio.h:11460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11460) · [LMX adapter: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51203) · [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468) · [LMX adapter: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d7ce3c6958b31c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51265)

  **Call shape [`ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51265):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan(input_pSound input_pan)
  ```

  **Implementation in header:** [miniaudio.h:79128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79128) · [LMX adapter: audio.lm2:51258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51258)

  Source: [miniaudio.h:11426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11426) · [LMX adapter: audio.lm2:51258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51258) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51258)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17dc83d346219229).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51760)

  **Call shape [`ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51760):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan_mode(input_pSound input_panMode)
  ```

  **Implementation in header:** [miniaudio.h:79146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79146) · [LMX adapter: audio.lm2:51753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51753)

  Source: [miniaudio.h:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11428) · [LMX adapter: audio.lm2:51753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51753) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51753)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e6abc972df15d1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51348)

  **Call shape [`ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51348):**

  ```lm2
  audio\miniaudio\ma_sound_set_position(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79258) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330)

  Source: [miniaudio.h:11438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11438) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c85ede509dfa6dec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51773)

  **Call shape [`ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51773):**

  ```lm2
  audio\miniaudio\ma_sound_set_positioning(input_pSound input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:79330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79330) · [LMX adapter: audio.lm2:51765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51765)

  Source: [miniaudio.h:11446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11446) · [LMX adapter: audio.lm2:51765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51765) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51765)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d7d378a8247cc7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51737)

  **Call shape [`ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51737):**

  ```lm2
  audio\miniaudio\ma_sound_set_spatialization_enabled(input_pSound input_enabled)
  ```

  **Implementation in header:** [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186) · [LMX adapter: audio.lm2:51730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51730)

  Source: [miniaudio.h:11432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11432) · [LMX adapter: audio.lm2:51730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51730) · [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186) · [LMX adapter: audio.lm2:51730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51730)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2e33e4b2a6b8b26e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51357)

  **Call shape [`ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51357):**

  ```lm2
  audio\miniaudio\ma_sound_set_velocity(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79294) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330)

  Source: [miniaudio.h:11442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11442) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51330)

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

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43942)

  Helper for determining whether or not a channel is present in the given channel map.

  **Call shape [`ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43942):**

  ```lm2
  audio\miniaudio\ma_channel_map_contains_channel_position(input_channels input_pChannelMap input_channelPosition)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The channel map buffer must have a capacity of at least `channels`.

  </details>

  **Implementation in header:** [miniaudio.h:58104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58104) · [LMX adapter: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43931)

  Source: [miniaudio.h:5782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5782) · [LMX adapter: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43931) · [miniaudio.h:5787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5787) · [LMX adapter: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43931)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2fec6b1672d9413).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43961)

  Find a channel position in the given channel map. Returns MA_TRUE if the channel is found; MA_FALSE otherwise. The index of the channel is output to `pChannelIndex`.

  **Call shape [`ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43961):**

  ```lm2
  audio\miniaudio\ma_channel_map_find_channel_position(input_channels input_pChannelMap input_channelPosition input_pChannelIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The channel map buffer must have a capacity of at least `channels`.

  </details>

  **Implementation in header:** [miniaudio.h:58109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58109) · [LMX adapter: audio.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43947)

  Source: [miniaudio.h:5789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5789) · [LMX adapter: audio.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43947) · [miniaudio.h:5795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5795) · [LMX adapter: audio.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43947)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d8b74270b8b015f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L40871)

  Retrieves a human readable version of a channel position.

  **Call shape [`ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L40871):**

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

  **Implementation in header:** [miniaudio.h:58169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58169) · [LMX adapter: audio.lm2:40865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40865)

  Source: [miniaudio.h:5806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5806) · [LMX adapter: audio.lm2:40865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40865) · [miniaudio.h:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5809) · [LMX adapter: audio.lm2:40865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40865)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f1541dc58a1e028).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43225)

  **Call shape [`ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43225):**

  ```lm2
  audio\miniaudio\ma_panner_config_init(input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277) · [LMX adapter: audio.lm2:43218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43218)

  Source: [miniaudio.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5090) · [LMX adapter: audio.lm2:43218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43218) · [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277) · [LMX adapter: audio.lm2:43218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2d142388f417499).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L53344)

  **Call shape [`ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L53344):**

  ```lm2
  audio\miniaudio\ma_panner_get_mode(input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51455) · [LMX adapter: audio.lm2:53338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53338)

  Source: [miniaudio.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5104) · [LMX adapter: audio.lm2:53338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53338) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:53338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53338)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acd4e269377cdfb9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53334)

  **Call shape [`ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53334):**

  ```lm2
  audio\miniaudio\ma_panner_get_pan(input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51473) · [LMX adapter: audio.lm2:53328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53328)

  Source: [miniaudio.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5106) · [LMX adapter: audio.lm2:53328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53328) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:53328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53328)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_079d39a3ad42c0ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L46317)

  **Call shape [`ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L46317):**

  ```lm2
  audio\miniaudio\ma_panner_init(input_pConfig input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51291) · [LMX adapter: audio.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46308)

  Source: [miniaudio.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5101) · [LMX adapter: audio.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46308) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46308)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c1125d7f9bf738f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50006)

  **Call shape [`ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50006):**

  ```lm2
  audio\miniaudio\ma_panner_process_pcm_frames(input_pPanner input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420) · [LMX adapter: audio.lm2:49992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49992)

  Source: [miniaudio.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5102) · [LMX adapter: audio.lm2:49992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49992) · [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420) · [LMX adapter: audio.lm2:49992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49992)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39a00eaaa2cccfbf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49987)

  **Call shape [`ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49987):**

  ```lm2
  audio\miniaudio\ma_panner_set_mode(input_pPanner input_mode)
  ```

  **Implementation in header:** [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446) · [LMX adapter: audio.lm2:49980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49980)

  Source: [miniaudio.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5103) · [LMX adapter: audio.lm2:49980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49980) · [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446) · [LMX adapter: audio.lm2:49980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49980)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab568f8c76eaac53).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49975)

  **Call shape [`ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49975):**

  ```lm2
  audio\miniaudio\ma_panner_set_pan(input_pPanner input_pan)
  ```

  **Implementation in header:** [miniaudio.h:51464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51464) · [LMX adapter: audio.lm2:49968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49968)

  Source: [miniaudio.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5105) · [LMX adapter: audio.lm2:49968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49968) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:49968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49968)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8203ea9afe1772c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L45197)

  **Call shape [`ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L45197):**

  ```lm2
  audio\miniaudio\ma_engine_find_closest_listener(input_pEngine input_absolutePosX input_absolutePosY input_absolutePosZ)
  ```

  **Implementation in header:** [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364) · [LMX adapter: audio.lm2:45187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45187)

  Source: [miniaudio.h:11387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11387) · [LMX adapter: audio.lm2:45187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45187) · [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364) · [LMX adapter: audio.lm2:45187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45187)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae33d21dcffebe79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L53093)

  **Call shape [`ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L53093):**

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

  **Implementation in header:** [miniaudio.h:78355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78355) · [LMX adapter: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53081)

  Source: [miniaudio.h:11386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11386) · [LMX adapter: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53081) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d741bd2febb61f89).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45259)

  **Call shape [`ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45259):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_cone(input_pEngine input_listenerIndex input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452) · [LMX adapter: audio.lm2:45248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45248)

  Source: [miniaudio.h:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11395) · [LMX adapter: audio.lm2:45248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45248) · [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452) · [LMX adapter: audio.lm2:45248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45248)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6cb0db50a8ac2bfa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L45222)

  **Call shape [`ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L45222):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_direction(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  Source: [miniaudio.h:11391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11391) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214) · [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_97c6572ac724f9c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L45229)

  **Call shape [`ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L45229):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_position(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  Source: [miniaudio.h:11389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11389) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214) · [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_314be0b86efa28b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45236)

  **Call shape [`ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45236):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_velocity(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  Source: [miniaudio.h:11393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11393) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214) · [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a78994b87f7ae6c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45243)

  **Call shape [`ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45243):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_world_up(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  Source: [miniaudio.h:11397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11397) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214) · [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482) · [LMX adapter: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4accfe915e0cc20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45210)

  **Call shape [`ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45210):**

  ```lm2
  audio\miniaudio\ma_engine_listener_is_enabled(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500) · [LMX adapter: audio.lm2:45202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45202)

  Source: [miniaudio.h:11399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11399) · [LMX adapter: audio.lm2:45202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45202) · [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500) · [LMX adapter: audio.lm2:45202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45202)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f45c476a014b171f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48250)

  **Call shape [`ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48250):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_cone(input_pEngine input_listenerIndex input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443) · [LMX adapter: audio.lm2:48239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48239)

  Source: [miniaudio.h:11394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11394) · [LMX adapter: audio.lm2:48239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48239) · [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443) · [LMX adapter: audio.lm2:48239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48239)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8abf044abf7869d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48265)

  **Call shape [`ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48265):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_direction(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  Source: [miniaudio.h:11390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11390) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254) · [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775d2ce4a74578c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48309)

  **Call shape [`ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48309):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_enabled(input_pEngine input_listenerIndex input_isEnabled)
  ```

  **Implementation in header:** [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491) · [LMX adapter: audio.lm2:48300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48300)

  Source: [miniaudio.h:11398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11398) · [LMX adapter: audio.lm2:48300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48300) · [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491) · [LMX adapter: audio.lm2:48300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48300)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8a5f4fa8d5e4211a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48275)

  **Call shape [`ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48275):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_position(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  Source: [miniaudio.h:11388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11388) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254) · [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_baf56f70438259d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48285)

  **Call shape [`ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48285):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_velocity(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  Source: [miniaudio.h:11392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11392) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254) · [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe8667a9570c1ab3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48295)

  **Call shape [`ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48295):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_world_up(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

  Source: [miniaudio.h:11396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11396) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254) · [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473) · [LMX adapter: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48254)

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

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53643)

  **Call shape [`ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53643):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction_to_listener(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79239) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  Source: [miniaudio.h:11437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11437) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ca73dbab0fde1b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53605)

  **Call shape [`ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53605):**

  ```lm2
  audio\miniaudio\ma_sound_get_listener_index(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79222) · [LMX adapter: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53599)

  Source: [miniaudio.h:11436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11436) · [LMX adapter: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53599) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53599)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a91d943b2c7e83d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53611)

  **Call shape [`ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53611):**

  ```lm2
  audio\miniaudio\ma_sound_get_pinned_listener_index(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79213) · [LMX adapter: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53599)

  Source: [miniaudio.h:11435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11435) · [LMX adapter: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53599) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53599)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd8890ac99efa8ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53828)

  **Call shape [`ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53828):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction_to_listener(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79988) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  Source: [miniaudio.h:11509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11509) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a1749ab15da54f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53796)

  **Call shape [`ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53796):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_listener_index(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79983) · [LMX adapter: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53790)

  Source: [miniaudio.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11508) · [LMX adapter: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53790) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53790)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0f1836066f14654).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53802)

  **Call shape [`ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53802):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pinned_listener_index(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79978) · [LMX adapter: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53790)

  Source: [miniaudio.h:11507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11507) · [LMX adapter: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53790) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53790)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6948b25c30b56578).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51672)

  **Call shape [`ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51672):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pinned_listener_index(input_pGroup input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973) · [LMX adapter: audio.lm2:51665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51665)

  Source: [miniaudio.h:11506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11506) · [LMX adapter: audio.lm2:51665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51665) · [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973) · [LMX adapter: audio.lm2:51665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51665)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a9643dde75c98162).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51800)

  **Call shape [`ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51800):**

  ```lm2
  audio\miniaudio\ma_sound_set_pinned_listener_index(input_pSound input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204) · [LMX adapter: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51793)

  Source: [miniaudio.h:11434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11434) · [LMX adapter: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51793) · [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204) · [LMX adapter: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51793)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_df7628aaff151465).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42777)

  **Call shape [`ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42777):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_config_init(input_channelsOut)
  ```

  **Implementation in header:** [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945) · [LMX adapter: audio.lm2:42772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42772)

  Source: [miniaudio.h:5185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5185) · [LMX adapter: audio.lm2:42772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42772) · [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945) · [LMX adapter: audio.lm2:42772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42772)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78365e9d774232a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54945)

  **Call shape [`ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54945):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_channel_map(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52100) · [LMX adapter: audio.lm2:54939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54939)

  Source: [miniaudio.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5205) · [LMX adapter: audio.lm2:54939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54939) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:54939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54939)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e10b865fbace0e57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46765)

  **Call shape [`ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46765):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_cone(input_pListener input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120) · [LMX adapter: audio.lm2:46756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46756)

  Source: [miniaudio.h:5207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5207) · [LMX adapter: audio.lm2:46756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46756) · [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120) · [LMX adapter: audio.lm2:46756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46756)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4901168c56cec579).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53986)

  **Call shape [`ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53986):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_direction(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52166) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  Source: [miniaudio.h:5211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5211) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b534c02af444b57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46751)

  **Call shape [`ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46751):**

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

  **Implementation in header:** [miniaudio.h:51993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51993) · [LMX adapter: audio.lm2:46742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46742)

  Source: [miniaudio.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5201) · [LMX adapter: audio.lm2:46742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46742) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5183) · [LMX adapter: audio.lm2:46742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46742)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ab380350d17bf52).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53992)

  **Call shape [`ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53992):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_position(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52148) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  Source: [miniaudio.h:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5209) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86f1f8d504d0a7b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53966)

  **Call shape [`ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53966):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_speed_of_sound(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52202) · [LMX adapter: audio.lm2:53960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53960)

  Source: [miniaudio.h:5215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5215) · [LMX adapter: audio.lm2:53960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53960) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aa430bef239d0bab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53998)

  **Call shape [`ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53998):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_velocity(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52184) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  Source: [miniaudio.h:5213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5213) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b5fe9a3c308ea332).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L54004)

  **Call shape [`ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L54004):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_world_up(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52220) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  Source: [miniaudio.h:5217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5217) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53980)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd376b9afb7c9343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46737)

  **Call shape [`ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46737):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init(input_pConfig input_pAllocationCallbacks input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52059) · [LMX adapter: audio.lm2:46725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46725)

  Source: [miniaudio.h:5203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5203) · [LMX adapter: audio.lm2:46725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46725) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46725)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_158170ec807aceec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46720)

  **Call shape [`ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46720):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init_preallocated(input_pConfig input_pHeap input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52014) · [LMX adapter: audio.lm2:46708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46708)

  Source: [miniaudio.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5202) · [LMX adapter: audio.lm2:46708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46708) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5183) · [LMX adapter: audio.lm2:46708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46708)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a8540b12fcf7d285).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53976)

  **Call shape [`ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53976):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_is_enabled(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52238) · [LMX adapter: audio.lm2:53970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53970)

  Source: [miniaudio.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5219) · [LMX adapter: audio.lm2:53970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53970) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53970)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67e33591feeab95e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52067)

  **Call shape [`ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52067):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_cone(input_pListener input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109) · [LMX adapter: audio.lm2:52058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52058)

  Source: [miniaudio.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5206) · [LMX adapter: audio.lm2:52058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52058) · [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109) · [LMX adapter: audio.lm2:52058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52058)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1628cb8c6c563102).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52080)

  **Call shape [`ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52080):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_direction(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52157) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  Source: [miniaudio.h:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5210) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b27093219e747017).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L52119)

  **Call shape [`ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L52119):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_enabled(input_pListener input_isEnabled)
  ```

  **Implementation in header:** [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229) · [LMX adapter: audio.lm2:52112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52112)

  Source: [miniaudio.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5218) · [LMX adapter: audio.lm2:52112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52112) · [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229) · [LMX adapter: audio.lm2:52112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c68039c7186015b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52089)

  **Call shape [`ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52089):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_position(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52139) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  Source: [miniaudio.h:5208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5208) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4aaef29ef8c5ba8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L52053)

  **Call shape [`ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L52053):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_speed_of_sound(input_pListener input_speedOfSound)
  ```

  **Implementation in header:** [miniaudio.h:52193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52193) · [LMX adapter: audio.lm2:52045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52045)

  Source: [miniaudio.h:5214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5214) · [LMX adapter: audio.lm2:52045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52045) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:52045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52045)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_735dc062050d17cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52098)

  **Call shape [`ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52098):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_velocity(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52175) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  Source: [miniaudio.h:5212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5212) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e276859a4c8f0ccc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L52107)

  **Call shape [`ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L52107):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_world_up(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52211) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  Source: [miniaudio.h:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5216) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9474cf2393becd86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52132)

  **Call shape [`ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52132):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_uninit(input_pListener input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:52089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52089) · [LMX adapter: audio.lm2:52124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52124)

  Source: [miniaudio.h:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5204) · [LMX adapter: audio.lm2:52124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52124) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:52124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52124)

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

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42768)

  **Call shape [`ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42768):**

  ```lm2
  audio\miniaudio\ma_spatializer_config_init(input_channelsIn input_channelsOut)
  ```

  **Implementation in header:** [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250) · [LMX adapter: audio.lm2:42762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42762)

  Source: [miniaudio.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5244) · [LMX adapter: audio.lm2:42762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42762) · [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250) · [LMX adapter: audio.lm2:42762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42762)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e8632896e86651b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53907)

  **Call shape [`ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53907):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_attenuation_model(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52885) · [LMX adapter: audio.lm2:53901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53901)

  Source: [miniaudio.h:5289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5289) · [LMX adapter: audio.lm2:53901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53901) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53901)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82e1220098553ced).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46808)

  **Call shape [`ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46808):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_cone(input_pSpatializer input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013) · [LMX adapter: audio.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46799)

  Source: [miniaudio.h:5303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5303) · [LMX adapter: audio.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46799) · [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013) · [LMX adapter: audio.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46799)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42e42171b9d81275).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53943)

  **Call shape [`ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53943):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_direction(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53095) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937)

  Source: [miniaudio.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5311) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea7a5598c2636019).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53861)

  **Call shape [`ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53861):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_directional_attenuation_factor(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53059) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5307) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f7680dc46890c3bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53867)

  **Call shape [`ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53867):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_doppler_factor(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53041) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5305) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_68463ec0b9f10c57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46703)

  **Call shape [`ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46703):**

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

  **Implementation in header:** [miniaudio.h:52352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52352) · [LMX adapter: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46694)

  Source: [miniaudio.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5279) · [LMX adapter: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46694) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5242) · [LMX adapter: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46694)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9d51b47c6d6f568).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53927)

  **Call shape [`ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53927):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_input_channels(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52858) · [LMX adapter: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53921)

  Source: [miniaudio.h:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5286) · [LMX adapter: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53921) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53921)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e6fe9642584220d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46794)

  **Call shape [`ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46794):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_master_volume(input_pSpatializer input_pVolume)
  ```

  **Implementation in header:** [miniaudio.h:52849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52849) · [LMX adapter: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46786)

  Source: [miniaudio.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5285) · [LMX adapter: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46786) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46786)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a1dfde1e6d7ab78e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53873)

  **Call shape [`ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53873):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_distance(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52993) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5301) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9c8b96516f57451).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53879)

  **Call shape [`ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53879):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_gain(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52957) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5297) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_71747e08d7747322).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53885)

  **Call shape [`ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53885):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_distance(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52975) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5299) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_192fc6c2bb762317).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53891)

  **Call shape [`ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53891):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_gain(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52939) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5295) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fac289ca702cb28a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53933)

  **Call shape [`ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53933):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_output_channels(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52867) · [LMX adapter: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53921)

  Source: [miniaudio.h:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5287) · [LMX adapter: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53921) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53921)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_358e3ed249959666).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53949)

  **Call shape [`ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53949):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_position(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53077) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937)

  Source: [miniaudio.h:5309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5309) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e95ef7544289afcd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53917)

  **Call shape [`ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53917):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_positioning(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52903) · [LMX adapter: audio.lm2:53911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53911)

  Source: [miniaudio.h:5291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5291) · [LMX adapter: audio.lm2:53911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53911) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53911)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2f366b600d790563).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46781)

  **Call shape [`ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46781):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_relative_position_and_direction(input_pSpatializer input_pListener input_pRelativePos input_pRelativeDir)
  ```

  **Implementation in header:** [miniaudio.h:53122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53122) · [LMX adapter: audio.lm2:46770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46770)

  Source: [miniaudio.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5314) · [LMX adapter: audio.lm2:46770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46770) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:46770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46770)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09a4343e6e7fa083).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53897)

  **Call shape [`ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53897):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_rolloff(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52921) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  Source: [miniaudio.h:5293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5293) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_69d4e13c583315b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53955)

  **Call shape [`ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53955):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_velocity(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53113) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937)

  Source: [miniaudio.h:5313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5313) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53937)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e95a2e5b73334fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46689)

  **Call shape [`ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46689):**

  ```lm2
  audio\miniaudio\ma_spatializer_init(input_pConfig input_pAllocationCallbacks input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52446) · [LMX adapter: audio.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46677)

  Source: [miniaudio.h:5281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5281) · [LMX adapter: audio.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46677) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46677)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c73b84bb907b2a3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46672)

  **Call shape [`ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46672):**

  ```lm2
  audio\miniaudio\ma_spatializer_init_preallocated(input_pConfig input_pHeap input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52374) · [LMX adapter: audio.lm2:46660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46660)

  Source: [miniaudio.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5280) · [LMX adapter: audio.lm2:46660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46660) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5242) · [LMX adapter: audio.lm2:46660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46660)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c87aa88681bf0848).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52192)

  **Call shape [`ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52192):**

  ```lm2
  audio\miniaudio\ma_spatializer_process_pcm_frames(input_pSpatializer input_pListener input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534) · [LMX adapter: audio.lm2:52175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52175)

  Source: [miniaudio.h:5283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5283) · [LMX adapter: audio.lm2:52175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52175) · [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534) · [LMX adapter: audio.lm2:52175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b91a456fe125378).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L52144)

  **Call shape [`ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L52144):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_attenuation_model(input_pSpatializer input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876) · [LMX adapter: audio.lm2:52137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52137)

  Source: [miniaudio.h:5288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5288) · [LMX adapter: audio.lm2:52137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52137) · [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876) · [LMX adapter: audio.lm2:52137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52137)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a554a67d51ccb2b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52009)

  **Call shape [`ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52009):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_cone(input_pSpatializer input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002) · [LMX adapter: audio.lm2:52000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52000)

  Source: [miniaudio.h:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5302) · [LMX adapter: audio.lm2:52000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52000) · [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002) · [LMX adapter: audio.lm2:52000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52000)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e295d892de072637).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52022)

  **Call shape [`ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52022):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_direction(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53086) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013)

  Source: [miniaudio.h:5310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5310) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_606de4b19c90b35a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51916)

  **Call shape [`ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51916):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_directional_attenuation_factor(input_pSpatializer input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050) · [LMX adapter: audio.lm2:51909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51909)

  Source: [miniaudio.h:5306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5306) · [LMX adapter: audio.lm2:51909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51909) · [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050) · [LMX adapter: audio.lm2:51909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51909)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775ec5c62b2923e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51927)

  **Call shape [`ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51927):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_doppler_factor(input_pSpatializer input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032) · [LMX adapter: audio.lm2:51920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51920)

  Source: [miniaudio.h:5304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5304) · [LMX adapter: audio.lm2:51920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51920) · [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032) · [LMX adapter: audio.lm2:51920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51920)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_888f654ae1ef9818).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51995)

  **Call shape [`ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51995):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_master_volume(input_pSpatializer input_volume)
  ```

  **Implementation in header:** [miniaudio.h:52840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52840) · [LMX adapter: audio.lm2:51986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51986)

  Source: [miniaudio.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5284) · [LMX adapter: audio.lm2:51986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51986) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51986)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a0c7284301dab4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51938)

  **Call shape [`ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51938):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_distance(input_pSpatializer input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984) · [LMX adapter: audio.lm2:51931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51931)

  Source: [miniaudio.h:5300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5300) · [LMX adapter: audio.lm2:51931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51931) · [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984) · [LMX adapter: audio.lm2:51931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51931)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ecfbe209202cea1b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51949)

  **Call shape [`ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51949):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_gain(input_pSpatializer input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948) · [LMX adapter: audio.lm2:51942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51942)

  Source: [miniaudio.h:5296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5296) · [LMX adapter: audio.lm2:51942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51942) · [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948) · [LMX adapter: audio.lm2:51942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51942)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84f3f9c0f04c2c28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51960)

  **Call shape [`ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51960):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_distance(input_pSpatializer input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966) · [LMX adapter: audio.lm2:51953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51953)

  Source: [miniaudio.h:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5298) · [LMX adapter: audio.lm2:51953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51953) · [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966) · [LMX adapter: audio.lm2:51953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51953)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b9afce00dc5df06).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51971)

  **Call shape [`ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51971):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_gain(input_pSpatializer input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930) · [LMX adapter: audio.lm2:51964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51964)

  Source: [miniaudio.h:5294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5294) · [LMX adapter: audio.lm2:51964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51964) · [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930) · [LMX adapter: audio.lm2:51964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51964)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae8d46e9ffdecd32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52031)

  **Call shape [`ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52031):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_position(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53068) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013)

  Source: [miniaudio.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5308) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_001e7b913ab0ac2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L52157)

  **Call shape [`ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L52157):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_positioning(input_pSpatializer input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:52894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52894) · [LMX adapter: audio.lm2:52149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52149)

  Source: [miniaudio.h:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5290) · [LMX adapter: audio.lm2:52149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52149) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:52149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52149)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77d6b4c5bb2e7c4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51982)

  **Call shape [`ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51982):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_rolloff(input_pSpatializer input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:52912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52912) · [LMX adapter: audio.lm2:51975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51975)

  Source: [miniaudio.h:5292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5292) · [LMX adapter: audio.lm2:51975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51975) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51975)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f1994acc51bdcbba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52040)

  **Call shape [`ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52040):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_velocity(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53104) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013)

  Source: [miniaudio.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5312) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52013)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2288b7ede4691ce0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52170)

  **Call shape [`ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52170):**

  ```lm2
  audio\miniaudio\ma_spatializer_uninit(input_pSpatializer input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:52477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52477) · [LMX adapter: audio.lm2:52162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52162)

  Source: [miniaudio.h:5282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5282) · [LMX adapter: audio.lm2:52162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52162) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:52162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52162)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7b51af7f515e623).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
