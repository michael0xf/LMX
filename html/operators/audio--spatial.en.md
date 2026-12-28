# Spatial audio

Spatial audio — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Spatial processing relates a source's position and direction to the listener. Attenuation, directionality and Doppler settings determine changes in gain and pitch; geometry must use a common coordinate system.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L883) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-spatial"></a>
## Spatial audio


<a id="family-audio-gain"></a>
### Gain and panning

**Arguments:** `pan_0_to_1` — Music pan: 0 is left, 1 is right, 0.5 is center.

- [`audio.cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1002)

  **Call shape [`cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1002):**

  ```lm2
  audio.cute_sound\cs_set_global_pan(input_pan_0_to_1)
  ```

  <a id="worked-capi_b76b4c8473298edc"></a>
  **LMX example · `cs_set_global_pan`**

  Place the sound at the centre of the stereo field.

  ```lm2
  float:
      left := 0.0, right := 1.0
  audio.cute_sound\cs_set_global_pan((left + right) / 2.0)
  ```

  Position 0.5 is halfway between the two extremes.

  **Implementation in header:** [cute_sound.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1160) · [LMX adapter: audio.lm2:998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-998)

  Source: [cute_sound.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-212) · [LMX adapter: audio.lm2:998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-998)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b76b4c8473298edc).

  <a id="reading-method-capi_b76b4c8473298edc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-sound"></a>
### Sounds and sound groups

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `pan`, `pan_0_to_1`, `panMode` | miniaudio pan ranges from −1 to 1; cute_sound `pan_0_to_1` from 0 to 1. `panMode` selects the panning method. |

- [`audio.cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L923)

  **Call shape [`cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L923):**

  ```lm2
  audio.cute_sound\cs_sound_get_pan(input_sound)
  ```

  <a id="worked-capi_2f4fc24a5d806b69"></a>
  **LMX example · `cs_sound_get_pan`**

  Measure how far the result of `cs_sound_get_pan` lies from `reference`.

  ```lm2
  float:
      observed := audio.cute_sound\cs_sound_get_pan(sound)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [cute_sound.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2330) · [LMX adapter: audio.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-917)

  Source: [cute_sound.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-328) · [LMX adapter: audio.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-917)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2f4fc24a5d806b69).

  <a id="reading-method-capi_2f4fc24a5d806b69"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1122)

  **Call shape [`cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1122):**

  ```lm2
  audio.cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2373) · [LMX adapter: audio.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1115)

  Source: [cute_sound.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-333) · [LMX adapter: audio.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1115)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_af8da3a693df7024).

  <a id="reading-method-capi_af8da3a693df7024"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50410)

  **Call shape [`ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50410):**

  ```lm2
  audio.miniaudio\ma_sound_get_attenuation_model(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79321) · [LMX adapter: audio.lm2:50404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50404)

  Source: [miniaudio.h:11445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11445) · [LMX adapter: audio.lm2:50404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50404) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50404)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b723270316d07cd).

  <a id="reading-method-capi_6b723270316d07cd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43473)

  **Call shape [`ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43473):**

  ```lm2
  audio.miniaudio\ma_sound_get_cone(input_pSound input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447) · [LMX adapter: audio.lm2:43464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43464)

  Source: [miniaudio.h:11459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11459) · [LMX adapter: audio.lm2:43464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43464) · [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447) · [LMX adapter: audio.lm2:43464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43464)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2dbd98a6b6efb0db).

  <a id="reading-method-capi_2dbd98a6b6efb0db"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50500)

  **Call shape [`ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50500):**

  ```lm2
  audio.miniaudio\ma_sound_get_direction(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79285) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  Source: [miniaudio.h:11441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11441) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cce8a8f37e4ad9a9).

  <a id="reading-method-capi_cce8a8f37e4ad9a9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50346)

  **Call shape [`ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50346):**

  ```lm2
  audio.miniaudio\ma_sound_get_directional_attenuation_factor(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79495) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11463) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773bd4c043ec8a60).

  <a id="reading-method-capi_773bd4c043ec8a60"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50352)

  **Call shape [`ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50352):**

  ```lm2
  audio.miniaudio\ma_sound_get_doppler_factor(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79477) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11461) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8bb820ff213efbc8).

  <a id="reading-method-capi_8bb820ff213efbc8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50382)

  **Call shape [`ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50382):**

  ```lm2
  audio.miniaudio\ma_sound_get_pan(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79137) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11427) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a8196153d797637).

  <a id="reading-method-capi_6a8196153d797637"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L50448)

  **Call shape [`ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L50448):**

  ```lm2
  audio.miniaudio\ma_sound_get_pan_mode(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79155) · [LMX adapter: audio.lm2:50442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50442)

  Source: [miniaudio.h:11429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11429) · [LMX adapter: audio.lm2:50442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50442) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50442)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c13395f9df238e47).

  <a id="reading-method-capi_c13395f9df238e47"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50512)

  **Call shape [`ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50512):**

  ```lm2
  audio.miniaudio\ma_sound_get_position(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79267) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  Source: [miniaudio.h:11439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11439) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eac624510cc8f760).

  <a id="reading-method-capi_eac624510cc8f760"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50458)

  **Call shape [`ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50458):**

  ```lm2
  audio.miniaudio\ma_sound_get_positioning(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79339) · [LMX adapter: audio.lm2:50452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50452)

  Source: [miniaudio.h:11447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11447) · [LMX adapter: audio.lm2:50452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50452) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50452)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8f512d7d72f1f7f).

  <a id="reading-method-capi_b8f512d7d72f1f7f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50518)

  **Call shape [`ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50518):**

  ```lm2
  audio.miniaudio\ma_sound_get_velocity(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79303) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  Source: [miniaudio.h:11443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11443) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a317f64e154886c1).

  <a id="reading-method-capi_a317f64e154886c1"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50613)

  **Call shape [`ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50613):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_attenuation_model(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80028) · [LMX adapter: audio.lm2:50607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50607)

  Source: [miniaudio.h:11517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11517) · [LMX adapter: audio.lm2:50607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50607) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50607)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d1d89040ffa5c443).

  <a id="reading-method-capi_d1d89040ffa5c443"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43434)

  **Call shape [`ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43434):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_cone(input_pGroup input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:80098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80098) · [LMX adapter: audio.lm2:43425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43425)

  Source: [miniaudio.h:11531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11531) · [LMX adapter: audio.lm2:43425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43425) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:43425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43425)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b7286e74803926ed).

  <a id="reading-method-capi_b7286e74803926ed"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50685)

  **Call shape [`ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50685):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_direction(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80008) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  Source: [miniaudio.h:11513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11513) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0d2a58729ef9e703).

  <a id="reading-method-capi_0d2a58729ef9e703"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50549)

  **Call shape [`ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50549):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_directional_attenuation_factor(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80118) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11535) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc5e3c2ebb0b7143).

  <a id="reading-method-capi_fc5e3c2ebb0b7143"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50555)

  **Call shape [`ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50555):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_doppler_factor(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80108) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11533) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_02e8ca186de5bda6).

  <a id="reading-method-capi_02e8ca186de5bda6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50585)

  **Call shape [`ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50585):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_pan(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79938) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11499) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5101d57d7e7e528).

  <a id="reading-method-capi_a5101d57d7e7e528"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L50639)

  **Call shape [`ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L50639):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_pan_mode(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79948) · [LMX adapter: audio.lm2:50633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50633)

  Source: [miniaudio.h:11501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11501) · [LMX adapter: audio.lm2:50633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50633) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50633)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_708d54b40d5af4a8).

  <a id="reading-method-capi_708d54b40d5af4a8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50697)

  **Call shape [`ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50697):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_position(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79998) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  Source: [miniaudio.h:11511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11511) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d7fd477cf8f010b4).

  <a id="reading-method-capi_d7fd477cf8f010b4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50649)

  **Call shape [`ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50649):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_positioning(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80038) · [LMX adapter: audio.lm2:50643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50643)

  Source: [miniaudio.h:11519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11519) · [LMX adapter: audio.lm2:50643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50643) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50643)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94971a97c24b60da).

  <a id="reading-method-capi_94971a97c24b60da"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50703)

  **Call shape [`ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50703):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_velocity(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80018) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  Source: [miniaudio.h:11515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11515) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b6accbaee33bc6c2).

  <a id="reading-method-capi_b6accbaee33bc6c2"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50629)

  **Call shape [`ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50629):**

  ```lm2
  audio.miniaudio\ma_sound_group_is_spatialization_enabled(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79968) · [LMX adapter: audio.lm2:50617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50617)

  Source: [miniaudio.h:11505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11505) · [LMX adapter: audio.lm2:50617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50617) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50617)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a342486f47f8cf7f).

  <a id="reading-method-capi_a342486f47f8cf7f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L48486)

  **Call shape [`ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L48486):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_attenuation_model(input_pGroup input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023) · [LMX adapter: audio.lm2:48479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48479)

  Source: [miniaudio.h:11516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11516) · [LMX adapter: audio.lm2:48479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48479) · [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023) · [LMX adapter: audio.lm2:48479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48479)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d0b1bd8b274d343).

  <a id="reading-method-capi_5d0b1bd8b274d343"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48412)

  **Call shape [`ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48412):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_cone(input_pGroup input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093) · [LMX adapter: audio.lm2:48403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48403)

  Source: [miniaudio.h:11530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11530) · [LMX adapter: audio.lm2:48403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48403) · [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093) · [LMX adapter: audio.lm2:48403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48403)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bf20cb0f0c0b5225).

  <a id="reading-method-capi_bf20cb0f0c0b5225"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48425)

  **Call shape [`ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48425):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_direction(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:80003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80003) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416)

  Source: [miniaudio.h:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11512) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_23ebaf1ae4af310b).

  <a id="reading-method-capi_23ebaf1ae4af310b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L48298)

  **Call shape [`ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L48298):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_directional_attenuation_factor(input_pGroup input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113) · [LMX adapter: audio.lm2:48291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48291)

  Source: [miniaudio.h:11534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11534) · [LMX adapter: audio.lm2:48291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48291) · [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113) · [LMX adapter: audio.lm2:48291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_388edd3173991910).

  <a id="reading-method-capi_388edd3173991910"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L48309)

  **Call shape [`ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L48309):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_doppler_factor(input_pGroup input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103) · [LMX adapter: audio.lm2:48302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48302)

  Source: [miniaudio.h:11532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11532) · [LMX adapter: audio.lm2:48302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48302) · [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103) · [LMX adapter: audio.lm2:48302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48302)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2e4762f250a482a).

  <a id="reading-method-capi_a2e4762f250a482a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L48364)

  **Call shape [`ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L48364):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_pan(input_pGroup input_pan)
  ```

  **Implementation in header:** [miniaudio.h:79933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79933) · [LMX adapter: audio.lm2:48357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48357)

  Source: [miniaudio.h:11498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11498) · [LMX adapter: audio.lm2:48357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48357) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1065500386bffa2e).

  <a id="reading-method-capi_1065500386bffa2e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L48510)

  **Call shape [`ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L48510):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_pan_mode(input_pGroup input_panMode)
  ```

  **Implementation in header:** [miniaudio.h:79943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79943) · [LMX adapter: audio.lm2:48503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48503)

  Source: [miniaudio.h:11500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11500) · [LMX adapter: audio.lm2:48503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48503) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48503)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d4601eb5b39e4a4).

  <a id="reading-method-capi_6d4601eb5b39e4a4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48434)

  **Call shape [`ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48434):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_position(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79993) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416)

  Source: [miniaudio.h:11510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11510) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2d7f3b06a31fc7ad).

  <a id="reading-method-capi_2d7f3b06a31fc7ad"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L48523)

  **Call shape [`ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L48523):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_positioning(input_pGroup input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:80033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80033) · [LMX adapter: audio.lm2:48515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48515)

  Source: [miniaudio.h:11518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11518) · [LMX adapter: audio.lm2:48515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48515) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48515)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a7751fc2b8e1c70).

  <a id="reading-method-capi_2a7751fc2b8e1c70"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48498)

  **Call shape [`ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48498):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_spatialization_enabled(input_pGroup input_enabled)
  ```

  **Implementation in header:** [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963) · [LMX adapter: audio.lm2:48491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48491)

  Source: [miniaudio.h:11504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11504) · [LMX adapter: audio.lm2:48491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48491) · [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963) · [LMX adapter: audio.lm2:48491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48491)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_588ceea65b0b2bcf).

  <a id="reading-method-capi_588ceea65b0b2bcf"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48443)

  **Call shape [`ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48443):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_velocity(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:80013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80013) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416)

  Source: [miniaudio.h:11514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11514) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48416)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_774d7582612229dd).

  <a id="reading-method-capi_774d7582612229dd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50438)

  **Call shape [`ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50438):**

  ```lm2
  audio.miniaudio\ma_sound_is_spatialization_enabled(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79195) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  Source: [miniaudio.h:11433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11433) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b005d9caf0a53f4).

  <a id="reading-method-capi_3b005d9caf0a53f4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L48588)

  **Call shape [`ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L48588):**

  ```lm2
  audio.miniaudio\ma_sound_set_attenuation_model(input_pSound input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312) · [LMX adapter: audio.lm2:48581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48581)

  Source: [miniaudio.h:11444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11444) · [LMX adapter: audio.lm2:48581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48581) · [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312) · [LMX adapter: audio.lm2:48581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48581)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4502218039b860c).

  <a id="reading-method-capi_e4502218039b860c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48189)

  **Call shape [`ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48189):**

  ```lm2
  audio.miniaudio\ma_sound_set_cone(input_pSound input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438) · [LMX adapter: audio.lm2:48180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48180)

  Source: [miniaudio.h:11458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11458) · [LMX adapter: audio.lm2:48180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48180) · [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438) · [LMX adapter: audio.lm2:48180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f83cd270cf52b45).

  <a id="reading-method-capi_7f83cd270cf52b45"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48202)

  **Call shape [`ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48202):**

  ```lm2
  audio.miniaudio\ma_sound_set_direction(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79276) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193)

  Source: [miniaudio.h:11440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11440) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1154da2a655f6808).

  <a id="reading-method-capi_1154da2a655f6808"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L48062)

  **Call shape [`ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L48062):**

  ```lm2
  audio.miniaudio\ma_sound_set_directional_attenuation_factor(input_pSound input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486) · [LMX adapter: audio.lm2:48055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48055)

  Source: [miniaudio.h:11462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11462) · [LMX adapter: audio.lm2:48055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48055) · [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486) · [LMX adapter: audio.lm2:48055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48055)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93a493f9b20454fd).

  <a id="reading-method-capi_93a493f9b20454fd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L48073)

  **Call shape [`ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L48073):**

  ```lm2
  audio.miniaudio\ma_sound_set_doppler_factor(input_pSound input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468) · [LMX adapter: audio.lm2:48066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48066)

  Source: [miniaudio.h:11460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11460) · [LMX adapter: audio.lm2:48066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48066) · [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468) · [LMX adapter: audio.lm2:48066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48066)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d7ce3c6958b31c0).

  <a id="reading-method-capi_4d7ce3c6958b31c0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L48128)

  **Call shape [`ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L48128):**

  ```lm2
  audio.miniaudio\ma_sound_set_pan(input_pSound input_pan)
  ```

  **Implementation in header:** [miniaudio.h:79128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79128) · [LMX adapter: audio.lm2:48121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48121)

  Source: [miniaudio.h:11426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11426) · [LMX adapter: audio.lm2:48121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48121) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17dc83d346219229).

  <a id="reading-method-capi_17dc83d346219229"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L48623)

  **Call shape [`ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L48623):**

  ```lm2
  audio.miniaudio\ma_sound_set_pan_mode(input_pSound input_panMode)
  ```

  **Implementation in header:** [miniaudio.h:79146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79146) · [LMX adapter: audio.lm2:48616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48616)

  Source: [miniaudio.h:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11428) · [LMX adapter: audio.lm2:48616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48616) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48616)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e6abc972df15d1d).

  <a id="reading-method-capi_6e6abc972df15d1d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48211)

  **Call shape [`ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48211):**

  ```lm2
  audio.miniaudio\ma_sound_set_position(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79258) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193)

  Source: [miniaudio.h:11438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11438) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c85ede509dfa6dec).

  <a id="reading-method-capi_c85ede509dfa6dec"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L48636)

  **Call shape [`ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L48636):**

  ```lm2
  audio.miniaudio\ma_sound_set_positioning(input_pSound input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:79330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79330) · [LMX adapter: audio.lm2:48628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48628)

  Source: [miniaudio.h:11446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11446) · [LMX adapter: audio.lm2:48628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48628) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48628)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d7d378a8247cc7f).

  <a id="reading-method-capi_3d7d378a8247cc7f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48600)

  **Call shape [`ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48600):**

  ```lm2
  audio.miniaudio\ma_sound_set_spatialization_enabled(input_pSound input_enabled)
  ```

  **Implementation in header:** [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186) · [LMX adapter: audio.lm2:48593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48593)

  Source: [miniaudio.h:11432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11432) · [LMX adapter: audio.lm2:48593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48593) · [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186) · [LMX adapter: audio.lm2:48593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48593)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2e33e4b2a6b8b26e).

  <a id="reading-method-capi_2e33e4b2a6b8b26e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48220)

  **Call shape [`ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48220):**

  ```lm2
  audio.miniaudio\ma_sound_set_velocity(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79294) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193)

  Source: [miniaudio.h:11442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11442) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9147518248c54499).

  <a id="reading-method-capi_9147518248c54499"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-channels"></a>
### Channels and channel maps

| Arguments | Meaning and use |
| --- | --- |
| `pPanner`, `pConfig` | Panner state and settings. |
| `pan`, `mode` | Pan from −1 (left) to 1 (right), and panning mode. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM buffers, frame count and channel count. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Channel map, sought position/index and destination for the resulting index. |

- [`audio.ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L40805)

  Helper for determining whether or not a channel is present in the given channel map.

  **Call shape [`ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L40805):**

  ```lm2
  audio.miniaudio\ma_channel_map_contains_channel_position(input_channels input_pChannelMap input_channelPosition)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The channel map buffer must have a capacity of at least `channels`.

  </details>

  **Implementation in header:** [miniaudio.h:58104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58104) · [LMX adapter: audio.lm2:40794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40794)

  Source: [miniaudio.h:5782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5782) · [LMX adapter: audio.lm2:40794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40794) · [miniaudio.h:5787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5787) · [LMX adapter: audio.lm2:40794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40794)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2fec6b1672d9413).

  <a id="reading-method-capi_a2fec6b1672d9413"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L40824)

  Find a channel position in the given channel map. Returns MA_TRUE if the channel is found; MA_FALSE otherwise. The index of the channel is output to `pChannelIndex`.

  **Call shape [`ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L40824):**

  ```lm2
  audio.miniaudio\ma_channel_map_find_channel_position(input_channels input_pChannelMap input_channelPosition input_pChannelIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The channel map buffer must have a capacity of at least `channels`.

  </details>

  **Implementation in header:** [miniaudio.h:58109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58109) · [LMX adapter: audio.lm2:40810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40810)

  Source: [miniaudio.h:5789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5789) · [LMX adapter: audio.lm2:40810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40810) · [miniaudio.h:5795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5795) · [LMX adapter: audio.lm2:40810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40810)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d8b74270b8b015f).

  <a id="reading-method-capi_6d8b74270b8b015f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L39630)

  Retrieves a human readable version of a channel position.

  **Call shape [`ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L39630):**

  ```lm2
  audio.miniaudio\ma_channel_position_to_string(input_channel)
  ```

  <a id="worked-capi_4f1541dc58a1e028"></a>
  **LMX example · `ma_channel_position_to_string`**

  Label the front left speaker. The miniaudio channel enumeration assigns it value 2.

  ```lm2
  ChannelName:
      return: const: @char
      run:
          channel :audio.miniaudio\ma_channel 2
          return: audio.miniaudio\ma_channel_position_to_string(channel)
  ```

  The result is CHANNEL_FRONT_LEFT, the speaker’s position label.

  **Implementation in header:** [miniaudio.h:58169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58169) · [LMX adapter: audio.lm2:39624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39624)

  Source: [miniaudio.h:5806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5806) · [LMX adapter: audio.lm2:39624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39624) · [miniaudio.h:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5809) · [LMX adapter: audio.lm2:39624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39624)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f1541dc58a1e028).

  <a id="reading-method-capi_4f1541dc58a1e028"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40088)

  **Call shape [`ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40088):**

  ```lm2
  audio.miniaudio\ma_panner_config_init(input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277) · [LMX adapter: audio.lm2:40081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40081)

  Source: [miniaudio.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5090) · [LMX adapter: audio.lm2:40081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40081) · [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277) · [LMX adapter: audio.lm2:40081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2d142388f417499).

  <a id="reading-method-capi_a2d142388f417499"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L50207)

  **Call shape [`ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L50207):**

  ```lm2
  audio.miniaudio\ma_panner_get_mode(input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51455) · [LMX adapter: audio.lm2:50201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50201)

  Source: [miniaudio.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5104) · [LMX adapter: audio.lm2:50201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50201) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:50201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50201)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acd4e269377cdfb9).

  <a id="reading-method-capi_acd4e269377cdfb9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50197)

  **Call shape [`ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50197):**

  ```lm2
  audio.miniaudio\ma_panner_get_pan(input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51473) · [LMX adapter: audio.lm2:50191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50191)

  Source: [miniaudio.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5106) · [LMX adapter: audio.lm2:50191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50191) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:50191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_079d39a3ad42c0ba).

  <a id="reading-method-capi_079d39a3ad42c0ba"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L43180)

  **Call shape [`ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L43180):**

  ```lm2
  audio.miniaudio\ma_panner_init(input_pConfig input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51291) · [LMX adapter: audio.lm2:43171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43171)

  Source: [miniaudio.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5101) · [LMX adapter: audio.lm2:43171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43171) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:43171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43171)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c1125d7f9bf738f).

  <a id="reading-method-capi_5c1125d7f9bf738f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46869)

  **Call shape [`ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46869):**

  ```lm2
  audio.miniaudio\ma_panner_process_pcm_frames(input_pPanner input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420) · [LMX adapter: audio.lm2:46855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46855)

  Source: [miniaudio.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5102) · [LMX adapter: audio.lm2:46855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46855) · [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420) · [LMX adapter: audio.lm2:46855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39a00eaaa2cccfbf).

  <a id="reading-method-capi_39a00eaaa2cccfbf"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L46850)

  **Call shape [`ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L46850):**

  ```lm2
  audio.miniaudio\ma_panner_set_mode(input_pPanner input_mode)
  ```

  **Implementation in header:** [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446) · [LMX adapter: audio.lm2:46843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46843)

  Source: [miniaudio.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5103) · [LMX adapter: audio.lm2:46843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46843) · [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446) · [LMX adapter: audio.lm2:46843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab568f8c76eaac53).

  <a id="reading-method-capi_ab568f8c76eaac53"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L46838)

  **Call shape [`ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L46838):**

  ```lm2
  audio.miniaudio\ma_panner_set_pan(input_pPanner input_pan)
  ```

  **Implementation in header:** [miniaudio.h:51464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51464) · [LMX adapter: audio.lm2:46831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46831)

  Source: [miniaudio.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5105) · [LMX adapter: audio.lm2:46831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46831) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:46831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46831)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8203ea9afe1772c0).

  <a id="reading-method-capi_8203ea9afe1772c0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |

- [`audio.ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L42060)

  **Call shape [`ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L42060):**

  ```lm2
  audio.miniaudio\ma_engine_find_closest_listener(input_pEngine input_absolutePosX input_absolutePosY input_absolutePosZ)
  ```

  **Implementation in header:** [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364) · [LMX adapter: audio.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42050)

  Source: [miniaudio.h:11387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11387) · [LMX adapter: audio.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42050) · [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364) · [LMX adapter: audio.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae33d21dcffebe79).

  <a id="reading-method-capi_ae33d21dcffebe79"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L49956)

  **Call shape [`ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L49956):**

  ```lm2
  audio.miniaudio\ma_engine_get_listener_count(input_pEngine)
  ```

  <a id="worked-capi_d741bd2febb61f89"></a>
  **LMX example · `ma_engine_get_listener_count`**

  In a split-screen scene each player has a listening position. Check for two listeners.

  ```lm2
  StereoView:
      const: engine :@audio.miniaudio\ma_engine
      return: int
      run:
          listeners :audio.miniaudio\ma_uint32 audio.miniaudio\ma_engine_get_listener_count(engine)
          return: listeners >= 2
  ```

  An engine with one listener returns false even with stereo output.

  **Implementation in header:** [miniaudio.h:78355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78355) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944)

  Source: [miniaudio.h:11386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11386) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d741bd2febb61f89).

  <a id="reading-method-capi_d741bd2febb61f89"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L42122)

  **Call shape [`ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L42122):**

  ```lm2
  audio.miniaudio\ma_engine_listener_get_cone(input_pEngine input_listenerIndex input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452) · [LMX adapter: audio.lm2:42111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42111)

  Source: [miniaudio.h:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11395) · [LMX adapter: audio.lm2:42111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42111) · [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452) · [LMX adapter: audio.lm2:42111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42111)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6cb0db50a8ac2bfa).

  <a id="reading-method-capi_6cb0db50a8ac2bfa"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L42085)

  **Call shape [`ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L42085):**

  ```lm2
  audio.miniaudio\ma_engine_listener_get_direction(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  Source: [miniaudio.h:11391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11391) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077) · [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_97c6572ac724f9c4).

  <a id="reading-method-capi_97c6572ac724f9c4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L42092)

  **Call shape [`ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L42092):**

  ```lm2
  audio.miniaudio\ma_engine_listener_get_position(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  Source: [miniaudio.h:11389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11389) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077) · [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_314be0b86efa28b8).

  <a id="reading-method-capi_314be0b86efa28b8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L42099)

  **Call shape [`ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L42099):**

  ```lm2
  audio.miniaudio\ma_engine_listener_get_velocity(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  Source: [miniaudio.h:11393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11393) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077) · [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a78994b87f7ae6c6).

  <a id="reading-method-capi_a78994b87f7ae6c6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L42106)

  **Call shape [`ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L42106):**

  ```lm2
  audio.miniaudio\ma_engine_listener_get_world_up(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  Source: [miniaudio.h:11397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11397) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077) · [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482) · [LMX adapter: audio.lm2:42077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4accfe915e0cc20).

  <a id="reading-method-capi_e4accfe915e0cc20"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L42073)

  **Call shape [`ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L42073):**

  ```lm2
  audio.miniaudio\ma_engine_listener_is_enabled(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500) · [LMX adapter: audio.lm2:42065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42065)

  Source: [miniaudio.h:11399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11399) · [LMX adapter: audio.lm2:42065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42065) · [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500) · [LMX adapter: audio.lm2:42065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42065)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f45c476a014b171f).

  <a id="reading-method-capi_f45c476a014b171f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L45113)

  **Call shape [`ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L45113):**

  ```lm2
  audio.miniaudio\ma_engine_listener_set_cone(input_pEngine input_listenerIndex input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443) · [LMX adapter: audio.lm2:45102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45102)

  Source: [miniaudio.h:11394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11394) · [LMX adapter: audio.lm2:45102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45102) · [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443) · [LMX adapter: audio.lm2:45102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8abf044abf7869d0).

  <a id="reading-method-capi_8abf044abf7869d0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L45128)

  **Call shape [`ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L45128):**

  ```lm2
  audio.miniaudio\ma_engine_listener_set_direction(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  Source: [miniaudio.h:11390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11390) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117) · [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775d2ce4a74578c9).

  <a id="reading-method-capi_775d2ce4a74578c9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45172)

  **Call shape [`ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45172):**

  ```lm2
  audio.miniaudio\ma_engine_listener_set_enabled(input_pEngine input_listenerIndex input_isEnabled)
  ```

  **Implementation in header:** [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491) · [LMX adapter: audio.lm2:45163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45163)

  Source: [miniaudio.h:11398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11398) · [LMX adapter: audio.lm2:45163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45163) · [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491) · [LMX adapter: audio.lm2:45163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45163)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8a5f4fa8d5e4211a).

  <a id="reading-method-capi_8a5f4fa8d5e4211a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L45138)

  **Call shape [`ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L45138):**

  ```lm2
  audio.miniaudio\ma_engine_listener_set_position(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  Source: [miniaudio.h:11388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11388) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117) · [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_baf56f70438259d8).

  <a id="reading-method-capi_baf56f70438259d8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45148)

  **Call shape [`ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45148):**

  ```lm2
  audio.miniaudio\ma_engine_listener_set_velocity(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  Source: [miniaudio.h:11392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11392) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117) · [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe8667a9570c1ab3).

  <a id="reading-method-capi_fe8667a9570c1ab3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45158)

  **Call shape [`ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45158):**

  ```lm2
  audio.miniaudio\ma_engine_listener_set_world_up(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  Source: [miniaudio.h:11396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11396) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117) · [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473) · [LMX adapter: audio.lm2:45117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8193eb0187d0f63a).

  <a id="reading-method-capi_8193eb0187d0f63a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-listener"></a>
### Listener

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `channelsOut` | Spatial-processing input/output, PCM-frame count and channels on each side. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio.ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L50506)

  **Call shape [`ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L50506):**

  ```lm2
  audio.miniaudio\ma_sound_get_direction_to_listener(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79239) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  Source: [miniaudio.h:11437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11437) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ca73dbab0fde1b0).

  <a id="reading-method-capi_2ca73dbab0fde1b0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50468)

  **Call shape [`ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50468):**

  ```lm2
  audio.miniaudio\ma_sound_get_listener_index(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79222) · [LMX adapter: audio.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50462)

  Source: [miniaudio.h:11436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11436) · [LMX adapter: audio.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50462) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50462)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a91d943b2c7e83d).

  <a id="reading-method-capi_0a91d943b2c7e83d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50474)

  **Call shape [`ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50474):**

  ```lm2
  audio.miniaudio\ma_sound_get_pinned_listener_index(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79213) · [LMX adapter: audio.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50462)

  Source: [miniaudio.h:11435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11435) · [LMX adapter: audio.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50462) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50462)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd8890ac99efa8ed).

  <a id="reading-method-capi_fd8890ac99efa8ed"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L50691)

  **Call shape [`ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L50691):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_direction_to_listener(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79988) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  Source: [miniaudio.h:11509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11509) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a1749ab15da54f1).

  <a id="reading-method-capi_0a1749ab15da54f1"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50659)

  **Call shape [`ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50659):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_listener_index(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79983) · [LMX adapter: audio.lm2:50653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50653)

  Source: [miniaudio.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11508) · [LMX adapter: audio.lm2:50653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50653) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50653)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0f1836066f14654).

  <a id="reading-method-capi_f0f1836066f14654"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50665)

  **Call shape [`ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50665):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_pinned_listener_index(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79978) · [LMX adapter: audio.lm2:50653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50653)

  Source: [miniaudio.h:11507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11507) · [LMX adapter: audio.lm2:50653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50653) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50653)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6948b25c30b56578).

  <a id="reading-method-capi_6948b25c30b56578"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L48535)

  **Call shape [`ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L48535):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_pinned_listener_index(input_pGroup input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973) · [LMX adapter: audio.lm2:48528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48528)

  Source: [miniaudio.h:11506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11506) · [LMX adapter: audio.lm2:48528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48528) · [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973) · [LMX adapter: audio.lm2:48528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48528)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a9643dde75c98162).

  <a id="reading-method-capi_a9643dde75c98162"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L48663)

  **Call shape [`ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L48663):**

  ```lm2
  audio.miniaudio\ma_sound_set_pinned_listener_index(input_pSound input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204) · [LMX adapter: audio.lm2:48656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48656)

  Source: [miniaudio.h:11434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11434) · [LMX adapter: audio.lm2:48656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48656) · [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204) · [LMX adapter: audio.lm2:48656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48656)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_df7628aaff151465).

  <a id="reading-method-capi_df7628aaff151465"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39736)

  **Call shape [`ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39736):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_config_init(input_channelsOut)
  ```

  **Implementation in header:** [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945) · [LMX adapter: audio.lm2:39731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39731)

  Source: [miniaudio.h:5185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5185) · [LMX adapter: audio.lm2:39731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39731) · [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945) · [LMX adapter: audio.lm2:39731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78365e9d774232a9).

  <a id="reading-method-capi_78365e9d774232a9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L51808)

  **Call shape [`ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L51808):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_channel_map(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52100) · [LMX adapter: audio.lm2:51802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51802)

  Source: [miniaudio.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5205) · [LMX adapter: audio.lm2:51802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51802) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:51802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51802)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e10b865fbace0e57).

  <a id="reading-method-capi_e10b865fbace0e57"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43628)

  **Call shape [`ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43628):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_cone(input_pListener input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120) · [LMX adapter: audio.lm2:43619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43619)

  Source: [miniaudio.h:5207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5207) · [LMX adapter: audio.lm2:43619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43619) · [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120) · [LMX adapter: audio.lm2:43619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43619)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4901168c56cec579).

  <a id="reading-method-capi_4901168c56cec579"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50849)

  **Call shape [`ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50849):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_direction(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52166) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  Source: [miniaudio.h:5211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5211) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b534c02af444b57).

  <a id="reading-method-capi_3b534c02af444b57"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43614)

  **Call shape [`ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43614):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_9ab380350d17bf52"></a>
  **LMX example · `ma_spatializer_listener_get_heap_size`**

  Check whether a six-channel listener fits a 128-byte workspace.

  ```lm2
  ListenerLayout:
      const: listener :@audio.miniaudio\ma_spatializer_listener_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_spatializer_listener_get_heap_size(listener, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 128
  ```

  The required size depends on the output layout. Query it again when switching to stereo.

  **Implementation in header:** [miniaudio.h:51993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51993) · [LMX adapter: audio.lm2:43605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43605)

  Source: [miniaudio.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5201) · [LMX adapter: audio.lm2:43605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43605) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5183) · [LMX adapter: audio.lm2:43605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43605)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ab380350d17bf52).

  <a id="reading-method-capi_9ab380350d17bf52"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50855)

  **Call shape [`ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50855):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_position(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52148) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  Source: [miniaudio.h:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5209) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86f1f8d504d0a7b0).

  <a id="reading-method-capi_86f1f8d504d0a7b0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L50829)

  **Call shape [`ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L50829):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_speed_of_sound(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52202) · [LMX adapter: audio.lm2:50823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50823)

  Source: [miniaudio.h:5215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5215) · [LMX adapter: audio.lm2:50823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50823) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:50823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50823)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aa430bef239d0bab).

  <a id="reading-method-capi_aa430bef239d0bab"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50861)

  **Call shape [`ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50861):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_velocity(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52184) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  Source: [miniaudio.h:5213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5213) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b5fe9a3c308ea332).

  <a id="reading-method-capi_b5fe9a3c308ea332"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L50867)

  **Call shape [`ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L50867):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_get_world_up(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52220) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  Source: [miniaudio.h:5217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5217) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:50843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd376b9afb7c9343).

  <a id="reading-method-capi_bd376b9afb7c9343"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L43600)

  **Call shape [`ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L43600):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_init(input_pConfig input_pAllocationCallbacks input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52059) · [LMX adapter: audio.lm2:43588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43588)

  Source: [miniaudio.h:5203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5203) · [LMX adapter: audio.lm2:43588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43588) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:43588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_158170ec807aceec).

  <a id="reading-method-capi_158170ec807aceec"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43583)

  **Call shape [`ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43583):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_init_preallocated(input_pConfig input_pHeap input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52014) · [LMX adapter: audio.lm2:43571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43571)

  Source: [miniaudio.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5202) · [LMX adapter: audio.lm2:43571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43571) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5183) · [LMX adapter: audio.lm2:43571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43571)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a8540b12fcf7d285).

  <a id="reading-method-capi_a8540b12fcf7d285"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50839)

  **Call shape [`ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50839):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_is_enabled(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52238) · [LMX adapter: audio.lm2:50833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50833)

  Source: [miniaudio.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5219) · [LMX adapter: audio.lm2:50833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50833) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:50833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50833)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67e33591feeab95e).

  <a id="reading-method-capi_67e33591feeab95e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48930)

  **Call shape [`ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48930):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_cone(input_pListener input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109) · [LMX adapter: audio.lm2:48921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48921)

  Source: [miniaudio.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5206) · [LMX adapter: audio.lm2:48921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48921) · [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109) · [LMX adapter: audio.lm2:48921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48921)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1628cb8c6c563102).

  <a id="reading-method-capi_1628cb8c6c563102"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48943)

  **Call shape [`ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48943):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_direction(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52157) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  Source: [miniaudio.h:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5210) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b27093219e747017).

  <a id="reading-method-capi_b27093219e747017"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48982)

  **Call shape [`ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48982):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_enabled(input_pListener input_isEnabled)
  ```

  **Implementation in header:** [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229) · [LMX adapter: audio.lm2:48975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48975)

  Source: [miniaudio.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5218) · [LMX adapter: audio.lm2:48975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48975) · [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229) · [LMX adapter: audio.lm2:48975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48975)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c68039c7186015b3).

  <a id="reading-method-capi_c68039c7186015b3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48952)

  **Call shape [`ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48952):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_position(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52139) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  Source: [miniaudio.h:5208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5208) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4aaef29ef8c5ba8b).

  <a id="reading-method-capi_4aaef29ef8c5ba8b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L48916)

  **Call shape [`ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L48916):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_speed_of_sound(input_pListener input_speedOfSound)
  ```

  **Implementation in header:** [miniaudio.h:52193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52193) · [LMX adapter: audio.lm2:48908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48908)

  Source: [miniaudio.h:5214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5214) · [LMX adapter: audio.lm2:48908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48908) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:48908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48908)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_735dc062050d17cc).

  <a id="reading-method-capi_735dc062050d17cc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48961)

  **Call shape [`ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48961):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_velocity(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52175) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  Source: [miniaudio.h:5212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5212) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e276859a4c8f0ccc).

  <a id="reading-method-capi_e276859a4c8f0ccc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48970)

  **Call shape [`ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48970):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_set_world_up(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52211) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  Source: [miniaudio.h:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5216) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:48934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48934)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9474cf2393becd86).

  <a id="reading-method-capi_9474cf2393becd86"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48995)

  **Call shape [`ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48995):**

  ```lm2
  audio.miniaudio\ma_spatializer_listener_uninit(input_pListener input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:52089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52089) · [LMX adapter: audio.lm2:48987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48987)

  Source: [miniaudio.h:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5204) · [LMX adapter: audio.lm2:48987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48987) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48987)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a1880f9cecc3f73).

  <a id="reading-method-capi_6a1880f9cecc3f73"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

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

- [`audio.ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39727)

  **Call shape [`ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39727):**

  ```lm2
  audio.miniaudio\ma_spatializer_config_init(input_channelsIn input_channelsOut)
  ```

  **Implementation in header:** [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250) · [LMX adapter: audio.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39721)

  Source: [miniaudio.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5244) · [LMX adapter: audio.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39721) · [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250) · [LMX adapter: audio.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39721)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e8632896e86651b9).

  <a id="reading-method-capi_e8632896e86651b9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50770)

  **Call shape [`ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50770):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_attenuation_model(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52885) · [LMX adapter: audio.lm2:50764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50764)

  Source: [miniaudio.h:5289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5289) · [LMX adapter: audio.lm2:50764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50764) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82e1220098553ced).

  <a id="reading-method-capi_82e1220098553ced"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43671)

  **Call shape [`ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L43671):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_cone(input_pSpatializer input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013) · [LMX adapter: audio.lm2:43662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43662)

  Source: [miniaudio.h:5303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5303) · [LMX adapter: audio.lm2:43662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43662) · [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013) · [LMX adapter: audio.lm2:43662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43662)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42e42171b9d81275).

  <a id="reading-method-capi_42e42171b9d81275"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50806)

  **Call shape [`ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50806):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_direction(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53095) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800)

  Source: [miniaudio.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5311) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea7a5598c2636019).

  <a id="reading-method-capi_ea7a5598c2636019"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50724)

  **Call shape [`ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50724):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_directional_attenuation_factor(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53059) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5307) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f7680dc46890c3bb).

  <a id="reading-method-capi_f7680dc46890c3bb"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50730)

  **Call shape [`ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50730):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_doppler_factor(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53041) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5305) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_68463ec0b9f10c57).

  <a id="reading-method-capi_68463ec0b9f10c57"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43566)

  **Call shape [`ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43566):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_b9d51b47c6d6f568"></a>
  **LMX example · `ma_spatializer_get_heap_size`**

  Position one mono source between left and right speakers. Check a 256-byte workspace before creating the spatializer.

  ```lm2
  PlaceSound:
      const: monoToStereo :@audio.miniaudio\ma_spatializer_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_spatializer_get_heap_size(monoToStereo, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 256
  ```

  The query sizes the selected layout of one input and two outputs.

  **Implementation in header:** [miniaudio.h:52352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52352) · [LMX adapter: audio.lm2:43557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43557)

  Source: [miniaudio.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5279) · [LMX adapter: audio.lm2:43557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43557) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5242) · [LMX adapter: audio.lm2:43557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43557)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9d51b47c6d6f568).

  <a id="reading-method-capi_b9d51b47c6d6f568"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L50790)

  **Call shape [`ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L50790):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_input_channels(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52858) · [LMX adapter: audio.lm2:50784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50784)

  Source: [miniaudio.h:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5286) · [LMX adapter: audio.lm2:50784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50784) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50784)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e6fe9642584220d3).

  <a id="reading-method-capi_e6fe9642584220d3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43657)

  **Call shape [`ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43657):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_master_volume(input_pSpatializer input_pVolume)
  ```

  **Implementation in header:** [miniaudio.h:52849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52849) · [LMX adapter: audio.lm2:43649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43649)

  Source: [miniaudio.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5285) · [LMX adapter: audio.lm2:43649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43649) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:43649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a1dfde1e6d7ab78e).

  <a id="reading-method-capi_a1dfde1e6d7ab78e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50736)

  **Call shape [`ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50736):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_max_distance(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52993) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5301) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9c8b96516f57451).

  <a id="reading-method-capi_b9c8b96516f57451"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50742)

  **Call shape [`ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50742):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_max_gain(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52957) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5297) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_71747e08d7747322).

  <a id="reading-method-capi_71747e08d7747322"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50748)

  **Call shape [`ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50748):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_min_distance(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52975) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5299) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_192fc6c2bb762317).

  <a id="reading-method-capi_192fc6c2bb762317"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50754)

  **Call shape [`ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50754):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_min_gain(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52939) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5295) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fac289ca702cb28a).

  <a id="reading-method-capi_fac289ca702cb28a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L50796)

  **Call shape [`ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L50796):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_output_channels(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52867) · [LMX adapter: audio.lm2:50784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50784)

  Source: [miniaudio.h:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5287) · [LMX adapter: audio.lm2:50784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50784) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50784)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_358e3ed249959666).

  <a id="reading-method-capi_358e3ed249959666"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50812)

  **Call shape [`ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50812):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_position(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53077) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800)

  Source: [miniaudio.h:5309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5309) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e95ef7544289afcd).

  <a id="reading-method-capi_e95ef7544289afcd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50780)

  **Call shape [`ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50780):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_positioning(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52903) · [LMX adapter: audio.lm2:50774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50774)

  Source: [miniaudio.h:5291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5291) · [LMX adapter: audio.lm2:50774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50774) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2f366b600d790563).

  <a id="reading-method-capi_2f366b600d790563"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L43644)

  **Call shape [`ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L43644):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_relative_position_and_direction(input_pSpatializer input_pListener input_pRelativePos input_pRelativeDir)
  ```

  **Implementation in header:** [miniaudio.h:53122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53122) · [LMX adapter: audio.lm2:43633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43633)

  Source: [miniaudio.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5314) · [LMX adapter: audio.lm2:43633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43633) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:43633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43633)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09a4343e6e7fa083).

  <a id="reading-method-capi_09a4343e6e7fa083"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50760)

  **Call shape [`ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50760):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_rolloff(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52921) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  Source: [miniaudio.h:5293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5293) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_69d4e13c583315b2).

  <a id="reading-method-capi_69d4e13c583315b2"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50818)

  **Call shape [`ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50818):**

  ```lm2
  audio.miniaudio\ma_spatializer_get_velocity(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53113) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800)

  Source: [miniaudio.h:5313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5313) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:50800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50800)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e95a2e5b73334fe).

  <a id="reading-method-capi_6e95a2e5b73334fe"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L43552)

  **Call shape [`ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L43552):**

  ```lm2
  audio.miniaudio\ma_spatializer_init(input_pConfig input_pAllocationCallbacks input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52446) · [LMX adapter: audio.lm2:43540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43540)

  Source: [miniaudio.h:5281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5281) · [LMX adapter: audio.lm2:43540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43540) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:43540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c73b84bb907b2a3a).

  <a id="reading-method-capi_c73b84bb907b2a3a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43535)

  **Call shape [`ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43535):**

  ```lm2
  audio.miniaudio\ma_spatializer_init_preallocated(input_pConfig input_pHeap input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52374) · [LMX adapter: audio.lm2:43523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43523)

  Source: [miniaudio.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5280) · [LMX adapter: audio.lm2:43523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43523) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5242) · [LMX adapter: audio.lm2:43523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43523)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c87aa88681bf0848).

  <a id="reading-method-capi_c87aa88681bf0848"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49055)

  **Call shape [`ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49055):**

  ```lm2
  audio.miniaudio\ma_spatializer_process_pcm_frames(input_pSpatializer input_pListener input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534) · [LMX adapter: audio.lm2:49038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49038)

  Source: [miniaudio.h:5283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5283) · [LMX adapter: audio.lm2:49038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49038) · [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534) · [LMX adapter: audio.lm2:49038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49038)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b91a456fe125378).

  <a id="reading-method-capi_9b91a456fe125378"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L49007)

  **Call shape [`ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L49007):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_attenuation_model(input_pSpatializer input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876) · [LMX adapter: audio.lm2:49000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49000)

  Source: [miniaudio.h:5288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5288) · [LMX adapter: audio.lm2:49000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49000) · [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876) · [LMX adapter: audio.lm2:49000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49000)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a554a67d51ccb2b).

  <a id="reading-method-capi_7a554a67d51ccb2b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48872)

  **Call shape [`ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48872):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_cone(input_pSpatializer input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002) · [LMX adapter: audio.lm2:48863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48863)

  Source: [miniaudio.h:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5302) · [LMX adapter: audio.lm2:48863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48863) · [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002) · [LMX adapter: audio.lm2:48863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48863)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e295d892de072637).

  <a id="reading-method-capi_e295d892de072637"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48885)

  **Call shape [`ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48885):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_direction(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53086) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876)

  Source: [miniaudio.h:5310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5310) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_606de4b19c90b35a).

  <a id="reading-method-capi_606de4b19c90b35a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L48779)

  **Call shape [`ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L48779):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_directional_attenuation_factor(input_pSpatializer input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050) · [LMX adapter: audio.lm2:48772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48772)

  Source: [miniaudio.h:5306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5306) · [LMX adapter: audio.lm2:48772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48772) · [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050) · [LMX adapter: audio.lm2:48772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48772)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775ec5c62b2923e7).

  <a id="reading-method-capi_775ec5c62b2923e7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L48790)

  **Call shape [`ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L48790):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_doppler_factor(input_pSpatializer input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032) · [LMX adapter: audio.lm2:48783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48783)

  Source: [miniaudio.h:5304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5304) · [LMX adapter: audio.lm2:48783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48783) · [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032) · [LMX adapter: audio.lm2:48783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48783)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_888f654ae1ef9818).

  <a id="reading-method-capi_888f654ae1ef9818"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L48858)

  **Call shape [`ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L48858):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_master_volume(input_pSpatializer input_volume)
  ```

  **Implementation in header:** [miniaudio.h:52840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52840) · [LMX adapter: audio.lm2:48849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48849)

  Source: [miniaudio.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5284) · [LMX adapter: audio.lm2:48849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48849) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:48849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48849)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a0c7284301dab4e).

  <a id="reading-method-capi_5a0c7284301dab4e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48801)

  **Call shape [`ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48801):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_max_distance(input_pSpatializer input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984) · [LMX adapter: audio.lm2:48794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48794)

  Source: [miniaudio.h:5300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5300) · [LMX adapter: audio.lm2:48794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48794) · [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984) · [LMX adapter: audio.lm2:48794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48794)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ecfbe209202cea1b).

  <a id="reading-method-capi_ecfbe209202cea1b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48812)

  **Call shape [`ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48812):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_max_gain(input_pSpatializer input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948) · [LMX adapter: audio.lm2:48805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48805)

  Source: [miniaudio.h:5296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5296) · [LMX adapter: audio.lm2:48805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48805) · [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948) · [LMX adapter: audio.lm2:48805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48805)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84f3f9c0f04c2c28).

  <a id="reading-method-capi_84f3f9c0f04c2c28"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48823)

  **Call shape [`ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48823):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_min_distance(input_pSpatializer input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966) · [LMX adapter: audio.lm2:48816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48816)

  Source: [miniaudio.h:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5298) · [LMX adapter: audio.lm2:48816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48816) · [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966) · [LMX adapter: audio.lm2:48816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b9afce00dc5df06).

  <a id="reading-method-capi_9b9afce00dc5df06"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48834)

  **Call shape [`ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48834):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_min_gain(input_pSpatializer input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930) · [LMX adapter: audio.lm2:48827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48827)

  Source: [miniaudio.h:5294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5294) · [LMX adapter: audio.lm2:48827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48827) · [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930) · [LMX adapter: audio.lm2:48827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48827)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae8d46e9ffdecd32).

  <a id="reading-method-capi_ae8d46e9ffdecd32"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48894)

  **Call shape [`ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48894):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_position(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53068) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876)

  Source: [miniaudio.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5308) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_001e7b913ab0ac2e).

  <a id="reading-method-capi_001e7b913ab0ac2e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L49020)

  **Call shape [`ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L49020):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_positioning(input_pSpatializer input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:52894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52894) · [LMX adapter: audio.lm2:49012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49012)

  Source: [miniaudio.h:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5290) · [LMX adapter: audio.lm2:49012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49012) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:49012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49012)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77d6b4c5bb2e7c4f).

  <a id="reading-method-capi_77d6b4c5bb2e7c4f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48845)

  **Call shape [`ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48845):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_rolloff(input_pSpatializer input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:52912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52912) · [LMX adapter: audio.lm2:48838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48838)

  Source: [miniaudio.h:5292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5292) · [LMX adapter: audio.lm2:48838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48838) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:48838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48838)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f1994acc51bdcbba).

  <a id="reading-method-capi_f1994acc51bdcbba"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48903)

  **Call shape [`ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48903):**

  ```lm2
  audio.miniaudio\ma_spatializer_set_velocity(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53104) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876)

  Source: [miniaudio.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5312) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:48876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2288b7ede4691ce0).

  <a id="reading-method-capi_2288b7ede4691ce0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49033)

  **Call shape [`ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49033):**

  ```lm2
  audio.miniaudio\ma_spatializer_uninit(input_pSpatializer input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:52477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52477) · [LMX adapter: audio.lm2:49025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49025)

  Source: [miniaudio.h:5282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5282) · [LMX adapter: audio.lm2:49025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49025) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49025)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7b51af7f515e623).

  <a id="reading-method-capi_e7b51af7f515e623"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
