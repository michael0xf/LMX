# Cameras and projections — 2

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L7752) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-projection"></a>
## Cameras and projections

View and projection matrices and conversion between screen and spatial coordinates.


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13850)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13850):**

  ```lm2
  math\linear\cglm\glms_look_anyup_lh_zo(input_eye input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_lh_zo.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L69) · [view_lh_zo.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09740d3b64c3e7a9).

- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13858)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13858):**

  ```lm2
  math\linear\cglm\glms_look_anyup_rh_no(input_eye input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_rh_no.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L69) · [view_rh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8d3e73eaa63d79).

- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13866)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13866):**

  ```lm2
  math\linear\cglm\glms_look_anyup_rh_zo(input_eye input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_rh_zo.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L69) · [view_rh_zo.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ffe9a17e279dc06).

- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13890)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13890):**

  ```lm2
  math\linear\cglm\glms_look_lh_no(input_eye input_dir input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_lh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L45) · [view_lh_no.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a8bc0b2cb215c6a).

- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13899)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13899):**

  ```lm2
  math\linear\cglm\glms_look_lh_zo(input_eye input_dir input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_lh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L45) · [view_lh_zo.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6af50cad745f7032).

- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13908)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13908):**

  ```lm2
  math\linear\cglm\glms_look_rh_no(input_eye input_dir input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_rh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L45) · [view_rh_no.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40a0b0707f7dac41).

- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13917)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13917):**

  ```lm2
  math\linear\cglm\glms_look_rh_zo(input_eye input_dir input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_rh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L45) · [view_rh_zo.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbf4a7a5724b4678).

- [`math\linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L13785)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L13785):**

  ```lm2
  math\linear\cglm\glms_lookat(input_eye input_center input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:346](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L346) · [cam.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43f0acc7e99bbd3a).

- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13794)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13794):**

  ```lm2
  math\linear\cglm\glms_lookat_lh_no(input_eye input_center input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_lh_no.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L24) · [view_lh_no.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0370c64d648e127b).

- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13803)

  set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13803):**

  ```lm2
  math\linear\cglm\glms_lookat_lh_zo(input_eye input_center input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_lh_zo.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L24) · [view_lh_zo.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_zo.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a217275c227707ac).

- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13812)

  set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13812):**

  ```lm2
  math\linear\cglm\glms_lookat_rh_no(input_eye input_center input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_rh_no.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L24) · [view_rh_no.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_no.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9412f11cb0b87e89).

- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13821)

  set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13821):**

  ```lm2
  math\linear\cglm\glms_lookat_rh_zo(input_eye input_center input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [view_rh_zo.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L24) · [view_rh_zo.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_rh_zo.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6f9461059b5c6ac).

<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |

- [`math\linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L16138)

  set up orthographic projection matrix

  **Result:** result matrix

  **Call shape [`glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L16138):**

  ```lm2
  math\linear\cglm\glms_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L114) · [cam.h:127](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1140c4b5192df8f).

- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L10081)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L10081):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:141](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L141) · [cam.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb08f8681bfadbe0).

- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10089)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10089):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_lh_no(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_no.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L53) · [ortho_lh_no.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09697bbe411254c5).

- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10097)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10097):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_lh_zo(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_zo.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L53) · [ortho_lh_zo.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10aa8b6f459b1a4e).

- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18854)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L18854):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L163) · [cam.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec946bf0b253f641).

- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18863)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18863):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_lh_no(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_no.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L75) · [ortho_lh_no.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd9958621b510a50).

- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18872)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18872):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_lh_zo(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_zo.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L75) · [ortho_lh_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cc4bbab08e89593).

- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18881)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18881):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_rh_no(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_no.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L75) · [ortho_rh_no.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8241b7afb8de84a).

- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18890)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18890):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_p_rh_zo(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_zo.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L75) · [ortho_rh_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_029490eed82abf94).

- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18898)

  set up orthographic projection matrix using bounding box

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L18898):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L186) · [cam.h:197](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf0825ce942ed326).

- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18907)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18907):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_lh_no(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_no.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L98) · [ortho_lh_no.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2d8ac2724d762ce).

- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18916)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18916):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_lh_zo(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_zo.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L98) · [ortho_lh_zo.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc4ede751d3b5e3d).

- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18925)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18925):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_rh_no(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_no.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L98) · [ortho_rh_no.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b0c9cab8557f9e3f).

- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18934)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18934):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_pz_rh_zo(input_box input_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_zo.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L98) · [ortho_rh_zo.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8d5eac1a464db33).

- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10105)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10105):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_rh_no(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_no.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L53) · [ortho_rh_no.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba57767fe61810ff).

- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10113)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10113):**

  ```lm2
  math\linear\cglm\glms_ortho_aabb_rh_zo(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_zo.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L53) · [ortho_rh_zo.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a08ed77a99e538eb).

- [`math\linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L15836)

  set up unit orthographic projection matrix

  **Result:** result matrix

  **Call shape [`glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L15836):**

  ```lm2
  math\linear\cglm\glms_ortho_default(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L209) · [cam.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26fb6b9d3dd4f2c6).

- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15843)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15843):**

  ```lm2
  math\linear\cglm\glms_ortho_default_lh_no(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_no.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L121) · [ortho_lh_no.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0081e6306049c67).

- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15850)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15850):**

  ```lm2
  math\linear\cglm\glms_ortho_default_lh_zo(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_zo.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L121) · [ortho_lh_zo.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a1681fcd0fae9fe).

- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15857)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15857):**

  ```lm2
  math\linear\cglm\glms_ortho_default_rh_no(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_no.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L121) · [ortho_rh_no.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_070dc813de3d8a90).

- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15864)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15864):**

  ```lm2
  math\linear\cglm\glms_ortho_default_rh_zo(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_zo.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L121) · [ortho_rh_zo.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73362d7bf4721d32).

- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L15789)

  set up orthographic projection matrix with given CUBE size

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L15789):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s(input_aspect input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L229) · [cam.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23cdee86e89495ed).

- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15798)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15798):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_lh_no(input_aspect input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_no.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L137) · [ortho_lh_no.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ab0639acd51f4b73).

- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15807)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15807):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_lh_zo(input_aspect input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_zo.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L137) · [ortho_lh_zo.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9233f7ad1040bbb2).

- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15816)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15816):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_rh_no(input_aspect input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_no.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L137) · [ortho_rh_no.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09061111d44b5cd7).

- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15825)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15825):**

  ```lm2
  math\linear\cglm\glms_ortho_default_s_rh_zo(input_aspect input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_zo.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L137) · [ortho_rh_zo.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a7a5a0f1deca5d8).

- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16150)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16150):**

  ```lm2
  math\linear\cglm\glms_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_no.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L30) · [ortho_lh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_no.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f1384d8f738880e).

- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16162)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16162):**

  ```lm2
  math\linear\cglm\glms_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_lh_zo.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L30) · [ortho_lh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_lh_zo.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bdc9037988ac585).

- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16174)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16174):**

  ```lm2
  math\linear\cglm\glms_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_no.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L30) · [ortho_rh_no.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_no.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6c2cc7df2681f75c).

- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16186)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16186):**

  ```lm2
  math\linear\cglm\glms_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ortho_rh_zo.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L30) · [ortho_rh_zo.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/ortho_rh_zo.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1401b99b2956009).

<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L11244)

  returns aspect ratio of perspective projection

  **Call shape [`glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L11244):**

  ```lm2
  math\linear\cglm\glms_persp_aspect(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:606](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L606) · [cam.h:613](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_727b8556ccba77e2).

- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11250)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11250):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_lh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L282) · [persp_lh_no.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6aed8cb3d6c8503).

- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11256)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11256):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_lh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L282) · [persp_lh_zo.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497775c12ef21b3b).

- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11262)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11262):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_rh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L282) · [persp_rh_no.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b3f3182cb6c3965).

- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11268)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11268):**

  ```lm2
  math\linear\cglm\glms_persp_aspect_rh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L282) · [persp_rh_zo.h:291](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_67f587c0f61bbb73).

- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L21999)

  decomposes frustum values of perspective projection.

  **Call shape [`glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L21999):**

  ```lm2
  math\linear\cglm\glms_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:423](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L423) · [cam.h:436](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_317f1913f812243e).

- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L21910)

  decomposes far value of perspective projection.

  **Call shape [`glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L21910):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:544](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L544) · [cam.h:552](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_146fe14a5465c91a).

- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21917)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21917):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L238) · [persp_lh_no.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da06b228a2e0d2d7).

- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21924)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21924):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L238) · [persp_lh_zo.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf070b929dc97aed).

- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21931)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21931):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L238) · [persp_rh_no.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0749a9d7d6e2349d).

- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21938)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21938):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L238) · [persp_rh_zo.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d9bc553dc310b7f8).

- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22012)

  decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22012):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L147) · [persp_lh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec3f4c2c19987a43).

- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22025)

  decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22025):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L147) · [persp_lh_zo.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64c4d849a4684601).

- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L21949)

  decomposes near value of perspective projection.

  **Call shape [`glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L21949):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:564](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L564) · [cam.h:572](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020e3d1e6c4dd00c).

- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21956)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21956):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L252) · [persp_lh_no.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_806aeb9f9096b8e5).

- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21963)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21963):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L252) · [persp_lh_zo.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b94e4323bd0f69b3).

- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21970)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21970):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L252) · [persp_rh_no.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6668845928c281b8).

- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21977)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21977):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L252) · [persp_rh_zo.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fdc9f968f4f83ab).

- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22038)

  decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22038):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L147) · [persp_rh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e4793fb5c81a4d).

- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22051)

  decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22051):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L147) · [persp_rh_zo.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b66635156a996f5c).

- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L22065)

  decomposes left and right values of perspective projection. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L22065):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:472](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L472) · [cam.h:482](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21b038fe0d96fc2a).

- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22074)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22074):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L184) · [persp_lh_no.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0363e52d2304e3b).

- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22083)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22083):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L184) · [persp_lh_zo.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac975e19d643be21).

- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22092)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22092):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L184) · [persp_rh_no.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e03e0470b719a41c).

- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22101)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)

  **Call shape [`glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22101):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L184) · [persp_rh_zo.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cee3a675da2553a).

- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L22163)

  decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L22163):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:496](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L496) · [cam.h:506](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1ef96130d4e2fcc).

- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22172)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22172):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L202) · [persp_lh_no.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60c5d5de8fc47027).

- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22181)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22181):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L202) · [persp_lh_zo.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff90067dcf6651c).

- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22190)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22190):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L202) · [persp_rh_no.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fe8a88010a51267).

- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22199)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22199):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L202) · [persp_rh_zo.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93ac8ab3b3e9c4ab).

- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L22114)

  decomposes near and far values of perspective projection. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L22114):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:520](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L520) · [cam.h:530](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46883c1029828ded).

- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22123)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22123):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L220) · [persp_lh_no.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89f13c0724186a0b).

- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22132)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22132):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L220) · [persp_lh_zo.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c90d43c56f83ff1c).

- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22141)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22141):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L220) · [persp_rh_no.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d97762d74148a1d0).

- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22150)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22150):**

  ```lm2
  math\linear\cglm\glms_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L220) · [persp_rh_zo.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7940d15213e6b6e9).

- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L21866)

  decomposes frustum values of perspective projection. this makes easy to get all values at once

  **Call shape [`glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L21866):**

  ```lm2
  math\linear\cglm\glms_persp_decompv(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:451](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L451) · [cam.h:460](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a127b992de40d24).

- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21874)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21874):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_lh_no(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L169) · [persp_lh_no.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ea45725ff56c760).

- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21882)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21882):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_lh_zo(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L169) · [persp_lh_zo.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70be4f0804705ded).

- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21890)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21890):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_rh_no(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L169) · [persp_rh_no.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7a8bcec955d57ef).

- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21898)

  decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21898):**

  ```lm2
  math\linear\cglm\glms_persp_decompv_rh_zo(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L169) · [persp_rh_zo.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cba24e0e5cac85e4).

- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11274)

  returns field of view angle along the Y-axis (in radians)

  **Call shape [`glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L11274):**

  ```lm2
  math\linear\cglm\glms_persp_fovy(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:584](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L584) · [cam.h:594](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce09f01c2a304b78).

- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11281)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11281):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_lh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L266) · [persp_lh_no.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa13952043a1eba5).

- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11288)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11288):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_lh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L266) · [persp_lh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bff0d434e00648db).

- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11295)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11295):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_rh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L266) · [persp_rh_no.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42a6c5d4145d4d93).

- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11302)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11302):**

  ```lm2
  math\linear\cglm\glms_persp_fovy_rh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L266) · [persp_rh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df9cf8d37d0458dd).

- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L22618)

  returns sizes of near and far planes of perspective projection

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L22618):**

  ```lm2
  math\linear\cglm\glms_persp_sizes(input_proj input_fovy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:625](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L625) · [cam.h:634](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbf22ce736f6e7ae).

- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22627)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22627):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_lh_no(input_proj input_fovy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L295) · [persp_lh_no.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2029ce7f70570a3f).

- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22636)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22636):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_lh_zo(input_proj input_fovy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L295) · [persp_lh_zo.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4b25ab316003ca6).

- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22645)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22645):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_rh_no(input_proj input_fovy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L295) · [persp_rh_no.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07465e0bbf770bf6).

- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22654)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** sizes as vector, sizes order: [Wnear, Hnear, Wfar, Hfar]

  **Call shape [`glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22654):**

  ```lm2
  math\linear\cglm\glms_persp_sizes_rh_zo(input_proj input_fovy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L295) · [persp_rh_zo.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0822ada43e2b5efe).

<a id="family-perspective"></a>
### Perspective projection

| Arguments | Meaning and use |
| --- | --- |
| `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `fovy`, `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `proj`, `deltaFar` | Existing projection matrix and the change to the far-plane distance in `persp_move_far`. |

- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L22573)

  extend perspective projection matrix's far distance

  **Call shape [`glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L22573):**

  ```lm2
  math\linear\cglm\glms_persp_move_far(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:273](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L273) · [cam.h:287](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_203c07f250f26c48).

- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22581)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22581):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L86) · [persp_lh_no.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db84cbdd5bed751d).

- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22589)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22589):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L86) · [persp_lh_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02969ceea6818f43).

- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22597)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22597):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L86) · [persp_rh_no.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12273153bc636f10).

- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22605)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22605):**

  ```lm2
  math\linear\cglm\glms_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L86) · [persp_rh_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48381b800c7fe813).

- [`math\linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L15957)

  set up perspective projection matrix

  **Result:** result matrix

  **Call shape [`glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L15957):**

  ```lm2
  math\linear\cglm\glms_perspective(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L250) · [cam.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acbd7a9725a03166).

- [`math\linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L15871)

  set up perspective projection matrix with default near/far and angle values

  **Result:** result matrix

  **Call shape [`glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L15871):**

  ```lm2
  math\linear\cglm\glms_perspective_default(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:299](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L299) · [cam.h:308](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05ee83529e94526).

- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15879)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15879):**

  ```lm2
  math\linear\cglm\glms_perspective_default_lh_no(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L109) · [persp_lh_no.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f5852e54acf103e).

- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15887)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15887):**

  ```lm2
  math\linear\cglm\glms_perspective_default_lh_zo(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L109) · [persp_lh_zo.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5049cbfd010e577f).

- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15895)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15895):**

  ```lm2
  math\linear\cglm\glms_perspective_default_rh_no(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L109) · [persp_rh_no.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95a6a00950442119).

- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15903)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15903):**

  ```lm2
  math\linear\cglm\glms_perspective_default_rh_zo(input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L109) · [persp_rh_zo.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bffdeff116f5122).

- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15967)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L15967):**

  ```lm2
  math\linear\cglm\glms_perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L67) · [persp_lh_no.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78469157eda37f43).

- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15977)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L15977):**

  ```lm2
  math\linear\cglm\glms_perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L67) · [persp_lh_zo.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_086850efdf03ce64).

- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L22529)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L22529):**

  ```lm2
  math\linear\cglm\glms_perspective_resize(input_proj input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cam.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L320) · [cam.h:334](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b527f48e4bbd3e13).

- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22537)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22537):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_lh_no(input_proj input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_no.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L125) · [persp_lh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8e4d9f40346b44).

- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22545)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22545):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_lh_zo(input_proj input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_lh_zo.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L125) · [persp_lh_zo.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cd63af4eec70912).

- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22553)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22553):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_rh_no(input_proj input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L125) · [persp_rh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_624605cf1ca8ece3).

- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22561)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22561):**

  ```lm2
  math\linear\cglm\glms_perspective_resize_rh_zo(input_proj input_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L125) · [persp_rh_zo.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5feaf4d38b463d7).

- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15987)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L15987):**

  ```lm2
  math\linear\cglm\glms_perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_no.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L67) · [persp_rh_no.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15864f3a137a5610).

- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15997)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L15997):**

  ```lm2
  math\linear\cglm\glms_perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [persp_rh_zo.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L67) · [persp_rh_zo.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee93ccd9bba05e03).

<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math\linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L25087)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project`](../../docs/core_catalog/bindings/math.lm2#L25087):**

  ```lm2
  math\linear\cglm\glms_project(input_pos input_m input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L98) · [project.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3dfb8257f9b47659).

- [`math\linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L25096)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L25096):**

  ```lm2
  math\linear\cglm\glms_project_no(input_pos input_m input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project_no.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L59) · [project_no.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30eb40f2a4ebc6b9).

- [`math\linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L25022)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L25022):**

  ```lm2
  math\linear\cglm\glms_project_z(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L121) · [project.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2626947d4b191f63).

- [`math\linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L25030)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L25030):**

  ```lm2
  math\linear\cglm\glms_project_z_no(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project_no.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L80) · [project_no.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_372879c1aeb074a4).

- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L25038)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L25038):**

  ```lm2
  math\linear\cglm\glms_project_z_zo(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project_zo.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L80) · [project_zo.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84bb75307d63dd1f).

- [`math\linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L25105)

  map object coordinates to window coordinates

  **Result:** projected coordinates

  **Call shape [`glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L25105):**

  ```lm2
  math\linear\cglm\glms_project_zo(input_pos input_m input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project_zo.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L59) · [project_zo.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf4d8199b0e1b06).

- [`math\linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L25114)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L25114):**

  ```lm2
  math\linear\cglm\glms_unproject(input_pos input_m input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L63) · [project.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75a3893a2a88cc34).

- [`math\linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L25054)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L25054):**

  ```lm2
  math\linear\cglm\glms_unprojecti(input_pos input_invMat input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L29) · [project.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7da7e6789f42802c).

- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L25063)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L25063):**

  ```lm2
  math\linear\cglm\glms_unprojecti_no(input_pos input_invMat input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project_no.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L24) · [project_no.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_no.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5aeea4e50bfff6f).

- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L25072)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Result:** unprojected coordinates

  **Call shape [`glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L25072):**

  ```lm2
  math\linear\cglm\glms_unprojecti_zo(input_pos input_invMat input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project_zo.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L24) · [project_zo.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/project_zo.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddca34654c2e717c).

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
