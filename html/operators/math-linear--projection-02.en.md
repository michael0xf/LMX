# Cameras and projections — 2

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-projection"></a>
## Cameras and projections

View and projection matrices and conversion between screen and spatial coordinates.


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |

- [`math.linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27497)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27497):**

  ```lm2
  math.linear\cglm\glms_look_anyup_lh_zo(input_eye input_dir)
  ```

  <a id="worked-capi_09740d3b64c3e7a9"></a>
  **LMX example · `glms_look_anyup_lh_zo`**

  Collect the inputs of `glms_look_anyup_lh_zo` in one method description.

  ```lm2
  ReadGlmsLookAnyupLhZo:
      math.linear\cglm\vec3s: eye
      math.linear\cglm\vec3s: dir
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

  **Implementation in header:** [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473)

  Source: [view_lh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-69) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473) · [view_lh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09740d3b64c3e7a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27505)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27505):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_no(input_eye input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473)

  Source: [view_rh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-69) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473) · [view_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8d3e73eaa63d79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27513)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27513):**

  ```lm2
  math.linear\cglm\glms_look_anyup_rh_zo(input_eye input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473)

  Source: [view_rh_zo.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-69) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473) · [view_rh_zo.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-83) · [LMX adapter: math.lm2:27473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27473)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ffe9a17e279dc06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27535)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27535):**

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

  **Implementation in header:** [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  Source: [view_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517) · [view_lh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a8bc0b2cb215c6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27544)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27544):**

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

  **Implementation in header:** [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  Source: [view_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517) · [view_lh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6af50cad745f7032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27553)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27553):**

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

  **Implementation in header:** [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  Source: [view_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517) · [view_rh_no.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40a0b0707f7dac41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27562)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27562):**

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

  **Implementation in header:** [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  Source: [view_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517) · [view_rh_zo.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-63) · [LMX adapter: math.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27517)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbf4a7a5724b4678).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L27433)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L27433):**

  ```lm2
  math.linear\cglm\glms_lookat(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-359) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  Source: [cam.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-346) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424) · [cam.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-359) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43f0acc7e99bbd3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27442)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27442):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  Source: [view_lh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-24) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424) · [view_lh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0370c64d648e127b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27451)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27451):**

  ```lm2
  math.linear\cglm\glms_lookat_lh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  Source: [view_lh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-24) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424) · [view_lh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a217275c227707ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27460)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27460):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_no(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  Source: [view_rh_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-24) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424) · [view_rh_no.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_no.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9412f11cb0b87e89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27469)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27469):**

  ```lm2
  math.linear\cglm\glms_lookat_rh_zo(input_eye input_center input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  Source: [view_rh_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-24) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424) · [view_rh_zo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_rh_zo.h&lang=en#line-39) · [LMX adapter: math.lm2:27424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6f9461059b5c6ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |

- [`math.linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9454)

  set up orthographic projection matrix

  **Result:** result matrix

  **Call shape [`glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L9454):**

  ```lm2
  math.linear\cglm\glms_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-127) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  Source: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-114) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382) · [cam.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-127) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1140c4b5192df8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27863)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L27863):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb(input_box)
  ```

  <a id="worked-capi_cb08f8681bfadbe0"></a>
  **LMX example · `glms_ortho_aabb`**

  Collect the inputs of `glms_ortho_aabb` in one method description.

  ```lm2
  ReadGlmsOrthoAabb:
      @[]math.linear\cglm\vec3s: box
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_ortho_aabb(box)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-151) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  Source: [cam.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-141) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856) · [cam.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-151) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb08f8681bfadbe0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27871)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27871):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_no(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  Source: [ortho_lh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-53) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856) · [ortho_lh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09697bbe411254c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27879)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L27879):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_lh_zo(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  Source: [ortho_lh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856) · [ortho_lh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10aa8b6f459b1a4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L22430)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L22430):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-174) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [cam.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-163) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [cam.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-174) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec946bf0b253f641).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22439)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22439):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_lh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-75) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_lh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd9958621b510a50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22448)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22448):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_lh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-75) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cc4bbab08e89593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22457)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22457):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_rh_no.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-75) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_rh_no.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8241b7afb8de84a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22466)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22466):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_p_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_rh_zo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-75) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_rh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_029490eed82abf94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L22474)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L22474):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-197) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [cam.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-186) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [cam.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-197) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf0825ce942ed326).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22483)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22483):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_lh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-98) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_lh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2d8ac2724d762ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22492)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22492):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_lh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_lh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-98) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_lh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc4ede751d3b5e3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22501)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22501):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_no(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_rh_no.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-98) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_rh_no.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b0c9cab8557f9e3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22510)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22510):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_pz_rh_zo(input_box input_padding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  Source: [ortho_rh_zo.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-98) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421) · [ortho_rh_zo.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-111) · [LMX adapter: math.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8d5eac1a464db33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27887)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L27887):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_no(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  Source: [ortho_rh_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-53) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856) · [ortho_rh_no.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba57767fe61810ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27895)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L27895):**

  ```lm2
  math.linear\cglm\glms_ortho_aabb_rh_zo(input_box)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  Source: [ortho_rh_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856) · [ortho_rh_zo.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-65) · [LMX adapter: math.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27856)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a08ed77a99e538eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9167)

  set up unit orthographic projection matrix

  **Result:** result matrix

  **Call shape [`glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9167):**

  ```lm2
  math.linear\cglm\glms_ortho_default(input_aspect)
  ```

  **Implementation in header:** [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-217) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [cam.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-209) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [cam.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-217) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26fb6b9d3dd4f2c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9174)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9174):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_no(input_aspect)
  ```

  **Implementation in header:** [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [ortho_lh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-121) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [ortho_lh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0081e6306049c67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9181)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9181):**

  ```lm2
  math.linear\cglm\glms_ortho_default_lh_zo(input_aspect)
  ```

  **Implementation in header:** [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [ortho_lh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-121) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [ortho_lh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a1681fcd0fae9fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9188)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9188):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_no(input_aspect)
  ```

  **Implementation in header:** [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [ortho_rh_no.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-121) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [ortho_rh_no.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_070dc813de3d8a90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9195)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9195):**

  ```lm2
  math.linear\cglm\glms_ortho_default_rh_zo(input_aspect)
  ```

  **Implementation in header:** [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [ortho_rh_zo.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-121) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [ortho_rh_zo.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-131) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73362d7bf4721d32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9120)

  set up orthographic projection matrix with given CUBE size

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9120):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s(input_aspect input_size)
  ```

  **Implementation in header:** [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-238) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  Source: [cam.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-229) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112) · [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-238) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23cdee86e89495ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9129)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9129):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_no(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  Source: [ortho_lh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-137) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112) · [ortho_lh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ab0639acd51f4b73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9138)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9138):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_lh_zo(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  Source: [ortho_lh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-137) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112) · [ortho_lh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9233f7ad1040bbb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9147)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9147):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_no(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  Source: [ortho_rh_no.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-137) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112) · [ortho_rh_no.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09061111d44b5cd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9156)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9156):**

  ```lm2
  math.linear\cglm\glms_ortho_default_s_rh_zo(input_aspect input_size)
  ```

  **Implementation in header:** [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  Source: [ortho_rh_zo.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-137) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112) · [ortho_rh_zo.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-148) · [LMX adapter: math.lm2:9112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a7a5a0f1deca5d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9466)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9466):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  Source: [ortho_lh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-30) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382) · [ortho_lh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f1384d8f738880e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9478)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9478):**

  ```lm2
  math.linear\cglm\glms_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  Source: [ortho_lh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-30) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382) · [ortho_lh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bdc9037988ac585).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9490)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9490):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  Source: [ortho_rh_no.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-30) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382) · [ortho_rh_no.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_no.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6c2cc7df2681f75c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9502)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9502):**

  ```lm2
  math.linear\cglm\glms_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  Source: [ortho_rh_zo.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-30) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382) · [ortho_rh_zo.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-45) · [LMX adapter: math.lm2:9382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1401b99b2956009).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math.linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13188)

  returns aspect ratio of perspective projection

  **Call shape [`glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13188):**

  ```lm2
  math.linear\cglm\glms_persp_aspect(input_proj)
  ```

  **Implementation in header:** [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-613) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [cam.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-606) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [cam.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-613) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_727b8556ccba77e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13194)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13194):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_no(input_proj)
  ```

  **Implementation in header:** [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_lh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-282) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_lh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6aed8cb3d6c8503).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13200)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13200):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_lh_zo(input_proj)
  ```

  **Implementation in header:** [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_lh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-282) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_lh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497775c12ef21b3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13206)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13206):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_no(input_proj)
  ```

  **Implementation in header:** [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_rh_no.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-282) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_rh_no.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b3f3182cb6c3965).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13212)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13212):**

  ```lm2
  math.linear\cglm\glms_persp_aspect_rh_zo(input_proj)
  ```

  **Implementation in header:** [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_rh_zo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-282) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_rh_zo.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-291) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_67f587c0f61bbb73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L19308)

  decomposes frustum values of perspective projection.

  **Call shape [`glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L19308):**

  ```lm2
  math.linear\cglm\glms_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-436) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  Source: [cam.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-423) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296) · [cam.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-436) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_317f1913f812243e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L19079)

  decomposes far value of perspective projection.

  **Call shape [`glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L19079):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far(input_proj input_farZ)
  ```

  **Implementation in header:** [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-552) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  Source: [cam.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-544) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072) · [cam.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-552) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_146fe14a5465c91a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19086)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19086):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  Source: [persp_lh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-238) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072) · [persp_lh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da06b228a2e0d2d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19093)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19093):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  Source: [persp_lh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-238) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072) · [persp_lh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf070b929dc97aed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19100)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19100):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  Source: [persp_rh_no.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-238) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072) · [persp_rh_no.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0749a9d7d6e2349d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19107)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19107):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  Source: [persp_rh_zo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-238) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072) · [persp_rh_zo.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-248) · [LMX adapter: math.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d9bc553dc310b7f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19321)

  decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19321):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  Source: [persp_lh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-147) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296) · [persp_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec3f4c2c19987a43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19334)

  decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19334):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  Source: [persp_lh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-147) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296) · [persp_lh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64c4d849a4684601).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L19118)

  decomposes near value of perspective projection.

  **Call shape [`glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L19118):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near(input_proj input_nearZ)
  ```

  **Implementation in header:** [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-572) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  Source: [cam.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-564) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111) · [cam.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-572) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020e3d1e6c4dd00c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19125)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19125):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  Source: [persp_lh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-252) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111) · [persp_lh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_806aeb9f9096b8e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19132)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19132):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  Source: [persp_lh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-252) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111) · [persp_lh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b94e4323bd0f69b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19139)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19139):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  Source: [persp_rh_no.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-252) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111) · [persp_rh_no.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6668845928c281b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19146)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19146):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  Source: [persp_rh_zo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-252) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111) · [persp_rh_zo.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-262) · [LMX adapter: math.lm2:19111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fdc9f968f4f83ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19347)

  decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19347):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  Source: [persp_rh_no.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-147) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296) · [persp_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e4793fb5c81a4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19360)

  decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19360):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  Source: [persp_rh_zo.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-147) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296) · [persp_rh_zo.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-162) · [LMX adapter: math.lm2:19296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b66635156a996f5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L19159)

  decomposes left and right values of perspective projection. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L19159):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x(input_proj input_left input_right)
  ```

  **Implementation in header:** [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-482) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  Source: [cam.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-472) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151) · [cam.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-482) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21b038fe0d96fc2a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19168)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19168):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  Source: [persp_lh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-184) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151) · [persp_lh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0363e52d2304e3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19177)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19177):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  Source: [persp_lh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-184) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151) · [persp_lh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac975e19d643be21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19186)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19186):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  Source: [persp_rh_no.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-184) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151) · [persp_rh_no.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e03e0470b719a41c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19195)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19195):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  Source: [persp_rh_zo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-184) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151) · [persp_rh_zo.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-196) · [LMX adapter: math.lm2:19151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cee3a675da2553a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L19255)

  decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L19255):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-506) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  Source: [cam.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-496) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [cam.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-506) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1ef96130d4e2fcc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19264)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19264):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  Source: [persp_lh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-202) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [persp_lh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60c5d5de8fc47027).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19273)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19273):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  Source: [persp_lh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-202) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [persp_lh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff90067dcf6651c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19282)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19282):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  Source: [persp_rh_no.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-202) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [persp_rh_no.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fe8a88010a51267).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19291)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19291):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  Source: [persp_rh_zo.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-202) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [persp_rh_zo.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-214) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93ac8ab3b3e9c4ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L19207)

  decomposes near and far values of perspective projection. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L19207):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-530) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  Source: [cam.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-520) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199) · [cam.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-530) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46883c1029828ded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19216)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19216):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  Source: [persp_lh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-220) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199) · [persp_lh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89f13c0724186a0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19225)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19225):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  Source: [persp_lh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-220) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199) · [persp_lh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c90d43c56f83ff1c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19234)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19234):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  Source: [persp_rh_no.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-220) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199) · [persp_rh_no.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d97762d74148a1d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19243)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19243):**

  ```lm2
  math.linear\cglm\glms_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  Source: [persp_rh_zo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-220) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199) · [persp_rh_zo.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-232) · [LMX adapter: math.lm2:19199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7940d15213e6b6e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L19035)

  decomposes frustum values of perspective projection. this makes easy to get all values at once

  **Call shape [`glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L19035):**

  ```lm2
  math.linear\cglm\glms_persp_decompv(input_proj input_dest)
  ```

  **Implementation in header:** [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-460) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  Source: [cam.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-451) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028) · [cam.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-460) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a127b992de40d24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19043)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19043):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  Source: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028) · [persp_lh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ea45725ff56c760).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19051)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19051):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  Source: [persp_lh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-169) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028) · [persp_lh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70be4f0804705ded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19059)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19059):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  Source: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028) · [persp_rh_no.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7a8bcec955d57ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19067)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19067):**

  ```lm2
  math.linear\cglm\glms_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  Source: [persp_rh_zo.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-169) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028) · [persp_rh_zo.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-180) · [LMX adapter: math.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19028)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cba24e0e5cac85e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13218)

  returns field of view angle along the Y-axis (in radians)

  **Call shape [`glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13218):**

  ```lm2
  math.linear\cglm\glms_persp_fovy(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-594) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [cam.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-584) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [cam.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-594) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce09f01c2a304b78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13225)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13225):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_lh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-266) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_lh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa13952043a1eba5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13232)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13232):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_lh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-266) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bff0d434e00648db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13239)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13239):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_rh_no.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-266) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_rh_no.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42a6c5d4145d4d93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13246)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13246):**

  ```lm2
  math.linear\cglm\glms_persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  Source: [persp_rh_zo.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-266) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:13182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df9cf8d37d0458dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18987)

  returns sizes of near and far planes of perspective projection

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18987):**

  ```lm2
  math.linear\cglm\glms_persp_sizes(input_proj input_fovy)
  ```

  <a id="worked-capi_dbf22ce736f6e7ae"></a>
  **LMX example · `glms_persp_sizes`**

  Collect the inputs of `glms_persp_sizes` in one method description.

  ```lm2
  ReadGlmsPerspSizes:
      math.linear\cglm\mat4s: proj
      float: fovy
      return: math.linear\cglm\vec4s
      run:
          return: math.linear\cglm\glms_persp_sizes(proj fovy)
  ```

  Calling `run` yields a `vec4s` value that another method of the same input type can receive.

  **Implementation in header:** [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-634) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  Source: [cam.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-625) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978) · [cam.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-634) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbf22ce736f6e7ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18996)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18996):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_no(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  Source: [persp_lh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-295) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978) · [persp_lh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2029ce7f70570a3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19005)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19005):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_lh_zo(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  Source: [persp_lh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-295) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978) · [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4b25ab316003ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19014)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19014):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_no(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  Source: [persp_rh_no.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-295) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978) · [persp_rh_no.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07465e0bbf770bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19023)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19023):**

  ```lm2
  math.linear\cglm\glms_persp_sizes_rh_zo(input_proj input_fovy)
  ```

  **Implementation in header:** [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  Source: [persp_rh_zo.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-295) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978) · [persp_rh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18978)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0822ada43e2b5efe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-perspective"></a>
### Perspective projection

| Arguments | Meaning and use |
| --- | --- |
| `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `fovy`, `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `proj`, `deltaFar` | Existing projection matrix and the change to the far-plane distance in `persp_move_far`. |

- [`math.linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18942)

  extend perspective projection matrix's far distance

  **Call shape [`glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L18942):**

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

  **Implementation in header:** [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-287) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  Source: [cam.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-273) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934) · [cam.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-287) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_203c07f250f26c48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18950)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18950):**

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

  **Implementation in header:** [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  Source: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934) · [persp_lh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db84cbdd5bed751d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18958)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18958):**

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

  **Implementation in header:** [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  Source: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934) · [persp_lh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02969ceea6818f43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18966)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18966):**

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

  **Implementation in header:** [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  Source: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934) · [persp_rh_no.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12273153bc636f10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18974)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18974):**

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

  **Implementation in header:** [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  Source: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934) · [persp_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18934)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48381b800c7fe813).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9282)

  set up perspective projection matrix

  **Result:** result matrix

  **Call shape [`glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L9282):**

  ```lm2
  math.linear\cglm\glms_perspective(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-261) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  Source: [cam.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-250) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272) · [cam.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-261) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acbd7a9725a03166).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9202)

  set up perspective projection matrix with default near/far and angle values

  **Result:** result matrix

  **Call shape [`glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9202):**

  ```lm2
  math.linear\cglm\glms_perspective_default(input_aspect)
  ```

  **Implementation in header:** [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-308) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [cam.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-299) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [cam.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-308) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05ee83529e94526).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9210)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9210):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_no(input_aspect)
  ```

  **Implementation in header:** [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [persp_lh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-109) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [persp_lh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f5852e54acf103e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9218)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9218):**

  ```lm2
  math.linear\cglm\glms_perspective_default_lh_zo(input_aspect)
  ```

  **Implementation in header:** [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [persp_lh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-109) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [persp_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5049cbfd010e577f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9226)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9226):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_no(input_aspect)
  ```

  **Implementation in header:** [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [persp_rh_no.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-109) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [persp_rh_no.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95a6a00950442119).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9234)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9234):**

  ```lm2
  math.linear\cglm\glms_perspective_default_rh_zo(input_aspect)
  ```

  **Implementation in header:** [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  Source: [persp_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-109) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160) · [persp_rh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:9160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bffdeff116f5122).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9292)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9292):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  Source: [persp_lh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-67) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272) · [persp_lh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78469157eda37f43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9302)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9302):**

  ```lm2
  math.linear\cglm\glms_perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  Source: [persp_lh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-67) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272) · [persp_lh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_086850efdf03ce64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18898)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L18898):**

  ```lm2
  math.linear\cglm\glms_perspective_resize(input_proj input_aspect)
  ```

  <a id="worked-capi_b527f48e4bbd3e13"></a>
  **LMX example · `glms_perspective_resize`**

  Collect the inputs of `glms_perspective_resize` in one method description.

  ```lm2
  ReadGlmsPerspectiveResize:
      math.linear\cglm\mat4s: proj
      float: aspect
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

  **Implementation in header:** [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-334) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  Source: [cam.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-320) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889) · [cam.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-334) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b527f48e4bbd3e13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18906)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18906):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_perspective_resize_lh_no(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  Source: [persp_lh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-125) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889) · [persp_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8e4d9f40346b44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18914)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18914):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_lh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glms_perspective_resize_lh_zo(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  Source: [persp_lh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-125) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889) · [persp_lh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cd63af4eec70912).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18922)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18922):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_no(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_perspective_resize_rh_no(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  Source: [persp_rh_no.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-125) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889) · [persp_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_624605cf1ca8ece3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18930)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18930):**

  ```lm2
  math.linear\cglm\glms_perspective_resize_rh_zo(input_proj input_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: if you dodn't want to create new matrix then use array api on struct.raw
  like glm_perspective_resize_rh_zo(proj.raw, aspect) to avoid create new mat4
  each time

  </details>

  **Implementation in header:** [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  Source: [persp_rh_zo.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-125) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889) · [persp_rh_zo.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-140) · [LMX adapter: math.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18889)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5feaf4d38b463d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9312)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9312):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  Source: [persp_rh_no.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-67) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272) · [persp_rh_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15864f3a137a5610).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9322)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9322):**

  ```lm2
  math.linear\cglm\glms_perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  Source: [persp_rh_zo.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-67) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272) · [persp_rh_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee93ccd9bba05e03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math.linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L22869)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project`](../../docs/core_catalog/bindings/math.lm2#L22869):**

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

  **Implementation in header:** [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-115) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  Source: [project.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-98) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858) · [project.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-115) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3dfb8257f9b47659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22878)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L22878):**

  ```lm2
  math.linear\cglm\glms_project_no(input_pos input_m input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-74) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  Source: [project_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-59) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858) · [project_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-74) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30eb40f2a4ebc6b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22804)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L22804):**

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

  **Implementation in header:** [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-138) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795)

  Source: [project.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-121) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795) · [project.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-138) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2626947d4b191f63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22812)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L22812):**

  ```lm2
  math.linear\cglm\glms_project_z_no(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-94) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795)

  Source: [project_no.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-80) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795) · [project_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-94) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_372879c1aeb074a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22820)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L22820):**

  ```lm2
  math.linear\cglm\glms_project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-94) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795)

  Source: [project_zo.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-80) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795) · [project_zo.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-94) · [LMX adapter: math.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84bb75307d63dd1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22887)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22887):**

  ```lm2
  math.linear\cglm\glms_project_zo(input_pos input_m input_vp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  Source: [project_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858) · [project_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf4d8199b0e1b06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22896)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L22896):**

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

  **Implementation in header:** [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-92) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  Source: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-63) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858) · [project.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-92) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75a3893a2a88cc34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22836)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L22836):**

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

  **Implementation in header:** [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-57) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825)

  Source: [project.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-29) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825) · [project.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-57) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7da7e6789f42802c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22845)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L22845):**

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

  **Implementation in header:** [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-53) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825)

  Source: [project_no.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-24) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825) · [project_no.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_no.h&lang=en#line-53) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5aeea4e50bfff6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22854)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L22854):**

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

  **Implementation in header:** [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825)

  Source: [project_zo.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-24) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825) · [project_zo.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fproject_zo.h&lang=en#line-53) · [LMX adapter: math.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22825)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddca34654c2e717c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
