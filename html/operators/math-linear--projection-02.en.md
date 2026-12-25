# Cameras and projections — 2

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-projection"></a>
## Cameras and projections

View and projection matrices and conversion between screen and spatial coordinates.


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |

- [`math.linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26788)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26788):**

  ```lm2
  math.linear\cglm\glms_look_anyup_lh_zo(input_eye input_dir)
  ```

  <a id="worked-capi_09740d3b64c3e7a9"></a>
  **LMX example · `glms_look_anyup_lh_zo`**

  Collect the inputs of `glms_look_anyup_lh_zo` in one method description.

  ```lm2
  ReadGlmsLookAnyupLhZo:
      eye :math.linear\cglm\vec3s
      dir :math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_look_anyup_lh_zo(eye dir)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  Source: [view_lh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764) · [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09740d3b64c3e7a9).

  <a id="reading-method-capi_09740d3b64c3e7a9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26796)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26796):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_no(input_eye input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  Source: [view_rh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764) · [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8d3e73eaa63d79).

  <a id="reading-method-capi_7b8d3e73eaa63d79"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26804)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26804):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_zo(input_eye input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  Source: [view_rh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764) · [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ffe9a17e279dc06).

  <a id="reading-method-capi_0ffe9a17e279dc06"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26826)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26826):**

  ```lm2
  math.linear\cglm\glms_look_lh_no(input_eye input_dir input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  Source: [view_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808) · [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a8bc0b2cb215c6a).

  <a id="reading-method-capi_9a8bc0b2cb215c6a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26835)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26835):**

  ```lm2
  math.linear\cglm\glms_look_lh_zo(input_eye input_dir input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  Source: [view_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808) · [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6af50cad745f7032).

  <a id="reading-method-capi_6af50cad745f7032"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26844)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26844):**

  ```lm2
  math.linear\cglm\glms_look_rh_no(input_eye input_dir input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  Source: [view_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808) · [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40a0b0707f7dac41).

  <a id="reading-method-capi_40a0b0707f7dac41"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26853)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26853):**

  ```lm2
  math.linear\cglm\glms_look_rh_zo(input_eye input_dir input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  Source: [view_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808) · [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbf4a7a5724b4678).

  <a id="reading-method-capi_cbf4a7a5724b4678"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L26724)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L26724):**

  ```lm2
  math.linear\cglm\glms_lookat(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-359) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  Source: [cam.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-346) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715) · [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-359) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43f0acc7e99bbd3a).

  <a id="reading-method-capi_43f0acc7e99bbd3a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26733)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26733):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  Source: [view_lh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715) · [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0370c64d648e127b).

  <a id="reading-method-capi_0370c64d648e127b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26742)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L26742):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  Source: [view_lh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715) · [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a217275c227707ac).

  <a id="reading-method-capi_a217275c227707ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26751)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L26751):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  Source: [view_rh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715) · [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9412f11cb0b87e89).

  <a id="reading-method-capi_9412f11cb0b87e89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26760)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L26760):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  Source: [view_rh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-24) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715) · [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:26715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6f9461059b5c6ac).

  <a id="reading-method-capi_b6f9461059b5c6ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |

- [`math.linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9201)

  set up orthographic projection matrix

  **Result:** result matrix

  **Call shape [`glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9201):**

  ```lm2
  math.linear\cglm\glms_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-127) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-114) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-127) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1140c4b5192df8f).

  <a id="reading-method-capi_f1140c4b5192df8f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27154)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27154):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb(input_box)
  ```

  <a id="worked-capi_cb08f8681bfadbe0"></a>
  **LMX example · `glms_ortho_aabb`**

  Collect the inputs of `glms_ortho_aabb` in one method description.

  ```lm2
  ReadGlmsOrthoAabb:
      box :@[]math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_ortho_aabb(box)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-151) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  Source: [cam.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-141) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147) · [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-151) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb08f8681bfadbe0).

  <a id="reading-method-capi_cb08f8681bfadbe0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27162)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27162):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_no(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  Source: [ortho_lh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147) · [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09697bbe411254c5).

  <a id="reading-method-capi_09697bbe411254c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27170)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27170):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_zo(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  Source: [ortho_lh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147) · [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10aa8b6f459b1a4e).

  <a id="reading-method-capi_10aa8b6f459b1a4e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21853)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21853):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-174) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [cam.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-163) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-174) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec946bf0b253f641).

  <a id="reading-method-capi_ec946bf0b253f641"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21862)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21862):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_lh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd9958621b510a50).

  <a id="reading-method-capi_cd9958621b510a50"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21871)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21871):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_lh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cc4bbab08e89593).

  <a id="reading-method-capi_2cc4bbab08e89593"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21880)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21880):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_rh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8241b7afb8de84a).

  <a id="reading-method-capi_f8241b7afb8de84a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21889)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21889):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_rh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-75) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_029490eed82abf94).

  <a id="reading-method-capi_029490eed82abf94"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21897)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21897):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-197) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [cam.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-186) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-197) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf0825ce942ed326).

  <a id="reading-method-capi_bf0825ce942ed326"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21906)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21906):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_lh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2d8ac2724d762ce).

  <a id="reading-method-capi_b2d8ac2724d762ce"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21915)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21915):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_lh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc4ede751d3b5e3d).

  <a id="reading-method-capi_fc4ede751d3b5e3d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21924)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21924):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_rh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b0c9cab8557f9e3f).

  <a id="reading-method-capi_b0c9cab8557f9e3f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21933)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21933):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  Source: [ortho_rh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-98) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844) · [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8d5eac1a464db33).

  <a id="reading-method-capi_a8d5eac1a464db33"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27178)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27178):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_no(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  Source: [ortho_rh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147) · [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba57767fe61810ff).

  <a id="reading-method-capi_ba57767fe61810ff"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27186)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27186):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_zo(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  Source: [ortho_rh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147) · [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a08ed77a99e538eb).

  <a id="reading-method-capi_a08ed77a99e538eb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L8914)

  set up unit orthographic projection matrix

  **Result:** result matrix

  **Call shape [`glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L8914):**

  ```lm2
  math.linear\cglm\glms_ortho_default(input_aspect)
  ```

  **Implementation in header:** [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-217) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [cam.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-209) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-217) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26fb6b9d3dd4f2c6).

  <a id="reading-method-capi_26fb6b9d3dd4f2c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8921)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8921):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_no(input_aspect)
  ```

  **Implementation in header:** [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [ortho_lh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0081e6306049c67).

  <a id="reading-method-capi_c0081e6306049c67"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8928)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8928):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_zo(input_aspect)
  ```

  **Implementation in header:** [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [ortho_lh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a1681fcd0fae9fe).

  <a id="reading-method-capi_7a1681fcd0fae9fe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8935)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8935):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_no(input_aspect)
  ```

  **Implementation in header:** [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [ortho_rh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_070dc813de3d8a90).

  <a id="reading-method-capi_070dc813de3d8a90"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8942)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8942):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_zo(input_aspect)
  ```

  **Implementation in header:** [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [ortho_rh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-121) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73362d7bf4721d32).

  <a id="reading-method-capi_73362d7bf4721d32"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L8867)

  set up orthographic projection matrix with given CUBE size

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L8867):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s(input_aspect input_size)
  ```

  **Implementation in header:** [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-238) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  Source: [cam.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-229) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859) · [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-238) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23cdee86e89495ed).

  <a id="reading-method-capi_23cdee86e89495ed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8876)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8876):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_no(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  Source: [ortho_lh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859) · [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ab0639acd51f4b73).

  <a id="reading-method-capi_ab0639acd51f4b73"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8885)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8885):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_zo(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  Source: [ortho_lh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859) · [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9233f7ad1040bbb2).

  <a id="reading-method-capi_9233f7ad1040bbb2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8894)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8894):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_no(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  Source: [ortho_rh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859) · [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09061111d44b5cd7).

  <a id="reading-method-capi_09061111d44b5cd7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8903)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8903):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_zo(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  Source: [ortho_rh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-137) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859) · [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a7a5a0f1deca5d8).

  <a id="reading-method-capi_9a7a5a0f1deca5d8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9213)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9213):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [ortho_lh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f1384d8f738880e).

  <a id="reading-method-capi_1f1384d8f738880e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9225)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9225):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [ortho_lh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bdc9037988ac585).

  <a id="reading-method-capi_3bdc9037988ac585"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9237)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9237):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [ortho_rh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6c2cc7df2681f75c).

  <a id="reading-method-capi_6c2cc7df2681f75c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9249)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9249):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [ortho_rh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-30) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1401b99b2956009).

  <a id="reading-method-capi_a1401b99b2956009"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math.linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12659)

  returns aspect ratio of perspective projection

  **Call shape [`glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12659):**

  ```lm2
  math.linear\cglm\glms_persp_aspect(input_proj)
  ```

  **Implementation in header:** [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-613) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [cam.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-606) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-613) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_727b8556ccba77e2).

  <a id="reading-method-capi_727b8556ccba77e2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12665)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12665):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_no(input_proj)
  ```

  **Implementation in header:** [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_lh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6aed8cb3d6c8503).

  <a id="reading-method-capi_f6aed8cb3d6c8503"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12671)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12671):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_zo(input_proj)
  ```

  **Implementation in header:** [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_lh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497775c12ef21b3b).

  <a id="reading-method-capi_497775c12ef21b3b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12677)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12677):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_no(input_proj)
  ```

  **Implementation in header:** [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_rh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b3f3182cb6c3965).

  <a id="reading-method-capi_6b3f3182cb6c3965"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12683)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12683):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_zo(input_proj)
  ```

  **Implementation in header:** [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_rh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-282) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_67f587c0f61bbb73).

  <a id="reading-method-capi_67f587c0f61bbb73"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18731)

  decomposes frustum values of perspective projection.

  **Call shape [`glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18731):**

  ```lm2
  math.linear\cglm\glms_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-436) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  Source: [cam.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-423) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719) · [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-436) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_317f1913f812243e).

  <a id="reading-method-capi_317f1913f812243e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L18502)

  decomposes far value of perspective projection.

  **Call shape [`glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L18502):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far(input_proj input_farZ)
  ```

  **Implementation in header:** [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-552) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  Source: [cam.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-544) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495) · [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-552) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_146fe14a5465c91a).

  <a id="reading-method-capi_146fe14a5465c91a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18509)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18509):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  Source: [persp_lh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495) · [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da06b228a2e0d2d7).

  <a id="reading-method-capi_da06b228a2e0d2d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18516)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18516):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  Source: [persp_lh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495) · [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf070b929dc97aed).

  <a id="reading-method-capi_cf070b929dc97aed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18523)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18523):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  Source: [persp_rh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495) · [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0749a9d7d6e2349d).

  <a id="reading-method-capi_0749a9d7d6e2349d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18530)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18530):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  Source: [persp_rh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-238) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495) · [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d9bc553dc310b7f8).

  <a id="reading-method-capi_d9bc553dc310b7f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18744)

  decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18744):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  Source: [persp_lh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719) · [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec3f4c2c19987a43).

  <a id="reading-method-capi_ec3f4c2c19987a43"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18757)

  decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18757):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  Source: [persp_lh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719) · [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64c4d849a4684601).

  <a id="reading-method-capi_64c4d849a4684601"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L18541)

  decomposes near value of perspective projection.

  **Call shape [`glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L18541):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near(input_proj input_nearZ)
  ```

  **Implementation in header:** [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-572) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  Source: [cam.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-564) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534) · [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-572) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020e3d1e6c4dd00c).

  <a id="reading-method-capi_020e3d1e6c4dd00c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18548)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18548):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  Source: [persp_lh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534) · [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_806aeb9f9096b8e5).

  <a id="reading-method-capi_806aeb9f9096b8e5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18555)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18555):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  Source: [persp_lh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534) · [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b94e4323bd0f69b3).

  <a id="reading-method-capi_b94e4323bd0f69b3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18562)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18562):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  Source: [persp_rh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534) · [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6668845928c281b8).

  <a id="reading-method-capi_6668845928c281b8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18569)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18569):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  Source: [persp_rh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-252) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534) · [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fdc9f968f4f83ab).

  <a id="reading-method-capi_8fdc9f968f4f83ab"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18770)

  decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18770):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  Source: [persp_rh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719) · [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e4793fb5c81a4d).

  <a id="reading-method-capi_a0e4793fb5c81a4d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18783)

  decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18783):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  Source: [persp_rh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-147) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719) · [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:18719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b66635156a996f5c).

  <a id="reading-method-capi_b66635156a996f5c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18582)

  decomposes left and right values of perspective projection. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18582):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x(input_proj input_left input_right)
  ```

  **Implementation in header:** [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-482) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  Source: [cam.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-472) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574) · [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-482) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21b038fe0d96fc2a).

  <a id="reading-method-capi_21b038fe0d96fc2a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18591)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18591):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  Source: [persp_lh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574) · [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0363e52d2304e3b).

  <a id="reading-method-capi_a0363e52d2304e3b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18600)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18600):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  Source: [persp_lh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574) · [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac975e19d643be21).

  <a id="reading-method-capi_ac975e19d643be21"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18609)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18609):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  Source: [persp_rh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574) · [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e03e0470b719a41c).

  <a id="reading-method-capi_e03e0470b719a41c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18618)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18618):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  Source: [persp_rh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-184) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574) · [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cee3a675da2553a).

  <a id="reading-method-capi_8cee3a675da2553a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18678)

  decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18678):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-506) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  Source: [cam.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-496) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670) · [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-506) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1ef96130d4e2fcc).

  <a id="reading-method-capi_f1ef96130d4e2fcc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18687)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18687):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  Source: [persp_lh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670) · [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60c5d5de8fc47027).

  <a id="reading-method-capi_60c5d5de8fc47027"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18696)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18696):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  Source: [persp_lh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670) · [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff90067dcf6651c).

  <a id="reading-method-capi_7ff90067dcf6651c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18705)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18705):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  Source: [persp_rh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670) · [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fe8a88010a51267).

  <a id="reading-method-capi_7fe8a88010a51267"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18714)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18714):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  Source: [persp_rh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-202) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670) · [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:18670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18670)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93ac8ab3b3e9c4ab).

  <a id="reading-method-capi_93ac8ab3b3e9c4ab"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18630)

  decomposes near and far values of perspective projection. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18630):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-530) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  Source: [cam.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-520) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622) · [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-530) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46883c1029828ded).

  <a id="reading-method-capi_46883c1029828ded"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18639)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18639):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  Source: [persp_lh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622) · [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89f13c0724186a0b).

  <a id="reading-method-capi_89f13c0724186a0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18648)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18648):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  Source: [persp_lh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622) · [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c90d43c56f83ff1c).

  <a id="reading-method-capi_c90d43c56f83ff1c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18657)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18657):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  Source: [persp_rh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622) · [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d97762d74148a1d0).

  <a id="reading-method-capi_d97762d74148a1d0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18666)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18666):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  Source: [persp_rh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-220) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622) · [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:18622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18622)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7940d15213e6b6e9).

  <a id="reading-method-capi_7940d15213e6b6e9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L18458)

  decomposes frustum values of perspective projection. this makes easy to get all values at once

  **Call shape [`glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L18458):**

  ```lm2
  math.linear\cglm\glms_persp_decompv(input_proj input_dest)
  ```

  **Implementation in header:** [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-460) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  Source: [cam.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-451) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451) · [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-460) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a127b992de40d24).

  <a id="reading-method-capi_8a127b992de40d24"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18466)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18466):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  Source: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451) · [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ea45725ff56c760).

  <a id="reading-method-capi_3ea45725ff56c760"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18474)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18474):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  Source: [persp_lh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451) · [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70be4f0804705ded).

  <a id="reading-method-capi_70be4f0804705ded"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18482)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18482):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  Source: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451) · [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7a8bcec955d57ef).

  <a id="reading-method-capi_f7a8bcec955d57ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18490)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18490):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  Source: [persp_rh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-169) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451) · [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18451)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cba24e0e5cac85e4).

  <a id="reading-method-capi_cba24e0e5cac85e4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12689)

  returns field of view angle along the Y-axis (in radians)

  **Call shape [`glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12689):**

  ```lm2
  math.linear\cglm\glms_persp_fovy(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-594) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [cam.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-584) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-594) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce09f01c2a304b78).

  <a id="reading-method-capi_ce09f01c2a304b78"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12696)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12696):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_lh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa13952043a1eba5).

  <a id="reading-method-capi_fa13952043a1eba5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12703)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12703):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_lh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bff0d434e00648db).

  <a id="reading-method-capi_bff0d434e00648db"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12710)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12710):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_rh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42a6c5d4145d4d93).

  <a id="reading-method-capi_42a6c5d4145d4d93"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12717)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12717):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  Source: [persp_rh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-266) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12653)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df9cf8d37d0458dd).

  <a id="reading-method-capi_df9cf8d37d0458dd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18410)

  returns sizes of near and far planes of perspective projection

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18410):**

  ```lm2
  math.linear\cglm\glms_persp_sizes(input_proj input_fovy)
  ```

  <a id="worked-capi_dbf22ce736f6e7ae"></a>
  **LMX example · `glms_persp_sizes`**

  Collect the inputs of `glms_persp_sizes` in one method description.

  ```lm2
  ReadGlmsPerspSizes:
      proj :math.linear\cglm\mat4s
      fovy :float
      return: math.linear\cglm\vec4s
      run:
          return: math.linear\cglm\glms_persp_sizes(proj fovy)
  ```

  Calling `run` yields a `vec4s` value that another method of the same input type can receive.

  **Implementation in header:** [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-634) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  Source: [cam.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-625) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401) · [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-634) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbf22ce736f6e7ae).

  <a id="reading-method-capi_dbf22ce736f6e7ae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18419)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18419):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_no(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  Source: [persp_lh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401) · [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2029ce7f70570a3f).

  <a id="reading-method-capi_2029ce7f70570a3f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18428)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18428):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_zo(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  Source: [persp_lh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401) · [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4b25ab316003ca6).

  <a id="reading-method-capi_e4b25ab316003ca6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18437)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18437):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_no(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  Source: [persp_rh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401) · [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07465e0bbf770bf6).

  <a id="reading-method-capi_07465e0bbf770bf6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18446)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18446):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_zo(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  Source: [persp_rh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-295) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401) · [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0822ada43e2b5efe).

  <a id="reading-method-capi_0822ada43e2b5efe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-perspective"></a>
### Perspective projection

| Arguments | Meaning and use |
| --- | --- |
| `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `fovy`, `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `proj`, `deltaFar` | Existing projection matrix and the change to the far-plane distance in `persp_move_far`. |

- [`math.linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18365)

  extend perspective projection matrix's far distance

  **Call shape [`glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18365):**

  ```lm2
  math.linear\cglm\glms_persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_persp_move_far(prooj.raw, deltaFar) to avoid create new mat4
  each time

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-287) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  Source: [cam.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-273) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357) · [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-287) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_203c07f250f26c48).

  <a id="reading-method-capi_203c07f250f26c48"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18373)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18373):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_persp_move_far_lh_no(prooj.raw, deltaFar) to avoid create new mat4
  each time

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  Source: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357) · [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db84cbdd5bed751d).

  <a id="reading-method-capi_db84cbdd5bed751d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18381)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18381):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_persp_move_far_lh_zo(prooj.raw, deltaFar) to avoid create new mat4
  each time

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  Source: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357) · [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02969ceea6818f43).

  <a id="reading-method-capi_02969ceea6818f43"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18389)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18389):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_persp_move_far_rh_no(prooj.raw, deltaFar) to avoid create new mat4
  each time
  s
  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  Source: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357) · [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12273153bc636f10).

  <a id="reading-method-capi_12273153bc636f10"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18397)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18397):**

  ```lm2
  math.linear\cglm\glms_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_persp_move_far_rh_zo(prooj.raw, deltaFar) to avoid create new mat4
  each time

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  Source: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357) · [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48381b800c7fe813).

  <a id="reading-method-capi_48381b800c7fe813"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9029)

  set up perspective projection matrix

  **Result:** result matrix

  **Call shape [`glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9029):**

  ```lm2
  math.linear\cglm\glms_perspective(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-261) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  Source: [cam.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-250) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019) · [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-261) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acbd7a9725a03166).

  <a id="reading-method-capi_acbd7a9725a03166"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L8949)

  set up perspective projection matrix with default near/far and angle values

  **Result:** result matrix

  **Call shape [`glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L8949):**

  ```lm2
  math.linear\cglm\glms_perspective_default(input_aspect)
  ```

  **Implementation in header:** [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-308) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [cam.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-299) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-308) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05ee83529e94526).

  <a id="reading-method-capi_d05ee83529e94526"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8957)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8957):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_no(input_aspect)
  ```

  **Implementation in header:** [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [persp_lh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f5852e54acf103e).

  <a id="reading-method-capi_7f5852e54acf103e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8965)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8965):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_zo(input_aspect)
  ```

  **Implementation in header:** [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [persp_lh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5049cbfd010e577f).

  <a id="reading-method-capi_5049cbfd010e577f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8973)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8973):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_no(input_aspect)
  ```

  **Implementation in header:** [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [persp_rh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95a6a00950442119).

  <a id="reading-method-capi_95a6a00950442119"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8981)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8981):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_zo(input_aspect)
  ```

  **Implementation in header:** [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  Source: [persp_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-109) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907) · [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bffdeff116f5122).

  <a id="reading-method-capi_9bffdeff116f5122"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9039)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9039):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  Source: [persp_lh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019) · [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78469157eda37f43).

  <a id="reading-method-capi_78469157eda37f43"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9049)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9049):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  Source: [persp_lh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019) · [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_086850efdf03ce64).

  <a id="reading-method-capi_086850efdf03ce64"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18321)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18321):**

  ```lm2
  math.linear\cglm\glms_perspective_resize(input_proj input_aspect)
  ```

  <a id="worked-capi_b527f48e4bbd3e13"></a>
  **LMX example · `glms_perspective_resize`**

  Collect the inputs of `glms_perspective_resize` in one method description.

  ```lm2
  ReadGlmsPerspectiveResize:
      proj :math.linear\cglm\mat4s
      aspect :float
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_perspective_resize(proj aspect)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_perspective_resize(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-334) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  Source: [cam.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-320) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312) · [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-334) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b527f48e4bbd3e13).

  <a id="reading-method-capi_b527f48e4bbd3e13"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18329)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18329):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_perspective_resize_lh_no(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  Source: [persp_lh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312) · [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8e4d9f40346b44).

  <a id="reading-method-capi_7b8e4d9f40346b44"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18337)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18337):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_perspective_resize_lh_zo(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  Source: [persp_lh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312) · [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cd63af4eec70912).

  <a id="reading-method-capi_2cd63af4eec70912"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18345)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18345):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_perspective_resize_rh_no(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  Source: [persp_rh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312) · [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_624605cf1ca8ece3).

  <a id="reading-method-capi_624605cf1ca8ece3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18353)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18353):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_perspective_resize_rh_zo(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  Source: [persp_rh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-125) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312) · [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5feaf4d38b463d7).

  <a id="reading-method-capi_f5feaf4d38b463d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9059)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9059):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  Source: [persp_rh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019) · [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15864f3a137a5610).

  <a id="reading-method-capi_15864f3a137a5610"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9069)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9069):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  Source: [persp_rh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-67) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019) · [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9019)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee93ccd9bba05e03).

  <a id="reading-method-capi_ee93ccd9bba05e03"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math.linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L22292)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project`](../../docs/core_catalog/bindings/math.lm2#L22292):**

  ```lm2
  math.linear\cglm\glms_project(input_pos input_m input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  or in struct api:
  MVP = mat4_mul(mat4_mul(proj, view), model)

  </details>

  **Implementation in header:** [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-115) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  Source: [project.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-98) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281) · [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-115) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3dfb8257f9b47659).

  <a id="reading-method-capi_3dfb8257f9b47659"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22301)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22301):**

  ```lm2
  math.linear\cglm\glms_project_no(input_pos input_m input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  Source: [project_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-59) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281) · [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30eb40f2a4ebc6b9).

  <a id="reading-method-capi_30eb40f2a4ebc6b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22227)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22227):**

  ```lm2
  math.linear\cglm\glms_project_z(input_v input_m)
  ```

  <a id="worked-capi_2626947d4b191f63"></a>
  **LMX example · `glms_project_z`**

  Measure how far the result of `glms_project_z` lies from `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\glms_project_z(v m)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  or in struct api:
  MVP = mat4_mul(mat4_mul(proj, view), model)

  </details>

  **Implementation in header:** [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-138) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218)

  Source: [project.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-121) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218) · [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-138) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2626947d4b191f63).

  <a id="reading-method-capi_2626947d4b191f63"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22235)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22235):**

  ```lm2
  math.linear\cglm\glms_project_z_no(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218)

  Source: [project_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-80) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218) · [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_372879c1aeb074a4).

  <a id="reading-method-capi_372879c1aeb074a4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22243)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22243):**

  ```lm2
  math.linear\cglm\glms_project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218)

  Source: [project_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218) · [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-94) · [LMX adapter: math.lm2:22218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84bb75307d63dd1f).

  <a id="reading-method-capi_84bb75307d63dd1f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22310)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22310):**

  ```lm2
  math.linear\cglm\glms_project_zo(input_pos input_m input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  Source: [project_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281) · [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf4d8199b0e1b06).

  <a id="reading-method-capi_9bf4d8199b0e1b06"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22319)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22319):**

  ```lm2
  math.linear\cglm\glms_unproject(input_pos input_m input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is same as glm_unprojecti except this function get inverse matrix for
  you.

  [1] space:
  1- if m = proj:     View Space
  2- if m = viewProj: World Space
  3- if m = MVP:      Object Space

  You probably want to map the coordinates into object space
  so use MVP as m

  Computing viewProj and MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  or in struct api:
  MVP = mat4_mul(mat4_mul(proj, view), model)

  </details>

  **Implementation in header:** [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-92) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  Source: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-63) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281) · [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-92) · [LMX adapter: math.lm2:22281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75a3893a2a88cc34).

  <a id="reading-method-capi_75a3893a2a88cc34"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22259)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22259):**

  ```lm2
  math.linear\cglm\glms_unprojecti(input_pos input_invMat input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you don't have ( and don't want to have ) an inverse matrix then use
  glm_unproject version. You may use existing inverse of matrix in somewhere
  else, this is why glm_unprojecti exists to save save inversion cost

  [1] space:
  1- if m = invProj:     View Space
  2- if m = invViewProj: World Space
  3- if m = invMVP:      Object Space

  You probably want to map the coordinates into object space
  so use invMVP as m

  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Implementation in header:** [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-57) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248)

  Source: [project.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-29) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248) · [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-57) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7da7e6789f42802c).

  <a id="reading-method-capi_7da7e6789f42802c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22268)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22268):**

  ```lm2
  math.linear\cglm\glms_unprojecti_no(input_pos input_invMat input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you don't have ( and don't want to have ) an inverse matrix then use
  glm_unproject version. You may use existing inverse of matrix in somewhere
  else, this is why glm_unprojecti exists to save save inversion cost

  [1] space:
  1- if m = invProj:     View Space
  2- if m = invViewProj: World Space
  3- if m = invMVP:      Object Space

  You probably want to map the coordinates into object space
  so use invMVP as m

  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Implementation in header:** [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248)

  Source: [project_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-24) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248) · [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5aeea4e50bfff6f).

  <a id="reading-method-capi_b5aeea4e50bfff6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22277)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22277):**

  ```lm2
  math.linear\cglm\glms_unprojecti_zo(input_pos input_invMat input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you don't have ( and don't want to have ) an inverse matrix then use
  glm_unproject version. You may use existing inverse of matrix in somewhere
  else, this is why glm_unprojecti exists to save save inversion cost

  [1] space:
  1- if m = invProj:     View Space
  2- if m = invViewProj: World Space
  3- if m = invMVP:      Object Space

  You probably want to map the coordinates into object space
  so use invMVP as m

  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Implementation in header:** [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248)

  Source: [project_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-24) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248) · [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:22248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddca34654c2e717c).

  <a id="reading-method-capi_ddca34654c2e717c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
