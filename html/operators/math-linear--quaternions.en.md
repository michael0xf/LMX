# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

A quaternion represents a rotation, and multiplication composes rotations. Factor order determines transformation order. cglm stores `versor` components as `(x, y, z, w)`; interpolation operations have their own normalization requirements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_linmath.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33082) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-quaternions"></a>
## Quaternions

Rotation representation, quaternion composition and interpolation.


<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `angles` | Three Euler angles in radians. The operation name specifies the axis order (`xyz`, `zyx`, etc.). |
| `q` | Quaternion `[x, y, z, w]`: input when constructing a matrix, output in `quat_from_mat4x4`. |
| `m`, `M` | Rotation matrix; `m` is input to the cglm conversion; in linmath, `M` is output for `mat4x4_from_quat` or input for `quat_from_mat4x4`. |
| `dest`, `R` | Destination; `glms_*` returns the corresponding structure by value. |

- [`math.linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21639)

  creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21639):**

  ```lm2
  math.linear\cglm\euler_xyz_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-488) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-479) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-488) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5cc68970f63f084b).

  <a id="reading-method-capi_5cc68970f63f084b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21646)

  creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21646):**

  ```lm2
  math.linear\cglm\euler_xyz_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-38) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_lh.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-29) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-38) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_520ad81c885f1789).

  <a id="reading-method-capi_520ad81c885f1789"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21653)

  creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21653):**

  ```lm2
  math.linear\cglm\euler_xyz_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-37) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_rh.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-28) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-37) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_adcca001cadef739).

  <a id="reading-method-capi_adcca001cadef739"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21660)

  creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21660):**

  ```lm2
  math.linear\cglm\euler_xzy_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-505) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-496) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-505) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f1ab7b668b0d176).

  <a id="reading-method-capi_9f1ab7b668b0d176"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21667)

  creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21667):**

  ```lm2
  math.linear\cglm\euler_xzy_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_lh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-52) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9b8668959b9b276).

  <a id="reading-method-capi_a9b8668959b9b276"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21674)

  creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21674):**

  ```lm2
  math.linear\cglm\euler_xzy_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_rh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-52) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-61) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d36b4965920d0bf7).

  <a id="reading-method-capi_d36b4965920d0bf7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21681)

  creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21681):**

  ```lm2
  math.linear\cglm\euler_yxz_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-522) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-513) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-522) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4672d5e95e34096a).

  <a id="reading-method-capi_4672d5e95e34096a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21688)

  creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21688):**

  ```lm2
  math.linear\cglm\euler_yxz_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-75) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06be3bccca7a5d6b).

  <a id="reading-method-capi_06be3bccca7a5d6b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21695)

  creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21695):**

  ```lm2
  math.linear\cglm\euler_yxz_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-85) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_rh.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-76) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-85) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af7b9c1e496d6036).

  <a id="reading-method-capi_af7b9c1e496d6036"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21702)

  creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21702):**

  ```lm2
  math.linear\cglm\euler_yzx_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-539) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-530) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-539) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e67f12b7ff3cfdd2).

  <a id="reading-method-capi_e67f12b7ff3cfdd2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21709)

  creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21709):**

  ```lm2
  math.linear\cglm\euler_yzx_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-107) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_lh.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-98) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-107) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38fefed19067fe81).

  <a id="reading-method-capi_38fefed19067fe81"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21716)

  creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21716):**

  ```lm2
  math.linear\cglm\euler_yzx_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-99) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_739f0fb394a05eeb).

  <a id="reading-method-capi_739f0fb394a05eeb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21723)

  creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21723):**

  ```lm2
  math.linear\cglm\euler_zxy_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-556) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-547) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-556) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18534006e19f34d4).

  <a id="reading-method-capi_18534006e19f34d4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21730)

  creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21730):**

  ```lm2
  math.linear\cglm\euler_zxy_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-130) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_lh.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-121) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-130) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b437f6a00f46ba9).

  <a id="reading-method-capi_1b437f6a00f46ba9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21737)

  creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21737):**

  ```lm2
  math.linear\cglm\euler_zxy_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-132) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_rh.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-123) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-132) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8047b544ff5cc286).

  <a id="reading-method-capi_8047b544ff5cc286"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21744)

  creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21744):**

  ```lm2
  math.linear\cglm\euler_zyx_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-573) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-564) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-573) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6787b8827efbbb79).

  <a id="reading-method-capi_6787b8827efbbb79"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21751)

  creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21751):**

  ```lm2
  math.linear\cglm\euler_zyx_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-153) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_lh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-144) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-153) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a1ee5aab9f8ca0b).

  <a id="reading-method-capi_9a1ee5aab9f8ca0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21758)

  creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21758):**

  ```lm2
  math.linear\cglm\euler_zyx_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-155) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  Source: [euler_to_quat_rh.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-146) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-155) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58cfa58aca0f2e71).

  <a id="reading-method-capi_58cfa58aca0f2e71"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16111)

  convert mat3 to quaternion

  **Call shape [`glm_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16111):**

  ```lm2
  math.linear\cglm\mat3_quat(input_m input_dest)
  ```

  **Implementation in header:** [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-267) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16098)

  Source: [mat3.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-259) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16098) · [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-267) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16098)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2891b2d1dcb18843).

  <a id="reading-method-capi_2891b2d1dcb18843"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18089)

  convert mat4's rotation part to quaternion

  **Call shape [`glm_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18089):**

  ```lm2
  math.linear\cglm\mat4_quat(input_m input_dest)
  ```

  **Implementation in header:** [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-450) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18076)

  Source: [mat4.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-442) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18076) · [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-450) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18076)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72d92d38732c369a).

  <a id="reading-method-capi_72d92d38732c369a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23465)

  convert quaternion to mat3

  **Call shape [`glm_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23465):**

  ```lm2
  math.linear\cglm\quat_mat3(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-578) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446)

  Source: [quat.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-570) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446) · [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-578) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_601240f3797aa9c5).

  <a id="reading-method-capi_601240f3797aa9c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23472)

  convert quaternion to mat3 (transposed)

  **Call shape [`glm_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23472):**

  ```lm2
  math.linear\cglm\quat_mat3t(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-617) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446)

  Source: [quat.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-609) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446) · [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-617) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccaa736cfbe1b031).

  <a id="reading-method-capi_ccaa736cfbe1b031"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23496)

  convert quaternion to mat4

  **Call shape [`glm_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23496):**

  ```lm2
  math.linear\cglm\quat_mat4(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-484) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477)

  Source: [quat.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-476) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477) · [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-484) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_436a9d086d2afb2f).

  <a id="reading-method-capi_436a9d086d2afb2f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23503)

  convert quaternion to mat4 (transposed)

  **Call shape [`glm_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23503):**

  ```lm2
  math.linear\cglm\quat_mat4t(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-531) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477)

  Source: [quat.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-523) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477) · [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-531) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c0c42f62f4ec091).

  <a id="reading-method-capi_3c0c42f62f4ec091"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21764)

  **Call shape [`glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21764):**

  ```lm2
  math.linear\cglm\glmc_euler_xyz_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-67)

  Source: [euler.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-54) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4b3c12c8c4aeb7).

  <a id="reading-method-capi_0a4b3c12c8c4aeb7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21770)

  **Call shape [`glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21770):**

  ```lm2
  math.linear\cglm\glmc_euler_xzy_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-73)

  Source: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-58) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77646948f55772d6).

  <a id="reading-method-capi_77646948f55772d6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21776)

  **Call shape [`glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21776):**

  ```lm2
  math.linear\cglm\glmc_euler_yxz_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-79)

  Source: [euler.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-62) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b84d30bb795f9207).

  <a id="reading-method-capi_b84d30bb795f9207"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21782)

  **Call shape [`glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21782):**

  ```lm2
  math.linear\cglm\glmc_euler_yzx_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-85)

  Source: [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-66) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c58e0b8b60414ba).

  <a id="reading-method-capi_0c58e0b8b60414ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21788)

  **Call shape [`glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21788):**

  ```lm2
  math.linear\cglm\glmc_euler_zxy_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-91)

  Source: [euler.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-70) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e623a712fe63a2f).

  <a id="reading-method-capi_6e623a712fe63a2f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21794)

  **Call shape [`glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21794):**

  ```lm2
  math.linear\cglm\glmc_euler_zyx_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-97)

  Source: [euler.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-74) · [LMX adapter: math.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21632) · [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f14decc153f00689).

  <a id="reading-method-capi_f14decc153f00689"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16104)

  **Call shape [`glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16104):**

  ```lm2
  math.linear\cglm\glmc_mat3_quat(input_m input_dest)
  ```

  **C implementation:** [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-67)

  Source: [mat3.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-57) · [LMX adapter: math.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16098) · [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f108a5817d1cad5).

  <a id="reading-method-capi_5f108a5817d1cad5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18082)

  **Call shape [`glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18082):**

  ```lm2
  math.linear\cglm\glmc_mat4_quat(input_m input_dest)
  ```

  **C implementation:** [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-97)

  Source: [mat4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-78) · [LMX adapter: math.lm2:18076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18076) · [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4039ebd3b06ff369).

  <a id="reading-method-capi_4039ebd3b06ff369"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23452)

  **Call shape [`glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23452):**

  ```lm2
  math.linear\cglm\glmc_quat_mat3(input_q input_dest)
  ```

  **C implementation:** [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-157)

  Source: [quat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-114) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446) · [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b6c164fef0dcd09).

  <a id="reading-method-capi_5b6c164fef0dcd09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23458)

  **Call shape [`glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23458):**

  ```lm2
  math.linear\cglm\glmc_quat_mat3t(input_q input_dest)
  ```

  **C implementation:** [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-163)

  Source: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23446) · [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b709f5e3f097bf6).

  <a id="reading-method-capi_3b709f5e3f097bf6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23483)

  **Call shape [`glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23483):**

  ```lm2
  math.linear\cglm\glmc_quat_mat4(input_q input_dest)
  ```

  **C implementation:** [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-145)

  Source: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-106) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477) · [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a49a4cee849aafd).

  <a id="reading-method-capi_1a49a4cee849aafd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23489)

  **Call shape [`glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23489):**

  ```lm2
  math.linear\cglm\glmc_quat_mat4t(input_q input_dest)
  ```

  **C implementation:** [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-151)

  Source: [quat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-110) · [LMX adapter: math.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23477) · [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa48fe179174b278).

  <a id="reading-method-capi_fa48fe179174b278"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L26567)

  creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)

  **Result:** quaternion

  **Call shape [`glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L26567):**

  ```lm2
  math.linear\cglm\glms_euler_xyz_quat(input_angles)
  ```

  <a id="worked-capi_ca6d7ea73e0264c2"></a>
  **LMX example · `glms_euler_xyz_quat`**

  Collect the inputs of `glms_euler_xyz_quat` in one method description.

  ```lm2
  ReadGlmsEulerXyzQuat:
      angles :math.linear\cglm\vec3s
      return: math.linear\cglm\versors
      run:
          return: math.linear\cglm\glms_euler_xyz_quat(angles)
  ```

  Calling `run` yields a `versors` value that another method of the same input type can receive.

  **Implementation in header:** [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-167) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-158) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-167) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca6d7ea73e0264c2).

  <a id="reading-method-capi_ca6d7ea73e0264c2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26573)

  creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)

  **Call shape [`glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26573):**

  ```lm2
  math.linear\cglm\glms_euler_xyz_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_lh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-24) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60883d9cc5479a0a).

  <a id="reading-method-capi_60883d9cc5479a0a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26579)

  creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)

  **Call shape [`glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26579):**

  ```lm2
  math.linear\cglm\glms_euler_xyz_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_rh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-24) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-33) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ecb44a618ae34dc1).

  <a id="reading-method-capi_ecb44a618ae34dc1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L26586)

  creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)

  **Result:** quaternion

  **Call shape [`glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L26586):**

  ```lm2
  math.linear\cglm\glms_euler_xzy_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-182) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-173) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-182) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8dc8dbc9f408a02).

  <a id="reading-method-capi_f8dc8dbc9f408a02"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26592)

  creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)

  **Call shape [`glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26592):**

  ```lm2
  math.linear\cglm\glms_euler_xzy_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_lh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-39) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c398a63d10d1cc8).

  <a id="reading-method-capi_7c398a63d10d1cc8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26598)

  creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)

  **Call shape [`glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26598):**

  ```lm2
  math.linear\cglm\glms_euler_xzy_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_rh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-39) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-48) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad7544c43f12e498).

  <a id="reading-method-capi_ad7544c43f12e498"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L26605)

  creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)

  **Result:** quaternion

  **Call shape [`glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L26605):**

  ```lm2
  math.linear\cglm\glms_euler_yxz_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-197) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-188) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-197) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e9b3b86c9700c0).

  <a id="reading-method-capi_40e9b3b86c9700c0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26611)

  creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)

  **Call shape [`glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26611):**

  ```lm2
  math.linear\cglm\glms_euler_yxz_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_lh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-54) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93b005c80bbb85ca).

  <a id="reading-method-capi_93b005c80bbb85ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26617)

  creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)

  **Call shape [`glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26617):**

  ```lm2
  math.linear\cglm\glms_euler_yxz_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_rh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-54) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-63) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3f7b5a3c6248f9a).

  <a id="reading-method-capi_b3f7b5a3c6248f9a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L26624)

  creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)

  **Result:** quaternion

  **Call shape [`glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L26624):**

  ```lm2
  math.linear\cglm\glms_euler_yzx_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-212) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-203) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-212) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_424bc2d493483310).

  <a id="reading-method-capi_424bc2d493483310"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26630)

  creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)

  **Call shape [`glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26630):**

  ```lm2
  math.linear\cglm\glms_euler_yzx_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_lh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-69) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afe7186f3bb8571c).

  <a id="reading-method-capi_afe7186f3bb8571c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26636)

  creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)

  **Call shape [`glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26636):**

  ```lm2
  math.linear\cglm\glms_euler_yzx_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_rh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-69) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-78) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36514bef5cd85b85).

  <a id="reading-method-capi_36514bef5cd85b85"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L26643)

  creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)

  **Result:** quaternion

  **Call shape [`glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L26643):**

  ```lm2
  math.linear\cglm\glms_euler_zxy_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-227) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-218) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-227) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7d1402db1cdf4cc).

  <a id="reading-method-capi_a7d1402db1cdf4cc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26649)

  creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)

  **Call shape [`glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26649):**

  ```lm2
  math.linear\cglm\glms_euler_zxy_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2dee99c035fbc914).

  <a id="reading-method-capi_2dee99c035fbc914"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26655)

  creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)

  **Call shape [`glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26655):**

  ```lm2
  math.linear\cglm\glms_euler_zxy_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_rh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-84) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1014db6f8e011952).

  <a id="reading-method-capi_1014db6f8e011952"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L26662)

  creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)

  **Result:** quaternion

  **Call shape [`glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L26662):**

  ```lm2
  math.linear\cglm\glms_euler_zyx_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-242) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-233) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-242) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e764c9a2d837840b).

  <a id="reading-method-capi_e764c9a2d837840b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26668)

  creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)

  **Call shape [`glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26668):**

  ```lm2
  math.linear\cglm\glms_euler_zyx_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_lh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-99) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78cc827869811a50).

  <a id="reading-method-capi_78cc827869811a50"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26674)

  creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)

  **Call shape [`glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26674):**

  ```lm2
  math.linear\cglm\glms_euler_zyx_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  Source: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-99) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:26560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b048dd313b436db9).

  <a id="reading-method-capi_b048dd313b436db9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12032)

  **Call shape [`glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12032):**

  ```lm2
  math.linear\cglm\glms_mat3_quat(input_m)
  ```

  **Implementation in header:** [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191) · [LMX adapter: math.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12027)

  Source: [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191) · [LMX adapter: math.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12027) · [mat3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-186) · [LMX adapter: math.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12027)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cec871dbe91a489).

  <a id="reading-method-capi_9cec871dbe91a489"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L12602)

  **Call shape [`glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L12602):**

  ```lm2
  math.linear\cglm\glms_mat4_quat(input_m)
  ```

  **Implementation in header:** [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300) · [LMX adapter: math.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12597)

  Source: [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300) · [LMX adapter: math.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12597) · [mat4.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-295) · [LMX adapter: math.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12597)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07246ab4ba66c73c).

  <a id="reading-method-capi_07246ab4ba66c73c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L28704)

  **Call shape [`glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L28704):**

  ```lm2
  math.linear\cglm\glms_quat_mat3(input_q)
  ```

  **Implementation in header:** [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28699)

  Source: [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28699) · [quat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-367) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63c2794ec8edc8cd).

  <a id="reading-method-capi_63c2794ec8edc8cd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L28710)

  **Call shape [`glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L28710):**

  ```lm2
  math.linear\cglm\glms_quat_mat3t(input_q)
  ```

  **Implementation in header:** [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28699)

  Source: [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28699) · [quat.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-381) · [LMX adapter: math.lm2:28699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_260c2f6f033f02c3).

  <a id="reading-method-capi_260c2f6f033f02c3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L28719)

  **Call shape [`glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L28719):**

  ```lm2
  math.linear\cglm\glms_quat_mat4(input_q)
  ```

  **Implementation in header:** [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28714)

  Source: [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28714) · [quat.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-339) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28714)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_967c49506bfe9f00).

  <a id="reading-method-capi_967c49506bfe9f00"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L28725)

  **Call shape [`glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L28725):**

  ```lm2
  math.linear\cglm\glms_quat_mat4t(input_q)
  ```

  **Implementation in header:** [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28714)

  Source: [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28714) · [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-353) · [LMX adapter: math.lm2:28714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28714)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f44acaa118584523).

  <a id="reading-method-capi_f44acaa118584523"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L33330)

  **Call shape [`mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L33330):**

  ```lm2
  math.linear\linmath\mat4x4_from_quat(input_M input_q)
  ```

  **Implementation in header:** [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:33324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33324)

  Source: [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:33324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7548bf46b7a529f0).

  <a id="reading-method-capi_7548bf46b7a529f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L33303)

  **Call shape [`mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L33303):**

  ```lm2
  math.linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
  ```

  **Implementation in header:** [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:33295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33295)

  Source: [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:33295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb29e7bbed411826).

  <a id="reading-method-capi_eb29e7bbed411826"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L32584)

  Unit quaternion to rotation matrix

  **Call shape [`qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L32584):**

  ```lm2
  math.linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
  ```

  **C implementation:** [fixquat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-124)

  Source: [fixquat.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-123) · [fixquat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-52) · [LMX adapter: math.lm2:32577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32577)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e895db2fac699dbc).

  <a id="reading-method-capi_e895db2fac699dbc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L33379)

  **Call shape [`quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L33379):**

  ```lm2
  math.linear\linmath\quat_from_mat4x4(input_q input_M)
  ```

  **Implementation in header:** [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:33373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33373)

  Source: [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:33373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33373)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3ac1e07691cec9fe).

  <a id="reading-method-capi_3ac1e07691cec9fe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-arithmetic"></a>
### Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `p`, `q`, `r` | cglm/linmath quaternions use `[x, y, z, w]`; `qf16` stores Q16.16 fields `a, b, c, d`, with real part `a`. In linmath `quat_conj`/`quat_mul`, `r` is the result; in `quat_mul_vec3`, it is an output vec3. |
| `dest` | Destination; `glms_*` returns it by value. Normalization without a separate destination modifies `q`. |
| `angle`, `axis`, `x`, `y`, `z` | The axis is a vector or three components; the rotation angle is in radians. |
| `s`, `power`, `weight` | Scale, exponent or averaging weight; in `qf16_*` these values are also Q16.16. |

- [`math.linear\quat`](../../docs/core_catalog/bindings/math.lm2#L23397)

  creates NEW quaternion with individual axis components

  **Call shape [`glm_quat`](../../docs/core_catalog/bindings/math.lm2#L23397):**

  ```lm2
  math.linear\cglm\quat(input_q input_angle input_x input_y input_z)
  ```

  **Implementation in header:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-179) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23378)

  Source: [quat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-168) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23378) · [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-179) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1c4aa760e8e4f41).

  <a id="reading-method-capi_e1c4aa760e8e4f41"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L28463)

  add (componentwise) two quaternions and store result in dest

  **Call shape [`glm_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28463):**

  ```lm2
  math.linear\cglm\quat_add(input_p input_q input_dest)
  ```

  **Implementation in header:** [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-349) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435)

  Source: [quat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-340) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435) · [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-349) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca160fc41977cfbe).

  <a id="reading-method-capi_ca160fc41977cfbe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28530)

  conjugate of quaternion

  **Call shape [`glm_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28530):**

  ```lm2
  math.linear\cglm\quat_conjugate(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-321) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  Source: [quat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-313) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-321) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a5014f58a3d44c6).

  <a id="reading-method-capi_9a5014f58a3d44c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28496)

  dot product of two quaternion

  **Call shape [`glm_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28496):**

  ```lm2
  math.linear\cglm\quat_dot(input_p input_q)
  ```

  **Implementation in header:** [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-309) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28483)

  Source: [quat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-301) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28483) · [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-309) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28483)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0fb1c52a043878ce).

  <a id="reading-method-capi_0fb1c52a043878ce"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23558)

  returns imaginary part of quaternion

  **Call shape [`glm_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23558):**

  ```lm2
  math.linear\cglm\quat_imag(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-385) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526)

  Source: [quat.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-377) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526) · [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-385) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85f0f0528cfc895).

  <a id="reading-method-capi_e85f0f0528cfc895"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28587)

  returns length of imaginary part of quaternion

  **Call shape [`glm_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28587):**

  ```lm2
  math.linear\cglm\quat_imaglen(input_q)
  ```

  <a id="worked-capi_d746cf5d218f0b88"></a>
  **LMX example · `glm_quat_imaglen`**

  Measure how far the result of `quat_imaglen` lies from `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\quat_imaglen(q), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-409) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  Source: [quat.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-402) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-409) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d746cf5d218f0b88).

  <a id="reading-method-capi_d746cf5d218f0b88"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23565)

  returns normalized imaginary part of quaternion

  **Call shape [`glm_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23565):**

  ```lm2
  math.linear\cglm\quat_imagn(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-398) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526)

  Source: [quat.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-391) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526) · [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-398) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d98c24d7919ef645).

  <a id="reading-method-capi_d98c24d7919ef645"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28544)

  inverse of non-zero quaternion

  **Call shape [`glm_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28544):**

  ```lm2
  math.linear\cglm\quat_inv(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-334) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  Source: [quat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-326) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-334) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36b1028e2bc2d4d3).

  <a id="reading-method-capi_36b1028e2bc2d4d3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28471)

  multiplies two quaternion and stores result in dest this is also called Hamilton Product

  **Call shape [`glm_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28471):**

  ```lm2
  math.linear\cglm\quat_mul(input_p input_q input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  According to WikiPedia:
  The product of two rotation quaternions [clarification needed] will be
  equivalent to the rotation q followed by the rotation p

  </details>

  **Implementation in header:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435)

  Source: [quat.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-441) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435) · [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32378c5153e06ba).

  <a id="reading-method-capi_f32378c5153e06ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28593)

  returns norm (magnitude) of quaternion

  **Call shape [`glm_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28593):**

  ```lm2
  math.linear\cglm\quat_norm(input_q)
  ```

  **Implementation in header:** [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-234) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  Source: [quat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-227) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-234) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f429ccdb72066dd).

  <a id="reading-method-capi_9f429ccdb72066dd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28624)

  Macros: GLM_QUAT_IDENTITY_INIT GLM_QUAT_IDENTITY

  **Call shape [`glm_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28624):**

  ```lm2
  math.linear\cglm\quat_normalize(input_q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions:
  CGLM_INLINE void glm_quat_identity(versor q);
  CGLM_INLINE void glm_quat_init(versor q, float x, float y, float z, float w);
  CGLM_INLINE void glm_quat(versor q, float angle, float x, float y, float z);
  CGLM_INLINE void glm_quatv(versor q, float angle, vec3 axis);
  CGLM_INLINE void glm_quat_copy(versor q, versor dest);
  CGLM_INLINE void glm_quat_from_vecs(vec3 a, vec3 b, versor dest);
  CGLM_INLINE float glm_quat_norm(versor q);
  CGLM_INLINE void glm_quat_normalize(versor q);
  CGLM_INLINE void glm_quat_normalize_to(versor q, versor dest);
  CGLM_INLINE float glm_quat_dot(versor p, versor q);
  CGLM_INLINE void glm_quat_conjugate(versor q, versor dest);
  CGLM_INLINE void glm_quat_inv(versor q, versor dest);
  CGLM_INLINE void glm_quat_add(versor p, versor q, versor dest);
  CGLM_INLINE void glm_quat_sub(versor p, versor q, versor dest);
  CGLM_INLINE float glm_quat_real(versor q);
  CGLM_INLINE void glm_quat_imag(versor q, vec3 dest);
  CGLM_INLINE void glm_quat_imagn(versor q, vec3 dest);
  CGLM_INLINE float glm_quat_imaglen(versor q);
  CGLM_INLINE float glm_quat_angle(versor q);
  CGLM_INLINE void glm_quat_axis(versor q, vec3 dest);
  CGLM_INLINE void glm_quat_mul(versor p, versor q, versor dest);
  CGLM_INLINE void glm_quat_mat4(versor q, mat4 dest);
  CGLM_INLINE void glm_quat_mat4t(versor q, mat4 dest);
  CGLM_INLINE void glm_quat_mat3(versor q, mat3 dest);
  CGLM_INLINE void glm_quat_mat3t(versor q, mat3 dest);
  CGLM_INLINE void glm_quat_lerp(versor from, versor to, float t, versor dest);
  CGLM_INLINE void glm_quat_lerpc(versor from, versor to, float t, versor dest);
  CGLM_INLINE void glm_quat_slerp(versor q, versor r, float t, versor dest);
  CGLM_INLINE void glm_quat_slerp_longest(versor q, versor r, float t, versor dest);
  CGLM_INLINE void glm_quat_nlerp(versor q, versor r, float t, versor dest);
  CGLM_INLINE void glm_quat_look(vec3 eye, versor ori, mat4 dest);
  CGLM_INLINE void glm_quat_for(vec3 dir, vec3 fwd, vec3 up, versor dest);
  CGLM_INLINE void glm_quat_forp(vec3 from,
  vec3 to,
  vec3 fwd,
  vec3 up,
  versor dest);
  CGLM_INLINE void glm_quat_rotatev(versor q, vec3 v, vec3 dest);
  CGLM_INLINE void glm_quat_rotate(mat4 m, versor q, mat4 dest);
  CGLM_INLINE void glm_quat_make(float * restrict src, versor dest);

  </details>

  **Implementation in header:** [quat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-297) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603)

  Source: [quat.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-8) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603) · [quat.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-79) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bcd857a0f165e19).

  <a id="reading-method-capi_2bcd857a0f165e19"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28551)

  normalize quaternion and store result in dest

  **Call shape [`glm_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28551):**

  ```lm2
  math.linear\cglm\quat_normalize_to(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  Source: [quat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-238) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e398760657ccb109).

  <a id="reading-method-capi_e398760657ccb109"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L28599)

  returns real part of quaternion

  **Call shape [`glm_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28599):**

  ```lm2
  math.linear\cglm\quat_real(input_q)
  ```

  **Implementation in header:** [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-373) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  Source: [quat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-366) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-373) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79dc5992ac0e3ac6).

  <a id="reading-method-capi_79dc5992ac0e3ac6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28479)

  subtract (componentwise) two quaternions and store result in dest

  **Call shape [`glm_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28479):**

  ```lm2
  math.linear\cglm\quat_sub(input_p input_q input_dest)
  ```

  **Implementation in header:** [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-362) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435)

  Source: [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-353) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435) · [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-362) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0ab32a4e8c54fe8).

  <a id="reading-method-capi_a0ab32a4e8c54fe8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L23441)

  creates NEW quaternion with axis vector

  **Call shape [`glm_quatv`](../../docs/core_catalog/bindings/math.lm2#L23441):**

  ```lm2
  math.linear\cglm\quatv(input_q input_angle input_axis)
  ```

  **Implementation in header:** [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-152) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23425)

  Source: [quat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-143) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23425) · [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-152) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23425)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ca60dc0dc2b0f5f).

  <a id="reading-method-capi_7ca60dc0dc2b0f5f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L23373)

  **Call shape [`glm_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23373):**

  ```lm2
  math.linear\cglm\versor_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23361)

  Source: [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23361) · [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23361)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ffdc56f44d3a94cf).

  <a id="reading-method-capi_ffdc56f44d3a94cf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L23387)

  **Call shape [`glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L23387):**

  ```lm2
  math.linear\cglm\glmc_quat(input_q input_angle input_x input_y input_z)
  ```

  **C implementation:** [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-31)

  Source: [quat.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-30) · [LMX adapter: math.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23378) · [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9e74b49789275f).

  <a id="reading-method-capi_dd9e74b49789275f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28441)

  **Call shape [`glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28441):**

  ```lm2
  math.linear\cglm\glmc_quat_add(input_p input_q input_dest)
  ```

  **C implementation:** [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-91)

  Source: [quat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-70) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435) · [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7eee6d3d1dda7bd).

  <a id="reading-method-capi_b7eee6d3d1dda7bd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28505)

  **Call shape [`glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28505):**

  ```lm2
  math.linear\cglm\glmc_quat_conjugate(input_q input_dest)
  ```

  **C implementation:** [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-79)

  Source: [quat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-62) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507ae540379321c8).

  <a id="reading-method-capi_507ae540379321c8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28489)

  **Call shape [`glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28489):**

  ```lm2
  math.linear\cglm\glmc_quat_dot(input_p input_q)
  ```

  **C implementation:** [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-73)

  Source: [quat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-58) · [LMX adapter: math.lm2:28483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28483) · [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fe5de6ea41a5b08).

  <a id="reading-method-capi_7fe5de6ea41a5b08"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23538)

  **Call shape [`glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23538):**

  ```lm2
  math.linear\cglm\glmc_quat_imag(input_q input_dest)
  ```

  **C implementation:** [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-109)

  Source: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526) · [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e94cb97383bed6ae).

  <a id="reading-method-capi_e94cb97383bed6ae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28565)

  **Call shape [`glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28565):**

  ```lm2
  math.linear\cglm\glmc_quat_imaglen(input_q)
  ```

  **C implementation:** [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-121)

  Source: [quat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-90) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a00d89b2b68648c).

  <a id="reading-method-capi_7a00d89b2b68648c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23544)

  **Call shape [`glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23544):**

  ```lm2
  math.linear\cglm\glmc_quat_imagn(input_q input_dest)
  ```

  **C implementation:** [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-115)

  Source: [quat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-86) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526) · [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_984bbebe6f0d0d58).

  <a id="reading-method-capi_984bbebe6f0d0d58"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28517)

  **Call shape [`glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28517):**

  ```lm2
  math.linear\cglm\glmc_quat_inv(input_q input_dest)
  ```

  **C implementation:** [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-85)

  Source: [quat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-66) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8035cb5e165a2256).

  <a id="reading-method-capi_8035cb5e165a2256"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28448)

  **Call shape [`glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28448):**

  ```lm2
  math.linear\cglm\glmc_quat_mul(input_p input_q input_dest)
  ```

  **C implementation:** [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-139)

  Source: [quat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-102) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435) · [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_664ade40271e54e0).

  <a id="reading-method-capi_664ade40271e54e0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28570)

  **Call shape [`glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28570):**

  ```lm2
  math.linear\cglm\glmc_quat_norm(input_q)
  ```

  **C implementation:** [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-55)

  Source: [quat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-46) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21000115198cfa6c).

  <a id="reading-method-capi_21000115198cfa6c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28612)

  **Call shape [`glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28612):**

  ```lm2
  math.linear\cglm\glmc_quat_normalize(input_q)
  ```

  **C implementation:** [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-67)

  Source: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-54) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603) · [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_883204ad1ece2bf2).

  <a id="reading-method-capi_883204ad1ece2bf2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28523)

  **Call shape [`glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28523):**

  ```lm2
  math.linear\cglm\glmc_quat_normalize_to(input_q input_dest)
  ```

  **C implementation:** [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-61)

  Source: [quat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-50) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52342a2088f32a64).

  <a id="reading-method-capi_52342a2088f32a64"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28575)

  **Call shape [`glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28575):**

  ```lm2
  math.linear\cglm\glmc_quat_real(input_q)
  ```

  **C implementation:** [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-103)

  Source: [quat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-78) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e14bd5a5df286067).

  <a id="reading-method-capi_e14bd5a5df286067"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28455)

  **Call shape [`glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28455):**

  ```lm2
  math.linear\cglm\glmc_quat_sub(input_p input_q input_dest)
  ```

  **C implementation:** [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-97)

  Source: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-74) · [LMX adapter: math.lm2:28435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28435) · [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ede08e9a1d08d797).

  <a id="reading-method-capi_ede08e9a1d08d797"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L23433)

  **Call shape [`glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L23433):**

  ```lm2
  math.linear\cglm\glmc_quatv(input_q input_angle input_axis)
  ```

  **C implementation:** [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-37)

  Source: [quat.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-34) · [LMX adapter: math.lm2:23425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23425) · [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2364eb0bea04e09d).

  <a id="reading-method-capi_2364eb0bea04e09d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23367)

  **Call shape [`glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23367):**

  ```lm2
  math.linear\cglm\glmc_versor_print(input_vec input_ostream)
  ```

  **C implementation:** [io.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-43)

  Source: [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-40) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23361) · [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-40) · [LMX adapter: math.lm2:23361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23361)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_edfc0418b0fe7670).

  <a id="reading-method-capi_edfc0418b0fe7670"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8855)

  creates NEW quaternion with individual axis components

  **Result:** quaternion

  **Call shape [`glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8855):**

  ```lm2
  math.linear\cglm\glms_quat(input_angle input_x input_y input_z)
  ```

  **Implementation in header:** [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-150) · [LMX adapter: math.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8845)

  Source: [quat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-139) · [LMX adapter: math.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8845) · [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-150) · [LMX adapter: math.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8845)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8bbde799de9ef3d).

  <a id="reading-method-capi_f8bbde799de9ef3d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L9812)

  makes given quat to identity

  **Result:** identity quaternion

  **Call shape [`glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L9812):**

  ```lm2
  math.linear\cglm\glms_quat_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (33)</summary>

  - [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)
  - [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)

  </details>

  Source: [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-75) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804) · [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:9804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9804)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1bb7fe7d6f690ad).

  <a id="reading-method-capi_c1bb7fe7d6f690ad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28635)

  **Call shape [`glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28635):**

  ```lm2
  math.linear\cglm\glms_quat_add(input_p input_q)
  ```

  **Implementation in header:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629)

  Source: [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629) · [quat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-240) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef6d5a191f0760d7).

  <a id="reading-method-capi_ef6d5a191f0760d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28666)

  **Call shape [`glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28666):**

  ```lm2
  math.linear\cglm\glms_quat_conjugate(input_q)
  ```

  **Implementation in header:** [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661)

  Source: [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661) · [quat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-212) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_886848ba0dcd36bc).

  <a id="reading-method-capi_886848ba0dcd36bc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28657)

  **Call shape [`glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28657):**

  ```lm2
  math.linear\cglm\glms_quat_dot(input_p input_q)
  ```

  **Implementation in header:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:28651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28651)

  Source: [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:28651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28651) · [quat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-199) · [LMX adapter: math.lm2:28651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28651)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2194da480cfece9).

  <a id="reading-method-capi_a2194da480cfece9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28690)

  **Call shape [`glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28690):**

  ```lm2
  math.linear\cglm\glms_quat_imaglen(input_q)
  ```

  **Implementation in header:** [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680)

  Source: [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680) · [quat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-283) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_321055e187cd32af).

  <a id="reading-method-capi_321055e187cd32af"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L28739)

  **Call shape [`glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L28739):**

  ```lm2
  math.linear\cglm\glms_quat_imagn(input_q)
  ```

  **Implementation in header:** [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28729)

  Source: [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28729) · [quat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-270) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28729)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8ed1c3180df3a7e).

  <a id="reading-method-capi_e8ed1c3180df3a7e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28671)

  **Call shape [`glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28671):**

  ```lm2
  math.linear\cglm\glms_quat_inv(input_q)
  ```

  **Implementation in header:** [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661)

  Source: [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661) · [quat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-226) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1da69383a1faec1b).

  <a id="reading-method-capi_1da69383a1faec1b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28641)

  **Call shape [`glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28641):**

  ```lm2
  math.linear\cglm\glms_quat_mul(input_p input_q)
  ```

  **Implementation in header:** [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629)

  Source: [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629) · [quat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-324) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1dfb4bea85271b7).

  <a id="reading-method-capi_f1dfb4bea85271b7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28695)

  **Call shape [`glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28695):**

  ```lm2
  math.linear\cglm\glms_quat_norm(input_q)
  ```

  **Implementation in header:** [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680)

  Source: [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680) · [quat.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-174) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a9d8bddc013282b).

  <a id="reading-method-capi_3a9d8bddc013282b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28676)

  **Call shape [`glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28676):**

  ```lm2
  math.linear\cglm\glms_quat_normalize(input_q)
  ```

  **Implementation in header:** [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661)

  Source: [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661) · [quat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-185) · [LMX adapter: math.lm2:28661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28661)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62d00984a0a2f64f).

  <a id="reading-method-capi_62d00984a0a2f64f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28647)

  **Call shape [`glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28647):**

  ```lm2
  math.linear\cglm\glms_quat_sub(input_p input_q)
  ```

  **Implementation in header:** [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629)

  Source: [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629) · [quat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-255) · [LMX adapter: math.lm2:28629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28629)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15cf092a9349e356).

  <a id="reading-method-capi_15cf092a9349e356"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14032)

  creates NEW quaternion with axis vector

  **Result:** quaternion

  **Call shape [`glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14032):**

  ```lm2
  math.linear\cglm\glms_quatv(input_angle input_axis)
  ```

  **Implementation in header:** [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-133) · [LMX adapter: math.lm2:14023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14023)

  Source: [quat.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-124) · [LMX adapter: math.lm2:14023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14023) · [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-133) · [LMX adapter: math.lm2:14023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14023)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b47cf99c93a03516).

  <a id="reading-method-capi_b47cf99c93a03516"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23697)

  **Call shape [`glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23697):**

  ```lm2
  math.linear\cglm\glms_versor_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91) · [LMX adapter: math.lm2:23691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23691)

  Source: [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91) · [LMX adapter: math.lm2:23691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23691) · [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91) · [LMX adapter: math.lm2:23691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23691)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c8091135693e8b4).

  <a id="reading-method-capi_9c8091135693e8b4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L32668)

  Add two quaternions, dest = q + r

  **Call shape [`qf16_add`](../../docs/core_catalog/bindings/math.lm2#L32668):**

  ```lm2
  math.linear\libfixmatrix\qf16_add(input_dest input_q input_r)
  ```

  **C implementation:** [fixquat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-25)

  Source: [fixquat.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-23) · [LMX adapter: math.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32658) · [fixquat.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-24) · [LMX adapter: math.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32658)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_7e5420bcffd72436).

  <a id="reading-method-capi_7e5420bcffd72436"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L32694)

  Weighted average of two quaternions Think of it as q = w * q1 + (1 - w) * q2, but the internal algorithm considers attitudes.

  **Call shape [`qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L32694):**

  ```lm2
  math.linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Weighted average
  See http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf

  </details>

  **C implementation:** [fixquat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-89)

  Source: [fixquat.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-87) · [fixquat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-44) · [LMX adapter: math.lm2:32683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32683)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2449dd299436a853).

  <a id="reading-method-capi_2449dd299436a853"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L32611)

  Conjugate of quaternion

  **Call shape [`qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L32611):**

  ```lm2
  math.linear\libfixmatrix\qf16_conj(input_dest input_q)
  ```

  **C implementation:** [fixquat.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-5)

  Source: [fixquat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-4) · [fixquat.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-17) · [LMX adapter: math.lm2:32604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32604)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_424ff4a7a943b459).

  <a id="reading-method-capi_424ff4a7a943b459"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32645)

  Divide quaternion by scalar

  **Call shape [`qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32645):**

  ```lm2
  math.linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
  ```

  **C implementation:** [fixquat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-43)

  Source: [fixquat.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-42) · [fixquat.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-29) · [LMX adapter: math.lm2:32636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32636)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0d7ed99fafeb573e).

  <a id="reading-method-capi_0d7ed99fafeb573e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L32893)

  Dot product of two quaternions

  **Call shape [`qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L32893):**

  ```lm2
  math.linear\libfixmatrix\qf16_dot(input_q input_r)
  ```

  **C implementation:** [fixquat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-51)

  Source: [fixquat.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-32) · [LMX adapter: math.lm2:32884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32884) · [fixquat.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-33) · [LMX adapter: math.lm2:32884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32884)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b8b10c164bbc214e).

  <a id="reading-method-capi_b8b10c164bbc214e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L32721)

  **Call shape [`qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L32721):**

  ```lm2
  math.linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
  ```

  **Implementation in header:** [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:32713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32713)

  Source: [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:32713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32713)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_caf67d397fb6d1ba).

  <a id="reading-method-capi_caf67d397fb6d1ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32678)

  Multiply two quaternions, dest = q * r.

  **Call shape [`qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32678):**

  ```lm2
  math.linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Multiply two quaternions, dest = a * b.

  </details>

  **C implementation:** [fixquat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-14)

  Source: [fixquat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-13) · [fixquat.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-20) · [LMX adapter: math.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32658)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8ec9bb6f01782916).

  <a id="reading-method-capi_8ec9bb6f01782916"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32653)

  Multiply quaternion by scalar

  **Call shape [`qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32653):**

  ```lm2
  math.linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
  ```

  **C implementation:** [fixquat.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-34)

  Source: [fixquat.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-33) · [fixquat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-26) · [LMX adapter: math.lm2:32636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32636)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_7c4add17fbb1e0a8).

  <a id="reading-method-capi_7c4add17fbb1e0a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L32880)

  Quaternion norm

  **Call shape [`qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L32880):**

  ```lm2
  math.linear\libfixmatrix\qf16_norm(input_q)
  ```

  **C implementation:** [fixquat.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-57)

  Source: [fixquat.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-56) · [fixquat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-35) · [LMX adapter: math.lm2:32874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32874)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_5ca2106055515a97).

  <a id="reading-method-capi_5ca2106055515a97"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L32618)

  Normalize quaternion

  **Call shape [`qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L32618):**

  ```lm2
  math.linear\libfixmatrix\qf16_normalize(input_dest input_q)
  ```

  **C implementation:** [fixquat.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-63)

  Source: [fixquat.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-62) · [fixquat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-38) · [LMX adapter: math.lm2:32604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32604)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_ab3d6b934ae953d0).

  <a id="reading-method-capi_ab3d6b934ae953d0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L32632)

  Quaternion power (exponentation)

  **Call shape [`qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L32632):**

  ```lm2
  math.linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Quaternion power

  </details>

  **C implementation:** [fixquat.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-69)

  Source: [fixquat.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-68) · [fixquat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-41) · [LMX adapter: math.lm2:32623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32623)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_f7e0c40787bdfe37).

  <a id="reading-method-capi_f7e0c40787bdfe37"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L32796)

  **Call shape [`qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L32796):**

  ```lm2
  math.linear\libfixmatrix\qf16_to_v3d(input_v input_q)
  ```

  **Implementation in header:** [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:32790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32790)

  Source: [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:32790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32790)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0080df7c5e529414).

  <a id="reading-method-capi_0080df7c5e529414"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L33390)

  **Call shape [`quat_conj`](../../docs/core_catalog/bindings/math.lm2#L33390):**

  ```lm2
  math.linear\linmath\quat_conj(input_r input_q)
  ```

  **Implementation in header:** [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:33384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33384)

  Source: [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:33384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_0c6ed2899402f2dd).

  <a id="reading-method-capi_0c6ed2899402f2dd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L33402)

  **Call shape [`quat_mul`](../../docs/core_catalog/bindings/math.lm2#L33402):**

  ```lm2
  math.linear\linmath\quat_mul(input_r input_p input_q)
  ```

  **Implementation in header:** [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)

  Source: [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_820f9701500fc647).

  <a id="reading-method-capi_820f9701500fc647"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L33482)

  **Call shape [`quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L33482):**

  ```lm2
  math.linear\linmath\quat_mul_vec3(input_r input_q input_v)
  ```

  **Implementation in header:** [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:33474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33474)

  Source: [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:33474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2dbf83450b655fa5).

  <a id="reading-method-capi_2dbf83450b655fa5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `q`, `ori` | Rotation quaternion `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Three-component vectors: the vector being rotated, source/target directions, up direction, camera position, pivot or rotation axis. |
| `m`, `model` | A 4 × 4 transform. Rotation forms without a separate destination modify the supplied matrix. |
| `angle` | Rotation angle in radians. |
| `dest`, `r` | Resulting vector, quaternion or matrix of the appropriate type. |

- [`math.linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28581)

  returns angle of quaternion

  **Call shape [`glm_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28581):**

  ```lm2
  math.linear\cglm\quat_angle(input_q)
  ```

  <a id="worked-capi_10e69ae1930261cc"></a>
  **LMX example · `glm_quat_angle`**

  The quaternion q turns a camera by a quarter turn. Express the angle in degrees.

  ```lm2
  float:
      radians := math.linear\cglm\quat_angle(q), degrees := radians * 57.29578
  ```

  About 1.57 radians converts to 90°.

  **Implementation in header:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  Source: [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-413) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10e69ae1930261cc).

  <a id="reading-method-capi_10e69ae1930261cc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23551)

  axis of quaternion

  **Call shape [`glm_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23551):**

  ```lm2
  math.linear\cglm\quat_axis(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-437) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526)

  Source: [quat.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-429) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526) · [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-437) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b1101405642b4ec).

  <a id="reading-method-capi_5b1101405642b4ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L21627)

  creates look rotation quaternion

  **Call shape [`glm_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21627):**

  ```lm2
  math.linear\cglm\quat_for(input_dir input_up input_dest)
  ```

  **Implementation in header:** [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-819) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21612)

  Source: [quat.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-810) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21612) · [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-819) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21612)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_585c336c1b7c3470).

  <a id="reading-method-capi_585c336c1b7c3470"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21555)

  creates look rotation quaternion using source and destination positions p suffix stands for position

  **Call shape [`glm_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21555):**

  ```lm2
  math.linear\cglm\quat_forp(input_from input_to input_up input_dest)
  ```

  **Implementation in header:** [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-844) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21538)

  Source: [quat.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-833) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21538) · [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-844) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21538)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_657527918721db07).

  <a id="reading-method-capi_657527918721db07"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21608)

  compute quaternion rotating vector A to vector B

  **Call shape [`glm_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21608):**

  ```lm2
  math.linear\cglm\quat_from_vecs(input_a input_b input_dest)
  ```

  **Implementation in header:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21593)

  Source: [quat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-196) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21593) · [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21593)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ec9f48341c9cbba).

  <a id="reading-method-capi_4ec9f48341c9cbba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L21815)

  creates view matrix using quaternion as camera orientation

  **Call shape [`glm_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21815):**

  ```lm2
  math.linear\cglm\quat_look(input_eye input_ori input_dest)
  ```

  **Implementation in header:** [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-801) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21799)

  Source: [quat.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-792) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21799) · [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-801) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21799)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c53974077fff667).

  <a id="reading-method-capi_3c53974077fff667"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18110)

  rotate existing transform matrix using quaternion

  **Call shape [`glm_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18110):**

  ```lm2
  math.linear\cglm\quat_rotate(input_m input_q input_dest)
  ```

  **Implementation in header:** [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-887) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18094)

  Source: [quat.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-878) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18094) · [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-887) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18094)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd7705aee67b41d4).

  <a id="reading-method-capi_cd7705aee67b41d4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18131)

  rotate existing transform matrix using quaternion at pivot point

  **Call shape [`glm_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18131):**

  ```lm2
  math.linear\cglm\quat_rotate_at(input_m input_q input_pivot)
  ```

  **Implementation in header:** [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-902) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115)

  Source: [quat.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-893) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115) · [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-902) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_466734ad535f41f4).

  <a id="reading-method-capi_466734ad535f41f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18139)

  rotate NEW transform matrix using quaternion at pivot point

  **Call shape [`glm_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18139):**

  ```lm2
  math.linear\cglm\quat_rotate_atm(input_m input_q input_pivot)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this creates rotation matrix, it assumes you don't have a matrix

  this should work faster than glm_quat_rotate_at because it reduces
  one glm_translate.

  </details>

  **Implementation in header:** [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-926) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115)

  Source: [quat.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-912) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115) · [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-926) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9662f95e768749).

  <a id="reading-method-capi_dd9662f95e768749"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23589)

  rotate vector using using quaternion

  **Call shape [`glm_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23589):**

  ```lm2
  math.linear\cglm\quat_rotatev(input_q input_v input_dest)
  ```

  **Implementation in header:** [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-859) · [LMX adapter: math.lm2:23581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23581)

  Source: [quat.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-850) · [LMX adapter: math.lm2:23581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23581) · [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-859) · [LMX adapter: math.lm2:23581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23581)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31cdce01698188c0).

  <a id="reading-method-capi_31cdce01698188c0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28560)

  **Call shape [`glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28560):**

  ```lm2
  math.linear\cglm\glmc_quat_angle(input_q)
  ```

  **C implementation:** [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-127)

  Source: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-94) · [LMX adapter: math.lm2:28555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28555) · [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c23ae2ce134b9cf0).

  <a id="reading-method-capi_c23ae2ce134b9cf0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23532)

  **Call shape [`glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23532):**

  ```lm2
  math.linear\cglm\glmc_quat_axis(input_q input_dest)
  ```

  **C implementation:** [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-133)

  Source: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23526) · [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_578cb843d346c7e1).

  <a id="reading-method-capi_578cb843d346c7e1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21619)

  **Call shape [`glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21619):**

  ```lm2
  math.linear\cglm\glmc_quat_for(input_dir input_up input_dest)
  ```

  **C implementation:** [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-205)

  Source: [quat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-146) · [LMX adapter: math.lm2:21612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21612) · [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_94f9f399fa7c423a).

  <a id="reading-method-capi_94f9f399fa7c423a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21546)

  **Call shape [`glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21546):**

  ```lm2
  math.linear\cglm\glmc_quat_forp(input_from input_to input_up input_dest)
  ```

  **C implementation:** [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-211)

  Source: [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-150) · [LMX adapter: math.lm2:21538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21538) · [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1559d8899d2cbcc7).

  <a id="reading-method-capi_1559d8899d2cbcc7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21600)

  **Call shape [`glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21600):**

  ```lm2
  math.linear\cglm\glmc_quat_from_vecs(input_a input_b input_dest)
  ```

  **C implementation:** [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-49)

  Source: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-42) · [LMX adapter: math.lm2:21593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21593) · [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_780828be1cb63c52).

  <a id="reading-method-capi_780828be1cb63c52"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21807)

  **Call shape [`glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21807):**

  ```lm2
  math.linear\cglm\glmc_quat_look(input_eye input_ori input_dest)
  ```

  **C implementation:** [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-199)

  Source: [quat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-142) · [LMX adapter: math.lm2:21799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21799) · [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aa65687e03d5422).

  <a id="reading-method-capi_8aa65687e03d5422"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18102)

  **Call shape [`glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18102):**

  ```lm2
  math.linear\cglm\glmc_quat_rotate(input_m input_q input_dest)
  ```

  **C implementation:** [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-223)

  Source: [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-158) · [LMX adapter: math.lm2:18094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18094) · [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8baba662a421076b).

  <a id="reading-method-capi_8baba662a421076b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18151)

  **Call shape [`glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18151):**

  ```lm2
  math.linear\cglm\glmc_quat_rotate_at(input_model input_q input_pivot)
  ```

  **C implementation:** [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-229)

  Source: [quat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-162) · [LMX adapter: math.lm2:18143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18143) · [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0907491eb2746e92).

  <a id="reading-method-capi_0907491eb2746e92"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18123)

  **Call shape [`glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18123):**

  ```lm2
  math.linear\cglm\glmc_quat_rotate_atm(input_m input_q input_pivot)
  ```

  **C implementation:** [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-235)

  Source: [quat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-166) · [LMX adapter: math.lm2:18115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18115) · [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10d7f82c6a8b353a).

  <a id="reading-method-capi_10d7f82c6a8b353a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23577)

  **Call shape [`glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23577):**

  ```lm2
  math.linear\cglm\glmc_quat_rotatev(input_from input_to input_dest)
  ```

  **C implementation:** [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-217)

  Source: [quat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-154) · [LMX adapter: math.lm2:23570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23570) · [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dc8211c35554a622).

  <a id="reading-method-capi_dc8211c35554a622"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28685)

  **Call shape [`glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28685):**

  ```lm2
  math.linear\cglm\glms_quat_angle(input_q)
  ```

  **Implementation in header:** [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680)

  Source: [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680) · [quat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-294) · [LMX adapter: math.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45f563228e041e6d).

  <a id="reading-method-capi_45f563228e041e6d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L28734)

  **Call shape [`glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L28734):**

  ```lm2
  math.linear\cglm\glms_quat_axis(input_q)
  ```

  **Implementation in header:** [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28729)

  Source: [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28729) · [quat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-305) · [LMX adapter: math.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28729)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a3c25b1519c09f9).

  <a id="reading-method-capi_2a3c25b1519c09f9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L26686)

  **Call shape [`glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L26686):**

  ```lm2
  math.linear\cglm\glms_quat_for(input_dir input_up)
  ```

  **Implementation in header:** [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [LMX adapter: math.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26678)

  Source: [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [LMX adapter: math.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26678) · [quat.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-496) · [LMX adapter: math.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26678)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e368fc9a602f940).

  <a id="reading-method-capi_5e368fc9a602f940"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L26867)

  **Call shape [`glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L26867):**

  ```lm2
  math.linear\cglm\glms_quat_forp(input_from input_to input_up)
  ```

  **Implementation in header:** [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [LMX adapter: math.lm2:26857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26857)

  Source: [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [LMX adapter: math.lm2:26857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26857) · [quat.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-512) · [LMX adapter: math.lm2:26857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26857)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_024d500f3fdf7e04).

  <a id="reading-method-capi_024d500f3fdf7e04"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L26510)

  **Call shape [`glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L26510):**

  ```lm2
  math.linear\cglm\glms_quat_from_vecs(input_a input_b)
  ```

  **Implementation in header:** [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [LMX adapter: math.lm2:26502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26502)

  Source: [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [LMX adapter: math.lm2:26502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26502) · [quat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-159) · [LMX adapter: math.lm2:26502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26502)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_256cb9dc76601d00).

  <a id="reading-method-capi_256cb9dc76601d00"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22463)

  **Call shape [`glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22463):**

  ```lm2
  math.linear\cglm\glms_quat_look(input_eye input_ori)
  ```

  **Implementation in header:** [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [LMX adapter: math.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22455)

  Source: [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [LMX adapter: math.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22455) · [quat.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-481) · [LMX adapter: math.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22455)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fded54886c77ad0d).

  <a id="reading-method-capi_fded54886c77ad0d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19047)

  **Call shape [`glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19047):**

  ```lm2
  math.linear\cglm\glms_quat_rotate(input_m input_q)
  ```

  **Implementation in header:** [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [LMX adapter: math.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19038)

  Source: [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [LMX adapter: math.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19038) · [quat.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-543) · [LMX adapter: math.lm2:19038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f5b9d876a89cf2d).

  <a id="reading-method-capi_8f5b9d876a89cf2d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19063)

  **Call shape [`glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19063):**

  ```lm2
  math.linear\cglm\glms_quat_rotate_at(input_m input_q input_pivot)
  ```

  **Implementation in header:** [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [LMX adapter: math.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19052)

  Source: [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [LMX adapter: math.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19052) · [quat.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-557) · [LMX adapter: math.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c769f98810201a91).

  <a id="reading-method-capi_c769f98810201a91"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23722)

  **Call shape [`glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23722):**

  ```lm2
  math.linear\cglm\glms_quat_rotate_atm(input_q input_pivot)
  ```

  **Implementation in header:** [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23715)

  Source: [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23715) · [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d42269d3fd81992).

  <a id="reading-method-capi_2d42269d3fd81992"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23733)

  **Call shape [`glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23733):**

  ```lm2
  math.linear\cglm\glms_quat_rotatev(input_q input_v)
  ```

  **Implementation in header:** [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [LMX adapter: math.lm2:23726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23726)

  Source: [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [LMX adapter: math.lm2:23726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23726) · [quat.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-528) · [LMX adapter: math.lm2:23726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23726)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_908c6d132529def6).

  <a id="reading-method-capi_908c6d132529def6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L32709)

  Unit quaternion from axis and angle. Axis should have unit length and angle in radians.

  **Call shape [`qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L32709):**

  ```lm2
  math.linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
  ```

  **C implementation:** [fixquat.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-112)

  Source: [fixquat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-48) · [LMX adapter: math.lm2:32699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32699) · [fixquat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-50) · [LMX adapter: math.lm2:32699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32699)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_46412928403c9f3d).

  <a id="reading-method-capi_46412928403c9f3d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L32810)

  Rotate vector using quaternion

  **Call shape [`qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L32810):**

  ```lm2
  math.linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
  ```

  **C implementation:** [fixquat.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-142)

  Source: [fixquat.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-55) · [LMX adapter: math.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32801) · [fixquat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-56) · [LMX adapter: math.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32801)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_adf80ad7aeb7cb19).

  <a id="reading-method-capi_adf80ad7aeb7cb19"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L33368)

  **Call shape [`quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L33368):**

  ```lm2
  math.linear\linmath\quat_rotate(input_r input_angle input_axis)
  ```

  **Implementation in header:** [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:33360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33360)

  Source: [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:33360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33360)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ddda6f6d81b91bc).

  <a id="reading-method-capi_6ddda6f6d81b91bc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

  <a id="scenario-linmath-quaternion-turn"></a>
  **Turning a direction by a quarter rotation**

  Rotate direction (1,0,0) by 90° around the Z axis. A quaternion is four numbers that together represent a spatial rotation. Build it from a unit axis and an angle of π/2 radians, then apply it to the direction.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathQuaternionTurn:
      return: int
      run:
          math.linear\linmath\vec3:
              axis := [0.0, 0.0, 1.0]
              direction := [1.0, 0.0, 0.0]
              turned := [0.0, 0.0, 0.0]
          rotation :math.linear\linmath\quat [0.0, 0.0, 0.0, 1.0]
          math.linear\linmath\quat_rotate(rotation 1.5707963267948966 axis)
          math.linear\quat_mul_vec3(turned rotation direction)
          standard.assert(math.fabs(turned[0]) < 1e-6)
          standard.assert(math.fabs(turned[1] - 1.0) < 1e-6)
          standard.assert(math.fabs(turned[2]) < 1e-6)
          standard.puts("turned direction = (0, 1, 0)")
          return: 0
  ```

  The direction becomes (0,1,0), within float rounding error. The input vector remains separate from the result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.lm3&lang=en&ref=main#line-1)

<a id="family-construction"></a>
### Construction and representation

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w` | Quaternion components: vector part `x, y, z`, real part `w`. |
| `q`, `src`, `dest` | Source quaternion and copy destination; `identity` writes the identity quaternion. |
| `count` | Number of quaternions in the array for `identity_array`. |

- [`math.linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28537)

  copy quaternion to another one

  **Call shape [`glm_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28537):**

  ```lm2
  math.linear\cglm\quat_copy(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-192) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  Source: [quat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-184) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-192) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5871231e110cde7a).

  <a id="reading-method-capi_5871231e110cde7a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28618)

  makes given quat to identity

  **Call shape [`glm_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28618):**

  ```lm2
  math.linear\cglm\quat_identity(input_q)
  ```

  <a id="worked-capi_17358ef8cfa21d14"></a>
  **LMX example · `glm_quat_identity`**

  Count calls to `quat_identity` while processing the next item.

  ```lm2
  if: hasItem
      math.linear\cglm\quat_identity(q)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-101) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603)

  Source: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-94) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603) · [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-101) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17358ef8cfa21d14).

  <a id="reading-method-capi_17358ef8cfa21d14"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23521)

  make given quaternion array's each element identity quaternion

  **Call shape [`glm_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23521):**

  ```lm2
  math.linear\cglm\quat_identity_array(input_q input_count)
  ```

  **Implementation in header:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-116) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23508)

  Source: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-106) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23508) · [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-116) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23508)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7fab8163e303aa5).

  <a id="reading-method-capi_c7fab8163e303aa5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L23420)

  inits quaternion with raw values

  **Call shape [`glm_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23420):**

  ```lm2
  math.linear\cglm\quat_init(input_q input_x input_y input_z input_w)
  ```

  **Implementation in header:** [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-136) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23401)

  Source: [quat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-125) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23401) · [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-136) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c30aded8ecd0e27a).

  <a id="reading-method-capi_c30aded8ecd0e27a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13033)

  Create quaternion from pointer

  **Call shape [`glm_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13033):**

  ```lm2
  math.linear\cglm\quat_make(input_src input_dest)
  ```

  **Implementation in header:** [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-944) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13020)

  Source: [quat.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-936) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13020) · [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-944) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13020)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55a1cd74b3cf1c10).

  <a id="reading-method-capi_55a1cd74b3cf1c10"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28511)

  **Call shape [`glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28511):**

  ```lm2
  math.linear\cglm\glmc_quat_copy(input_q input_dest)
  ```

  **C implementation:** [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-43)

  Source: [quat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-38) · [LMX adapter: math.lm2:28500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28500) · [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6f07ab51703caed).

  <a id="reading-method-capi_e6f07ab51703caed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28607)

  **Call shape [`glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28607):**

  ```lm2
  math.linear\cglm\glmc_quat_identity(input_q)
  ```

  **C implementation:** [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-13)

  Source: [quat.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-18) · [LMX adapter: math.lm2:28603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28603) · [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40dfe408a41be291).

  <a id="reading-method-capi_40dfe408a41be291"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23514)

  **Call shape [`glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23514):**

  ```lm2
  math.linear\cglm\glmc_quat_identity_array(input_q input_count)
  ```

  **C implementation:** [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-19)

  Source: [quat.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-22) · [LMX adapter: math.lm2:23508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23508) · [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4719f70e81633690).

  <a id="reading-method-capi_4719f70e81633690"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23410)

  **Call shape [`glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23410):**

  ```lm2
  math.linear\cglm\glmc_quat_init(input_q input_x input_y input_z input_w)
  ```

  **C implementation:** [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-25)

  Source: [quat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-26) · [LMX adapter: math.lm2:23401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23401) · [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2dc97e5497c0afca).

  <a id="reading-method-capi_2dc97e5497c0afca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13026)

  **Call shape [`glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13026):**

  ```lm2
  math.linear\cglm\glmc_quat_make(input_src input_dest)
  ```

  **C implementation:** [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-241)

  Source: [quat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-170) · [LMX adapter: math.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13020) · [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dc85711a5405cb1).

  <a id="reading-method-capi_6dc85711a5405cb1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L23954)

  **Call shape [`glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L23954):**

  ```lm2
  math.linear\cglm\glms_quat_identity()
  ```

  **Implementation in header:** [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:23949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23949)

  Source: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:23949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23949)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_197ffcbf357d855a).

  <a id="reading-method-capi_197ffcbf357d855a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23710)

  **Call shape [`glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23710):**

  ```lm2
  math.linear\cglm\glms_quat_identity_array(input_q input_count)
  ```

  **Implementation in header:** [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23702)

  Source: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23702) · [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-94) · [LMX adapter: math.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23702)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_401b4032e2dfb0ed).

  <a id="reading-method-capi_401b4032e2dfb0ed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L9788)

  **Call shape [`glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L9788):**

  ```lm2
  math.linear\cglm\glms_quat_init(input_x input_y input_z input_w)
  ```

  **Implementation in header:** [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9776)

  Source: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9776) · [quat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-113) · [LMX adapter: math.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9776)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccee383e4a9bed80).

  <a id="reading-method-capi_ccee383e4a9bed80"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L8787)

  **Call shape [`glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L8787):**

  ```lm2
  math.linear\cglm\glms_quat_make(input_src)
  ```

  **Implementation in header:** [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595) · [LMX adapter: math.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8781)

  Source: [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595) · [LMX adapter: math.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8781) · [quat.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-590) · [LMX adapter: math.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4e118fccd6a7ca6).

  <a id="reading-method-capi_b4e118fccd6a7ca6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L33694)

  **Call shape [`quat_identity`](../../docs/core_catalog/bindings/math.lm2#L33694):**

  ```lm2
  math.linear\linmath\quat_identity(input_q)
  ```

  **Implementation in header:** [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33690)

  Source: [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33690)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8bcc1fee37f014fc).

  <a id="reading-method-capi_8bcc1fee37f014fc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `q`, `r` | The two quaternions being interpolated. |
| `t` | Interpolation parameter: 0 selects the first quaternion, 1 the second. |
| `dest` | Interpolation destination; `glms_*` returns it by value. |

- [`math.linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23620)

  interpolates between two quaternions using linear interpolation (LERP)

  **Call shape [`glm_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23620):**

  ```lm2
  math.linear\cglm\quat_lerp(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-659) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  Source: [quat.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-648) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-659) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fde879c02479b968).

  <a id="reading-method-capi_fde879c02479b968"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23629)

  interpolates between two quaternions using linear interpolation (LERP)

  **Call shape [`glm_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23629):**

  ```lm2
  math.linear\cglm\quat_lerpc(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-674) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  Source: [quat.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-663) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-674) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4a32d13c23b79a8).

  <a id="reading-method-capi_e4a32d13c23b79a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23639)

  interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)

  **Call shape [`glm_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23639):**

  ```lm2
  math.linear\cglm\quat_nlerp(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-690) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  Source: [quat.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-678) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-690) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc1041796f792580).

  <a id="reading-method-capi_fc1041796f792580"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23648)

  interpolates between two quaternions using spherical linear interpolation (SLERP)

  **Call shape [`glm_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23648):**

  ```lm2
  math.linear\cglm\quat_slerp(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-712) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  Source: [quat.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-701) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-712) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c311331999ed46f4).

  <a id="reading-method-capi_c311331999ed46f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23657)

  interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path

  **Call shape [`glm_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23657):**

  ```lm2
  math.linear\cglm\quat_slerp_longest(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-757) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  Source: [quat.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-746) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-757) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cd2cdfb547532ca).

  <a id="reading-method-capi_1cd2cdfb547532ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23603)

  **Call shape [`glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23603):**

  ```lm2
  math.linear\cglm\glmc_quat_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-169)

  Source: [quat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-122) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa0ec3ebea31c458).

  <a id="reading-method-capi_fa0ec3ebea31c458"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23611)

  **Call shape [`glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23611):**

  ```lm2
  math.linear\cglm\glmc_quat_lerpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-175)

  Source: [quat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-126) · [LMX adapter: math.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23594) · [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d350a94e75f00742).

  <a id="reading-method-capi_d350a94e75f00742"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23670)

  **Call shape [`glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23670):**

  ```lm2
  math.linear\cglm\glmc_quat_nlerp(input_q input_r input_t input_dest)
  ```

  **C implementation:** [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-181)

  Source: [quat.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-130) · [LMX adapter: math.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23661) · [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9463e80fb690d993).

  <a id="reading-method-capi_9463e80fb690d993"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23678)

  **Call shape [`glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23678):**

  ```lm2
  math.linear\cglm\glmc_quat_slerp(input_q input_r input_t input_dest)
  ```

  **C implementation:** [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-187)

  Source: [quat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-134) · [LMX adapter: math.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23661) · [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2e414bb6d13c8ca).

  <a id="reading-method-capi_f2e414bb6d13c8ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23686)

  **Call shape [`glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23686):**

  ```lm2
  math.linear\cglm\glmc_quat_slerp_longest(input_q input_r input_t input_dest)
  ```

  **C implementation:** [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-193)

  Source: [quat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-138) · [LMX adapter: math.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23661) · [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4be63a38e6e90f44).

  <a id="reading-method-capi_4be63a38e6e90f44"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23746)

  **Call shape [`glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23746):**

  ```lm2
  math.linear\cglm\glms_quat_lerp(input_from input_to input_t)
  ```

  <a id="worked-capi_71b3229d8e8a0452"></a>
  **LMX example · `glms_quat_lerp`**

  Collect the inputs of `glms_quat_lerp` in one method description.

  ```lm2
  ReadGlmsQuatLerp:
      from :math.linear\cglm\versors
      to :math.linear\cglm\versors
      t :float
      return: math.linear\cglm\versors
      run:
          return: math.linear\cglm\glms_quat_lerp(from to t)
  ```

  Calling `run` yields a `versors` value that another method of the same input type can receive.

  **Implementation in header:** [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  Source: [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738) · [quat.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-396) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71b3229d8e8a0452).

  <a id="reading-method-capi_71b3229d8e8a0452"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23754)

  **Call shape [`glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23754):**

  ```lm2
  math.linear\cglm\glms_quat_lerpc(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  Source: [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738) · [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-413) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2261fd39ba081ea4).

  <a id="reading-method-capi_2261fd39ba081ea4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23764)

  **Call shape [`glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23764):**

  ```lm2
  math.linear\cglm\glms_quat_nlerp(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  Source: [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738) · [quat.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-431) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8d76681b9dcc9ec).

  <a id="reading-method-capi_e8d76681b9dcc9ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23772)

  **Call shape [`glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23772):**

  ```lm2
  math.linear\cglm\glms_quat_slerp(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  Source: [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738) · [quat.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-448) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc561607a833b8f6).

  <a id="reading-method-capi_bc561607a833b8f6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23780)

  **Call shape [`glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23780):**

  ```lm2
  math.linear\cglm\glms_quat_slerp_longest(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  Source: [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738) · [quat.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-465) · [LMX adapter: math.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23738)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7732a902f407a53b).

  <a id="reading-method-capi_7732a902f407a53b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
