# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A quaternion represents a rotation, and multiplication composes rotations. Factor order determines transformation order. cglm stores `versor` components as `(x, y, z, w)`; interpolation operations have their own normalization requirements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_linmath.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33876) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8999) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33097) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22543)

  creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22543):**

  ```lm2
  math\linear\cglm\euler_xyz_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-488) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-479) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-488) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5cc68970f63f084b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22550)

  creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22550):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-38) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_lh.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-29) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-38) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_520ad81c885f1789).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22557)

  creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22557):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-37) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_rh.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-28) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-37) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_adcca001cadef739).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22564)

  creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22564):**

  ```lm2
  math\linear\cglm\euler_xzy_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-505) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-496) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-505) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f1ab7b668b0d176).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22571)

  creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22571):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-61) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_lh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-52) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-61) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9b8668959b9b276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22578)

  creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22578):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-61) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_rh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-52) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-61) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d36b4965920d0bf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22585)

  creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22585):**

  ```lm2
  math\linear\cglm\euler_yxz_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-522) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-513) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-522) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4672d5e95e34096a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22592)

  creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22592):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-75) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06be3bccca7a5d6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22599)

  creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22599):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-85) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_rh.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-76) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-85) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af7b9c1e496d6036).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22606)

  creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22606):**

  ```lm2
  math\linear\cglm\euler_yzx_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-539) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-530) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-539) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e67f12b7ff3cfdd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22613)

  creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22613):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-107) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_lh.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-98) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-107) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38fefed19067fe81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22620)

  creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22620):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-99) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_739f0fb394a05eeb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22627)

  creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22627):**

  ```lm2
  math\linear\cglm\euler_zxy_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-556) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-547) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-556) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18534006e19f34d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22634)

  creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22634):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-130) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_lh.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-121) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-130) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b437f6a00f46ba9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22641)

  creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22641):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-132) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_rh.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-123) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-132) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8047b544ff5cc286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22648)

  creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22648):**

  ```lm2
  math\linear\cglm\euler_zyx_quat(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-573) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-564) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-573) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6787b8827efbbb79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22655)

  creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22655):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_lh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-153) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_lh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-144) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-153) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a1ee5aab9f8ca0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22662)

  creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22662):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_rh(input_angles input_dest)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-155) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  Source: [euler_to_quat_rh.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-146) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-155) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58cfa58aca0f2e71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16955)

  convert mat3 to quaternion

  **Call shape [`glm_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16955):**

  ```lm2
  math\linear\cglm\mat3_quat(input_m input_dest)
  ```

  **Implementation in header:** [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-267) · [LMX adapter: math.lm2:16942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16942)

  Source: [mat3.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-259) · [LMX adapter: math.lm2:16942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16942) · [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-267) · [LMX adapter: math.lm2:16942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16942)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2891b2d1dcb18843).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18948)

  convert mat4's rotation part to quaternion

  **Call shape [`glm_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18948):**

  ```lm2
  math\linear\cglm\mat4_quat(input_m input_dest)
  ```

  **Implementation in header:** [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-450) · [LMX adapter: math.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18935)

  Source: [mat4.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-442) · [LMX adapter: math.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18935) · [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-450) · [LMX adapter: math.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18935)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72d92d38732c369a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24394)

  convert quaternion to mat3

  **Call shape [`glm_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24394):**

  ```lm2
  math\linear\cglm\quat_mat3(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-578) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375)

  Source: [quat.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-570) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375) · [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-578) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_601240f3797aa9c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24401)

  convert quaternion to mat3 (transposed)

  **Call shape [`glm_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24401):**

  ```lm2
  math\linear\cglm\quat_mat3t(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-617) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375)

  Source: [quat.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-609) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375) · [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-617) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccaa736cfbe1b031).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24425)

  convert quaternion to mat4

  **Call shape [`glm_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24425):**

  ```lm2
  math\linear\cglm\quat_mat4(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-484) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406)

  Source: [quat.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-476) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406) · [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-484) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_436a9d086d2afb2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24432)

  convert quaternion to mat4 (transposed)

  **Call shape [`glm_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24432):**

  ```lm2
  math\linear\cglm\quat_mat4t(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-531) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406)

  Source: [quat.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-523) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406) · [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-531) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c0c42f62f4ec091).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22668)

  **Call shape [`glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22668):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-67)

  Source: [euler.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-54) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4b3c12c8c4aeb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22674)

  **Call shape [`glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22674):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-73)

  Source: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-58) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77646948f55772d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22680)

  **Call shape [`glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22680):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-79)

  Source: [euler.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-62) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b84d30bb795f9207).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22686)

  **Call shape [`glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22686):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-85)

  Source: [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-66) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c58e0b8b60414ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22692)

  **Call shape [`glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22692):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-91)

  Source: [euler.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-70) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e623a712fe63a2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22698)

  **Call shape [`glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22698):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx_quat(input_angles input_dest)
  ```

  **C implementation:** [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-97)

  Source: [euler.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-74) · [LMX adapter: math.lm2:22536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22536) · [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f14decc153f00689).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16948)

  **Call shape [`glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16948):**

  ```lm2
  math\linear\cglm\glmc_mat3_quat(input_m input_dest)
  ```

  **C implementation:** [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-67)

  Source: [mat3.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-57) · [LMX adapter: math.lm2:16942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16942) · [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f108a5817d1cad5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18941)

  **Call shape [`glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18941):**

  ```lm2
  math\linear\cglm\glmc_mat4_quat(input_m input_dest)
  ```

  **C implementation:** [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-97)

  Source: [mat4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-78) · [LMX adapter: math.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18935) · [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4039ebd3b06ff369).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24381)

  **Call shape [`glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24381):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3(input_q input_dest)
  ```

  **C implementation:** [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-157)

  Source: [quat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-114) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375) · [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b6c164fef0dcd09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24387)

  **Call shape [`glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24387):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3t(input_q input_dest)
  ```

  **C implementation:** [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-163)

  Source: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24375) · [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b709f5e3f097bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24412)

  **Call shape [`glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24412):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4(input_q input_dest)
  ```

  **C implementation:** [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-145)

  Source: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-106) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406) · [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a49a4cee849aafd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24418)

  **Call shape [`glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24418):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4t(input_q input_dest)
  ```

  **C implementation:** [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-151)

  Source: [quat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-110) · [LMX adapter: math.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24406) · [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa48fe179174b278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L27676)

  creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)

  **Result:** quaternion

  **Call shape [`glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L27676):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat(input_angles)
  ```

  <a id="worked-capi_ca6d7ea73e0264c2"></a>
  **LMX example · `glms_euler_xyz_quat`**

  Collect the inputs of `glms_euler_xyz_quat` in one method description.

  ```lm2
  ReadGlmsEulerXyzQuat:
      math\linear\cglm\vec3s: angles
      return: math\linear\cglm\versors
      run:
          return: math\linear\cglm\glms_euler_xyz_quat(angles)
  ```

  Calling `run` yields a `versors` value that another method of the same input type can receive.

  **Implementation in header:** [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-167) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-158) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-167) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca6d7ea73e0264c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27682)

  creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)

  **Call shape [`glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27682):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-33) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_lh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-24) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-33) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60883d9cc5479a0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27688)

  creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)

  **Call shape [`glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27688):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-33) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_rh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-24) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-33) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ecb44a618ae34dc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L27695)

  creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)

  **Result:** quaternion

  **Call shape [`glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L27695):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-182) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-173) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-182) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8dc8dbc9f408a02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27701)

  creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)

  **Call shape [`glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27701):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-48) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_lh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-39) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-48) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c398a63d10d1cc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27707)

  creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)

  **Call shape [`glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27707):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-48) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_rh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-39) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-48) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad7544c43f12e498).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L27714)

  creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)

  **Result:** quaternion

  **Call shape [`glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L27714):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-197) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-188) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-197) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e9b3b86c9700c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27720)

  creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)

  **Call shape [`glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27720):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-63) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_lh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-54) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-63) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93b005c80bbb85ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27726)

  creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)

  **Call shape [`glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27726):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-63) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_rh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-54) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-63) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3f7b5a3c6248f9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L27733)

  creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)

  **Result:** quaternion

  **Call shape [`glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L27733):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-212) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-203) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-212) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_424bc2d493483310).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27739)

  creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)

  **Call shape [`glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27739):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-78) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_lh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-69) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-78) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afe7186f3bb8571c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27745)

  creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)

  **Call shape [`glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27745):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-78) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_rh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-69) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-78) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36514bef5cd85b85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L27752)

  creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)

  **Result:** quaternion

  **Call shape [`glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L27752):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-227) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-218) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-227) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7d1402db1cdf4cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27758)

  creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)

  **Call shape [`glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27758):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2dee99c035fbc914).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27764)

  creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)

  **Call shape [`glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27764):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_rh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-84) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1014db6f8e011952).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L27771)

  creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)

  **Result:** quaternion

  **Call shape [`glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L27771):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat(input_angles)
  ```

  **Implementation in header:** [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-242) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-233) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-242) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e764c9a2d837840b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27777)

  creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)

  **Call shape [`glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27777):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_lh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-108) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_lh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-99) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-108) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78cc827869811a50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27783)

  creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)

  **Call shape [`glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27783):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_rh(input_angles)
  ```

  **Implementation in header:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  Source: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-99) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108) · [LMX adapter: math.lm2:27669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b048dd313b436db9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12722)

  **Call shape [`glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12722):**

  ```lm2
  math\linear\cglm\glms_mat3_quat(input_m)
  ```

  **Implementation in header:** [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191) · [LMX adapter: math.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12717)

  Source: [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191) · [LMX adapter: math.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12717) · [mat3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-186) · [LMX adapter: math.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12717)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cec871dbe91a489).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L13359)

  **Call shape [`glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L13359):**

  ```lm2
  math\linear\cglm\glms_mat4_quat(input_m)
  ```

  **Implementation in header:** [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300) · [LMX adapter: math.lm2:13354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13354)

  Source: [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300) · [LMX adapter: math.lm2:13354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13354) · [mat4.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-295) · [LMX adapter: math.lm2:13354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13354)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07246ab4ba66c73c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L29912)

  **Call shape [`glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L29912):**

  ```lm2
  math\linear\cglm\glms_quat_mat3(input_q)
  ```

  **Implementation in header:** [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [LMX adapter: math.lm2:29907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29907)

  Source: [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [LMX adapter: math.lm2:29907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29907) · [quat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-367) · [LMX adapter: math.lm2:29907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63c2794ec8edc8cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L29918)

  **Call shape [`glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L29918):**

  ```lm2
  math\linear\cglm\glms_quat_mat3t(input_q)
  ```

  **Implementation in header:** [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [LMX adapter: math.lm2:29907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29907)

  Source: [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [LMX adapter: math.lm2:29907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29907) · [quat.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-381) · [LMX adapter: math.lm2:29907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_260c2f6f033f02c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L29927)

  **Call shape [`glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L29927):**

  ```lm2
  math\linear\cglm\glms_quat_mat4(input_q)
  ```

  **Implementation in header:** [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [LMX adapter: math.lm2:29922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29922)

  Source: [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [LMX adapter: math.lm2:29922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29922) · [quat.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-339) · [LMX adapter: math.lm2:29922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29922)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_967c49506bfe9f00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L29933)

  **Call shape [`glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L29933):**

  ```lm2
  math\linear\cglm\glms_quat_mat4t(input_q)
  ```

  **Implementation in header:** [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [LMX adapter: math.lm2:29922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29922)

  Source: [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [LMX adapter: math.lm2:29922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29922) · [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-353) · [LMX adapter: math.lm2:29922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29922)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f44acaa118584523).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L34152)

  **Call shape [`mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L34152):**

  ```lm2
  math\linear\linmath\mat4x4_from_quat(input_M input_q)
  ```

  **Implementation in header:** [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:34146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34146)

  Source: [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:34146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7548bf46b7a529f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:502 (linmath: mat4x4_from_quat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:34146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34146)

- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L34124)

  **Call shape [`mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L34124):**

  ```lm2
  math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
  ```

  **Implementation in header:** [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:34116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34116)

  Source: [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:34116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb29e7bbed411826).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:532 (linmath: mat4x4o_mul_quat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:34116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34116)

- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L33390)

  Unit quaternion to rotation matrix

  **Call shape [`qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L33390):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
  ```

  **C implementation:** [fixquat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-124)

  Source: [fixquat.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-123) · [fixquat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-52) · [LMX adapter: math.lm2:33383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33383)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e895db2fac699dbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:53 (libfixmatrix: qf16_to_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-53) · [LMX adapter: math.lm2:33383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33383)

- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L34204)

  **Call shape [`quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L34204):**

  ```lm2
  math\linear\linmath\quat_from_mat4x4(input_q input_M)
  ```

  **Implementation in header:** [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34198)

  Source: [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3ac1e07691cec9fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:546 (linmath: quat_from_mat4x4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34198)

<a id="family-arithmetic"></a>
### Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `p`, `q`, `r` | cglm/linmath quaternions use `[x, y, z, w]`; `qf16` stores Q16.16 fields `a, b, c, d`, with real part `a`. In linmath `quat_conj`/`quat_mul`, `r` is the result; in `quat_mul_vec3`, it is an output vec3. |
| `dest` | Destination; `glms_*` returns it by value. Normalization without a separate destination modifies `q`. |
| `angle`, `axis`, `x`, `y`, `z` | The axis is a vector or three components; the rotation angle is in radians. |
| `s`, `power`, `weight` | Scale, exponent or averaging weight; in `qf16_*` these values are also Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L24323)

  creates NEW quaternion with individual axis components

  **Call shape [`glm_quat`](../../docs/core_catalog/bindings/math.lm2#L24323):**

  ```lm2
  math\linear\cglm\quat(input_q input_angle input_x input_y input_z)
  ```

  **Implementation in header:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-179) · [LMX adapter: math.lm2:24301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24301)

  Source: [quat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-168) · [LMX adapter: math.lm2:24301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24301) · [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-179) · [LMX adapter: math.lm2:24301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1c4aa760e8e4f41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L29657)

  add (componentwise) two quaternions and store result in dest

  **Call shape [`glm_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29657):**

  ```lm2
  math\linear\cglm\quat_add(input_p input_q input_dest)
  ```

  **Implementation in header:** [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-349) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627)

  Source: [quat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-340) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627) · [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-349) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca160fc41977cfbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29726)

  conjugate of quaternion

  **Call shape [`glm_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29726):**

  ```lm2
  math\linear\cglm\quat_conjugate(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-321) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  Source: [quat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-313) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-321) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a5014f58a3d44c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29691)

  dot product of two quaternion

  **Call shape [`glm_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29691):**

  ```lm2
  math\linear\cglm\quat_dot(input_p input_q)
  ```

  **Implementation in header:** [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-309) · [LMX adapter: math.lm2:29677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29677)

  Source: [quat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-301) · [LMX adapter: math.lm2:29677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29677) · [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-309) · [LMX adapter: math.lm2:29677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29677)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0fb1c52a043878ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24487)

  returns imaginary part of quaternion

  **Call shape [`glm_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24487):**

  ```lm2
  math\linear\cglm\quat_imag(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-385) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

  Source: [quat.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-377) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455) · [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-385) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85f0f0528cfc895).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L29783)

  returns length of imaginary part of quaternion

  **Call shape [`glm_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L29783):**

  ```lm2
  math\linear\cglm\quat_imaglen(input_q)
  ```

  <a id="worked-capi_d746cf5d218f0b88"></a>
  **LMX example · `glm_quat_imaglen`**

  Measure how far the result of `quat_imaglen` lies from `reference`.

  ```lm2
  float: observed := math\linear\cglm\quat_imaglen(q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-409) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  Source: [quat.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-402) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-409) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d746cf5d218f0b88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24494)

  returns normalized imaginary part of quaternion

  **Call shape [`glm_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24494):**

  ```lm2
  math\linear\cglm\quat_imagn(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-398) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

  Source: [quat.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-391) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455) · [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-398) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d98c24d7919ef645).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1167 (cglm: glm_quat_imagn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1167) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29740)

  inverse of non-zero quaternion

  **Call shape [`glm_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29740):**

  ```lm2
  math\linear\cglm\quat_inv(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-334) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  Source: [quat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-326) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-334) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36b1028e2bc2d4d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29665)

  multiplies two quaternion and stores result in dest this is also called Hamilton Product

  **Call shape [`glm_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29665):**

  ```lm2
  math\linear\cglm\quat_mul(input_p input_q input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  According to WikiPedia:
  The product of two rotation quaternions [clarification needed] will be
  equivalent to the rotation q followed by the rotation p

  </details>

  **Implementation in header:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627)

  Source: [quat.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-441) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627) · [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32378c5153e06ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L29789)

  returns norm (magnitude) of quaternion

  **Call shape [`glm_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L29789):**

  ```lm2
  math\linear\cglm\quat_norm(input_q)
  ```

  **Implementation in header:** [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-234) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  Source: [quat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-227) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-234) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f429ccdb72066dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L29820)

  Macros: GLM_QUAT_IDENTITY_INIT GLM_QUAT_IDENTITY

  **Call shape [`glm_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L29820):**

  ```lm2
  math\linear\cglm\quat_normalize(input_q)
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

  **Implementation in header:** [quat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-297) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799)

  Source: [quat.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-8) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799) · [quat.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-79) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bcd857a0f165e19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29747)

  normalize quaternion and store result in dest

  **Call shape [`glm_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29747):**

  ```lm2
  math\linear\cglm\quat_normalize_to(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  Source: [quat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-238) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e398760657ccb109).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L29795)

  returns real part of quaternion

  **Call shape [`glm_quat_real`](../../docs/core_catalog/bindings/math.lm2#L29795):**

  ```lm2
  math\linear\cglm\quat_real(input_q)
  ```

  **Implementation in header:** [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-373) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  Source: [quat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-366) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-373) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79dc5992ac0e3ac6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29673)

  subtract (componentwise) two quaternions and store result in dest

  **Call shape [`glm_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29673):**

  ```lm2
  math\linear\cglm\quat_sub(input_p input_q input_dest)
  ```

  **Implementation in header:** [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-362) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627)

  Source: [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-353) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627) · [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-362) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0ab32a4e8c54fe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L24370)

  creates NEW quaternion with axis vector

  **Call shape [`glm_quatv`](../../docs/core_catalog/bindings/math.lm2#L24370):**

  ```lm2
  math\linear\cglm\quatv(input_q input_angle input_axis)
  ```

  **Implementation in header:** [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-152) · [LMX adapter: math.lm2:24354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24354)

  Source: [quat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-143) · [LMX adapter: math.lm2:24354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24354) · [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-152) · [LMX adapter: math.lm2:24354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24354)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ca60dc0dc2b0f5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L24296)

  **Call shape [`glm_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24296):**

  ```lm2
  math\linear\cglm\versor_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367) · [LMX adapter: math.lm2:24284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24284)

  Source: [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367) · [LMX adapter: math.lm2:24284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24284) · [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367) · [LMX adapter: math.lm2:24284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24284)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ffdc56f44d3a94cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L24313)

  **Call shape [`glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L24313):**

  ```lm2
  math\linear\cglm\glmc_quat(input_q input_angle input_x input_y input_z)
  ```

  **C implementation:** [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-31)

  Source: [quat.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-30) · [LMX adapter: math.lm2:24301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24301) · [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9e74b49789275f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29635)

  **Call shape [`glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29635):**

  ```lm2
  math\linear\cglm\glmc_quat_add(input_p input_q input_dest)
  ```

  **C implementation:** [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-91)

  Source: [quat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-70) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627) · [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7eee6d3d1dda7bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29701)

  **Call shape [`glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29701):**

  ```lm2
  math\linear\cglm\glmc_quat_conjugate(input_q input_dest)
  ```

  **C implementation:** [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-79)

  Source: [quat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-62) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507ae540379321c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29684)

  **Call shape [`glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29684):**

  ```lm2
  math\linear\cglm\glmc_quat_dot(input_p input_q)
  ```

  **C implementation:** [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-73)

  Source: [quat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-58) · [LMX adapter: math.lm2:29677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29677) · [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fe5de6ea41a5b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24467)

  **Call shape [`glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24467):**

  ```lm2
  math\linear\cglm\glmc_quat_imag(input_q input_dest)
  ```

  **C implementation:** [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-109)

  Source: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455) · [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e94cb97383bed6ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L29761)

  **Call shape [`glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L29761):**

  ```lm2
  math\linear\cglm\glmc_quat_imaglen(input_q)
  ```

  **C implementation:** [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-121)

  Source: [quat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-90) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a00d89b2b68648c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24473)

  **Call shape [`glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24473):**

  ```lm2
  math\linear\cglm\glmc_quat_imagn(input_q input_dest)
  ```

  **C implementation:** [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-115)

  Source: [quat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-86) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455) · [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_984bbebe6f0d0d58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1167 (cglm: glmc_quat_imagn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1167) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29713)

  **Call shape [`glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29713):**

  ```lm2
  math\linear\cglm\glmc_quat_inv(input_q input_dest)
  ```

  **C implementation:** [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-85)

  Source: [quat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-66) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8035cb5e165a2256).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29642)

  **Call shape [`glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29642):**

  ```lm2
  math\linear\cglm\glmc_quat_mul(input_p input_q input_dest)
  ```

  **C implementation:** [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-139)

  Source: [quat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-102) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627) · [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_664ade40271e54e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L29766)

  **Call shape [`glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L29766):**

  ```lm2
  math\linear\cglm\glmc_quat_norm(input_q)
  ```

  **C implementation:** [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-55)

  Source: [quat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-46) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21000115198cfa6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L29808)

  **Call shape [`glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L29808):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize(input_q)
  ```

  **C implementation:** [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-67)

  Source: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-54) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799) · [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_883204ad1ece2bf2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29719)

  **Call shape [`glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29719):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize_to(input_q input_dest)
  ```

  **C implementation:** [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-61)

  Source: [quat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-50) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52342a2088f32a64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L29771)

  **Call shape [`glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L29771):**

  ```lm2
  math\linear\cglm\glmc_quat_real(input_q)
  ```

  **C implementation:** [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-103)

  Source: [quat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-78) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e14bd5a5df286067).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29649)

  **Call shape [`glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29649):**

  ```lm2
  math\linear\cglm\glmc_quat_sub(input_p input_q input_dest)
  ```

  **C implementation:** [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-97)

  Source: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-74) · [LMX adapter: math.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29627) · [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ede08e9a1d08d797).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L24362)

  **Call shape [`glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L24362):**

  ```lm2
  math\linear\cglm\glmc_quatv(input_q input_angle input_axis)
  ```

  **C implementation:** [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-37)

  Source: [quat.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-34) · [LMX adapter: math.lm2:24354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24354) · [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2364eb0bea04e09d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24290)

  **Call shape [`glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24290):**

  ```lm2
  math\linear\cglm\glmc_versor_print(input_vec input_ostream)
  ```

  **C implementation:** [io.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-43)

  Source: [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-40) · [LMX adapter: math.lm2:24284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24284) · [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-40) · [LMX adapter: math.lm2:24284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24284)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_edfc0418b0fe7670).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L9282)

  creates NEW quaternion with individual axis components

  **Result:** quaternion

  **Call shape [`glms_quat`](../../docs/core_catalog/bindings/math.lm2#L9282):**

  ```lm2
  math\linear\cglm\glms_quat(input_angle input_x input_y input_z)
  ```

  **Implementation in header:** [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-150) · [LMX adapter: math.lm2:9269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9269)

  Source: [quat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-139) · [LMX adapter: math.lm2:9269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9269) · [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-150) · [LMX adapter: math.lm2:9269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8bbde799de9ef3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L10301)

  makes given quat to identity

  **Result:** identity quaternion

  **Call shape [`glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L10301):**

  ```lm2
  math\linear\cglm\glms_quat_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (33)</summary>

  - [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)
  - [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)

  </details>

  Source: [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-75) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293) · [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10293)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1bb7fe7d6f690ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29842)

  **Call shape [`glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29842):**

  ```lm2
  math\linear\cglm\glms_quat_add(input_p input_q)
  ```

  **Implementation in header:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835)

  Source: [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835) · [quat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-240) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef6d5a191f0760d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29874)

  **Call shape [`glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29874):**

  ```lm2
  math\linear\cglm\glms_quat_conjugate(input_q)
  ```

  **Implementation in header:** [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869)

  Source: [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869) · [quat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-212) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_886848ba0dcd36bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29865)

  **Call shape [`glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29865):**

  ```lm2
  math\linear\cglm\glms_quat_dot(input_p input_q)
  ```

  **Implementation in header:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29858)

  Source: [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29858) · [quat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-199) · [LMX adapter: math.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2194da480cfece9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L29898)

  **Call shape [`glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L29898):**

  ```lm2
  math\linear\cglm\glms_quat_imaglen(input_q)
  ```

  **Implementation in header:** [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888)

  Source: [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888) · [quat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-283) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_321055e187cd32af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L29947)

  **Call shape [`glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L29947):**

  ```lm2
  math\linear\cglm\glms_quat_imagn(input_q)
  ```

  **Implementation in header:** [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [LMX adapter: math.lm2:29937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29937)

  Source: [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [LMX adapter: math.lm2:29937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29937) · [quat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-270) · [LMX adapter: math.lm2:29937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29937)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8ed1c3180df3a7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29879)

  **Call shape [`glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29879):**

  ```lm2
  math\linear\cglm\glms_quat_inv(input_q)
  ```

  **Implementation in header:** [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869)

  Source: [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869) · [quat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-226) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1da69383a1faec1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29848)

  **Call shape [`glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29848):**

  ```lm2
  math\linear\cglm\glms_quat_mul(input_p input_q)
  ```

  **Implementation in header:** [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835)

  Source: [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835) · [quat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-324) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1dfb4bea85271b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L29903)

  **Call shape [`glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L29903):**

  ```lm2
  math\linear\cglm\glms_quat_norm(input_q)
  ```

  **Implementation in header:** [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888)

  Source: [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888) · [quat.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-174) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a9d8bddc013282b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L29884)

  **Call shape [`glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L29884):**

  ```lm2
  math\linear\cglm\glms_quat_normalize(input_q)
  ```

  **Implementation in header:** [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869)

  Source: [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869) · [quat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-185) · [LMX adapter: math.lm2:29869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29869)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62d00984a0a2f64f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29854)

  **Call shape [`glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29854):**

  ```lm2
  math\linear\cglm\glms_quat_sub(input_p input_q)
  ```

  **Implementation in header:** [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835)

  Source: [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835) · [quat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-255) · [LMX adapter: math.lm2:29835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29835)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15cf092a9349e356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14861)

  creates NEW quaternion with axis vector

  **Result:** quaternion

  **Call shape [`glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14861):**

  ```lm2
  math\linear\cglm\glms_quatv(input_angle input_axis)
  ```

  **Implementation in header:** [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-133) · [LMX adapter: math.lm2:14852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14852)

  Source: [quat.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-124) · [LMX adapter: math.lm2:14852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14852) · [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-133) · [LMX adapter: math.lm2:14852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14852)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b47cf99c93a03516).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24630)

  **Call shape [`glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24630):**

  ```lm2
  math\linear\cglm\glms_versor_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91) · [LMX adapter: math.lm2:24624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24624)

  Source: [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91) · [LMX adapter: math.lm2:24624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24624) · [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91) · [LMX adapter: math.lm2:24624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24624)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c8091135693e8b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L33476)

  Add two quaternions, dest = q + r

  **Call shape [`qf16_add`](../../docs/core_catalog/bindings/math.lm2#L33476):**

  ```lm2
  math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
  ```

  **C implementation:** [fixquat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-25)

  Source: [fixquat.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-23) · [LMX adapter: math.lm2:33465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465) · [fixquat.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-24) · [LMX adapter: math.lm2:33465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_7e5420bcffd72436).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:24 (libfixmatrix: qf16_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-24) · [LMX adapter: math.lm2:33465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)

- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L33503)

  Weighted average of two quaternions Think of it as q = w * q1 + (1 - w) * q2, but the internal algorithm considers attitudes.

  **Call shape [`qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L33503):**

  ```lm2
  math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Weighted average
  See http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf

  </details>

  **C implementation:** [fixquat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-89)

  Source: [fixquat.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-87) · [fixquat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-44) · [LMX adapter: math.lm2:33491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33491)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2449dd299436a853).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:46 (libfixmatrix: qf16_avg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-46) · [LMX adapter: math.lm2:33491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33491)

- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L33418)

  Conjugate of quaternion

  **Call shape [`qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L33418):**

  ```lm2
  math\linear\libfixmatrix\qf16_conj(input_dest input_q)
  ```

  **C implementation:** [fixquat.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-5)

  Source: [fixquat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-4) · [fixquat.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-17) · [LMX adapter: math.lm2:33411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_424ff4a7a943b459).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:18 (libfixmatrix: qf16_conj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-18) · [LMX adapter: math.lm2:33411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)

- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33452)

  Divide quaternion by scalar

  **Call shape [`qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33452):**

  ```lm2
  math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
  ```

  **C implementation:** [fixquat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-43)

  Source: [fixquat.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-42) · [fixquat.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-29) · [LMX adapter: math.lm2:33443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0d7ed99fafeb573e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:30 (libfixmatrix: qf16_div_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-30) · [LMX adapter: math.lm2:33443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)

- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L33715)

  Dot product of two quaternions

  **Call shape [`qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L33715):**

  ```lm2
  math\linear\libfixmatrix\qf16_dot(input_q input_r)
  ```

  **C implementation:** [fixquat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-51)

  Source: [fixquat.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-32) · [LMX adapter: math.lm2:33705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33705) · [fixquat.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-33) · [LMX adapter: math.lm2:33705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33705)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b8b10c164bbc214e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:33 (libfixmatrix: qf16_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-33) · [LMX adapter: math.lm2:33705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33705)

- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L33530)

  **Call shape [`qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L33530):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
  ```

  **Implementation in header:** [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33522)

  Source: [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_caf67d397fb6d1ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:58 (libfixmatrix: qf16_from_v3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33522)

- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33486)

  Multiply two quaternions, dest = q * r.

  **Call shape [`qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33486):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Multiply two quaternions, dest = a * b.

  </details>

  **C implementation:** [fixquat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-14)

  Source: [fixquat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-13) · [fixquat.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-20) · [LMX adapter: math.lm2:33465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8ec9bb6f01782916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:21 (libfixmatrix: qf16_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-21) · [LMX adapter: math.lm2:33465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)

- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33460)

  Multiply quaternion by scalar

  **Call shape [`qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33460):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
  ```

  **C implementation:** [fixquat.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-34)

  Source: [fixquat.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-33) · [fixquat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-26) · [LMX adapter: math.lm2:33443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_7c4add17fbb1e0a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:27 (libfixmatrix: qf16_mul_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-27) · [LMX adapter: math.lm2:33443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)

- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L33701)

  Quaternion norm

  **Call shape [`qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L33701):**

  ```lm2
  math\linear\libfixmatrix\qf16_norm(input_q)
  ```

  **C implementation:** [fixquat.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-57)

  Source: [fixquat.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-56) · [fixquat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-35) · [LMX adapter: math.lm2:33695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33695)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_5ca2106055515a97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:36 (libfixmatrix: qf16_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-36) · [LMX adapter: math.lm2:33695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33695)

- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L33425)

  Normalize quaternion

  **Call shape [`qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L33425):**

  ```lm2
  math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
  ```

  **C implementation:** [fixquat.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-63)

  Source: [fixquat.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-62) · [fixquat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-38) · [LMX adapter: math.lm2:33411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_ab3d6b934ae953d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:39 (libfixmatrix: qf16_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-39) · [LMX adapter: math.lm2:33411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)

- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L33439)

  Quaternion power (exponentation)

  **Call shape [`qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L33439):**

  ```lm2
  math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Quaternion power

  </details>

  **C implementation:** [fixquat.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-69)

  Source: [fixquat.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-68) · [fixquat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-41) · [LMX adapter: math.lm2:33430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33430)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_f7e0c40787bdfe37).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:42 (libfixmatrix: qf16_pow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-42) · [LMX adapter: math.lm2:33430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33430)

- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L33606)

  **Call shape [`qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L33606):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
  ```

  **Implementation in header:** [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:33600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

  Source: [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:33600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0080df7c5e529414).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:66 (libfixmatrix: qf16_to_v3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:33600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L34215)

  **Call shape [`quat_conj`](../../docs/core_catalog/bindings/math.lm2#L34215):**

  ```lm2
  math\linear\linmath\quat_conj(input_r input_q)
  ```

  **Implementation in header:** [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34209)

  Source: [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_0c6ed2899402f2dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:467 (linmath: quat_conj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34209)

- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L34228)

  **Call shape [`quat_mul`](../../docs/core_catalog/bindings/math.lm2#L34228):**

  ```lm2
  math\linear\linmath\quat_mul(input_r input_p input_q)
  ```

  **Implementation in header:** [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34220)

  Source: [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_820f9701500fc647).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:454 (linmath: quat_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34220)

- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L34309)

  **Call shape [`quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L34309):**

  ```lm2
  math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
  ```

  **Implementation in header:** [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34301)

  Source: [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2dbf83450b655fa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:482 (linmath: quat_mul_vec3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34301)

<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `q`, `ori` | Rotation quaternion `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Three-component vectors: the vector being rotated, source/target directions, up direction, camera position, pivot or rotation axis. |
| `m`, `model` | A 4 × 4 transform. Rotation forms without a separate destination modify the supplied matrix. |
| `angle` | Rotation angle in radians. |
| `dest`, `r` | Resulting vector, quaternion or matrix of the appropriate type. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L29777)

  returns angle of quaternion

  **Call shape [`glm_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L29777):**

  ```lm2
  math\linear\cglm\quat_angle(input_q)
  ```

  <a id="worked-capi_10e69ae1930261cc"></a>
  **LMX example · `glm_quat_angle`**

  The quaternion q turns a camera by a quarter turn. Express the angle in degrees.

  ```lm2
  float: radians := math\linear\cglm\quat_angle(q)
  float: degrees := radians * 57.29578
  ```

  About 1.57 radians converts to 90°.

  **Implementation in header:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  Source: [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-413) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10e69ae1930261cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24480)

  axis of quaternion

  **Call shape [`glm_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24480):**

  ```lm2
  math\linear\cglm\quat_axis(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-437) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

  Source: [quat.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-429) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455) · [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-437) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b1101405642b4ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L22531)

  creates look rotation quaternion

  **Call shape [`glm_quat_for`](../../docs/core_catalog/bindings/math.lm2#L22531):**

  ```lm2
  math\linear\cglm\quat_for(input_dir input_up input_dest)
  ```

  **Implementation in header:** [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-819) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515)

  Source: [quat.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-810) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515) · [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-819) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_585c336c1b7c3470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22453)

  creates look rotation quaternion using source and destination positions p suffix stands for position

  **Call shape [`glm_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22453):**

  ```lm2
  math\linear\cglm\quat_forp(input_from input_to input_up input_dest)
  ```

  **Implementation in header:** [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-844) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434)

  Source: [quat.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-833) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434) · [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-844) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_657527918721db07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22511)

  compute quaternion rotating vector A to vector B

  **Call shape [`glm_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22511):**

  ```lm2
  math\linear\cglm\quat_from_vecs(input_a input_b input_dest)
  ```

  **Implementation in header:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22495)

  Source: [quat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-196) · [LMX adapter: math.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22495) · [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-205) · [LMX adapter: math.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ec9f48341c9cbba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L22719)

  creates view matrix using quaternion as camera orientation

  **Call shape [`glm_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22719):**

  ```lm2
  math\linear\cglm\quat_look(input_eye input_ori input_dest)
  ```

  **Implementation in header:** [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-801) · [LMX adapter: math.lm2:22703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22703)

  Source: [quat.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-792) · [LMX adapter: math.lm2:22703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22703) · [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-801) · [LMX adapter: math.lm2:22703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22703)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c53974077fff667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18969)

  rotate existing transform matrix using quaternion

  **Call shape [`glm_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18969):**

  ```lm2
  math\linear\cglm\quat_rotate(input_m input_q input_dest)
  ```

  **Implementation in header:** [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-887) · [LMX adapter: math.lm2:18953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18953)

  Source: [quat.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-878) · [LMX adapter: math.lm2:18953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18953) · [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-887) · [LMX adapter: math.lm2:18953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18953)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd7705aee67b41d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18990)

  rotate existing transform matrix using quaternion at pivot point

  **Call shape [`glm_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18990):**

  ```lm2
  math\linear\cglm\quat_rotate_at(input_m input_q input_pivot)
  ```

  **Implementation in header:** [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-902) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974)

  Source: [quat.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-893) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974) · [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-902) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_466734ad535f41f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18998)

  rotate NEW transform matrix using quaternion at pivot point

  **Call shape [`glm_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18998):**

  ```lm2
  math\linear\cglm\quat_rotate_atm(input_m input_q input_pivot)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this creates rotation matrix, it assumes you don't have a matrix

  this should work faster than glm_quat_rotate_at because it reduces
  one glm_translate.

  </details>

  **Implementation in header:** [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-926) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974)

  Source: [quat.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-912) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974) · [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-926) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9662f95e768749).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24520)

  rotate vector using using quaternion

  **Call shape [`glm_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24520):**

  ```lm2
  math\linear\cglm\quat_rotatev(input_q input_v input_dest)
  ```

  **Implementation in header:** [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-859) · [LMX adapter: math.lm2:24511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24511)

  Source: [quat.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-850) · [LMX adapter: math.lm2:24511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24511) · [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-859) · [LMX adapter: math.lm2:24511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24511)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31cdce01698188c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L29756)

  **Call shape [`glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L29756):**

  ```lm2
  math\linear\cglm\glmc_quat_angle(input_q)
  ```

  **C implementation:** [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-127)

  Source: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-94) · [LMX adapter: math.lm2:29751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29751) · [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c23ae2ce134b9cf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24461)

  **Call shape [`glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24461):**

  ```lm2
  math\linear\cglm\glmc_quat_axis(input_q input_dest)
  ```

  **C implementation:** [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-133)

  Source: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24455) · [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_578cb843d346c7e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L22523)

  **Call shape [`glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L22523):**

  ```lm2
  math\linear\cglm\glmc_quat_for(input_dir input_up input_dest)
  ```

  **C implementation:** [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-205)

  Source: [quat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-146) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515) · [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_94f9f399fa7c423a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22444)

  **Call shape [`glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22444):**

  ```lm2
  math\linear\cglm\glmc_quat_forp(input_from input_to input_up input_dest)
  ```

  **C implementation:** [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-211)

  Source: [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-150) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434) · [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1559d8899d2cbcc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22503)

  **Call shape [`glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22503):**

  ```lm2
  math\linear\cglm\glmc_quat_from_vecs(input_a input_b input_dest)
  ```

  **C implementation:** [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-49)

  Source: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-42) · [LMX adapter: math.lm2:22495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22495) · [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_780828be1cb63c52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22711)

  **Call shape [`glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22711):**

  ```lm2
  math\linear\cglm\glmc_quat_look(input_eye input_ori input_dest)
  ```

  **C implementation:** [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-199)

  Source: [quat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-142) · [LMX adapter: math.lm2:22703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22703) · [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aa65687e03d5422).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18961)

  **Call shape [`glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18961):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate(input_m input_q input_dest)
  ```

  **C implementation:** [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-223)

  Source: [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-158) · [LMX adapter: math.lm2:18953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18953) · [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8baba662a421076b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19010)

  **Call shape [`glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19010):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_at(input_model input_q input_pivot)
  ```

  **C implementation:** [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-229)

  Source: [quat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-162) · [LMX adapter: math.lm2:19002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19002) · [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0907491eb2746e92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18982)

  **Call shape [`glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18982):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_atm(input_m input_q input_pivot)
  ```

  **C implementation:** [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-235)

  Source: [quat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-166) · [LMX adapter: math.lm2:18974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18974) · [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10d7f82c6a8b353a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24507)

  **Call shape [`glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24507):**

  ```lm2
  math\linear\cglm\glmc_quat_rotatev(input_from input_to input_dest)
  ```

  **C implementation:** [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-217)

  Source: [quat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-154) · [LMX adapter: math.lm2:24499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24499) · [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dc8211c35554a622).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L29893)

  **Call shape [`glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L29893):**

  ```lm2
  math\linear\cglm\glms_quat_angle(input_q)
  ```

  **Implementation in header:** [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888)

  Source: [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888) · [quat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-294) · [LMX adapter: math.lm2:29888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29888)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45f563228e041e6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L29942)

  **Call shape [`glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L29942):**

  ```lm2
  math\linear\cglm\glms_quat_axis(input_q)
  ```

  **Implementation in header:** [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [LMX adapter: math.lm2:29937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29937)

  Source: [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [LMX adapter: math.lm2:29937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29937) · [quat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-305) · [LMX adapter: math.lm2:29937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29937)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a3c25b1519c09f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L27796)

  **Call shape [`glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L27796):**

  ```lm2
  math\linear\cglm\glms_quat_for(input_dir input_up)
  ```

  **Implementation in header:** [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [LMX adapter: math.lm2:27787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27787)

  Source: [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [LMX adapter: math.lm2:27787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27787) · [quat.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-496) · [LMX adapter: math.lm2:27787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27787)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e368fc9a602f940).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L27987)

  **Call shape [`glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L27987):**

  ```lm2
  math\linear\cglm\glms_quat_forp(input_from input_to input_up)
  ```

  **Implementation in header:** [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [LMX adapter: math.lm2:27975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27975)

  Source: [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [LMX adapter: math.lm2:27975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27975) · [quat.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-512) · [LMX adapter: math.lm2:27975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27975)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_024d500f3fdf7e04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L27619)

  **Call shape [`glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L27619):**

  ```lm2
  math\linear\cglm\glms_quat_from_vecs(input_a input_b)
  ```

  **Implementation in header:** [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [LMX adapter: math.lm2:27610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27610)

  Source: [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [LMX adapter: math.lm2:27610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27610) · [quat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-159) · [LMX adapter: math.lm2:27610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27610)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_256cb9dc76601d00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L23377)

  **Call shape [`glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L23377):**

  ```lm2
  math\linear\cglm\glms_quat_look(input_eye input_ori)
  ```

  **Implementation in header:** [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [LMX adapter: math.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23369)

  Source: [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [LMX adapter: math.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23369) · [quat.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-481) · [LMX adapter: math.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23369)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fded54886c77ad0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19916)

  **Call shape [`glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19916):**

  ```lm2
  math\linear\cglm\glms_quat_rotate(input_m input_q)
  ```

  **Implementation in header:** [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [LMX adapter: math.lm2:19907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19907)

  Source: [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [LMX adapter: math.lm2:19907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19907) · [quat.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-543) · [LMX adapter: math.lm2:19907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19907)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f5b9d876a89cf2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19932)

  **Call shape [`glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19932):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_at(input_m input_q input_pivot)
  ```

  **Implementation in header:** [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [LMX adapter: math.lm2:19921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19921)

  Source: [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [LMX adapter: math.lm2:19921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19921) · [quat.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-557) · [LMX adapter: math.lm2:19921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19921)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c769f98810201a91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L24655)

  **Call shape [`glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L24655):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_atm(input_q input_pivot)
  ```

  **Implementation in header:** [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:24648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24648)

  Source: [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:24648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24648) · [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [LMX adapter: math.lm2:24648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24648)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d42269d3fd81992).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24666)

  **Call shape [`glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24666):**

  ```lm2
  math\linear\cglm\glms_quat_rotatev(input_q input_v)
  ```

  **Implementation in header:** [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [LMX adapter: math.lm2:24659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24659)

  Source: [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [LMX adapter: math.lm2:24659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24659) · [quat.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-528) · [LMX adapter: math.lm2:24659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_908c6d132529def6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L33518)

  Unit quaternion from axis and angle. Axis should have unit length and angle in radians.

  **Call shape [`qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L33518):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
  ```

  **C implementation:** [fixquat.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-112)

  Source: [fixquat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-48) · [LMX adapter: math.lm2:33508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33508) · [fixquat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-50) · [LMX adapter: math.lm2:33508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_46412928403c9f3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:50 (libfixmatrix: qf16_from_axis_angle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-50) · [LMX adapter: math.lm2:33508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33508)

- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L33620)

  Rotate vector using quaternion

  **Call shape [`qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L33620):**

  ```lm2
  math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
  ```

  **C implementation:** [fixquat.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-142)

  Source: [fixquat.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-55) · [LMX adapter: math.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33611) · [fixquat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-56) · [LMX adapter: math.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33611)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_adf80ad7aeb7cb19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:56 (libfixmatrix: qf16_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-56) · [LMX adapter: math.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33611)

- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L34193)

  **Call shape [`quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L34193):**

  ```lm2
  math\linear\linmath\quat_rotate(input_r input_angle input_axis)
  ```

  **Implementation in header:** [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34185)

  Source: [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ddda6f6d81b91bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:474 (linmath: quat_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34185)

  <a id="scenario-linmath-quaternion-turn"></a>
  **Turning a direction by a quarter rotation**

  Rotate direction (1,0,0) by 90° around the Z axis. A quaternion is four numbers that together represent a spatial rotation. Build it from a unit axis and an angle of π/2 radians, then apply it to the direction.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathQuaternionTurn:
      return: int
      run:
          math\linear\linmath\vec3: axis := [0.0, 0.0, 1.0]
          math\linear\linmath\vec3: direction := [1.0, 0.0, 0.0]
          math\linear\linmath\vec3: turned := [0.0, 0.0, 0.0]
          math\linear\linmath\quat: rotation := [0.0, 0.0, 0.0, 1.0]
          math\linear\linmath\quat_rotate(rotation 1.5707963267948966 axis)
          math\linear\quat_mul_vec3(turned rotation direction)
          Standard\assert(math\fabs(turned[0]) < 1e-6)
          Standard\assert(math\fabs(turned[1] - 1.0) < 1e-6)
          Standard\assert(math\fabs(turned[2]) < 1e-6)
          Standard\puts("turned direction = (0, 1, 0)")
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

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29733)

  copy quaternion to another one

  **Call shape [`glm_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29733):**

  ```lm2
  math\linear\cglm\quat_copy(input_q input_dest)
  ```

  **Implementation in header:** [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-192) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  Source: [quat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-184) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-192) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5871231e110cde7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L29814)

  makes given quat to identity

  **Call shape [`glm_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L29814):**

  ```lm2
  math\linear\cglm\quat_identity(input_q)
  ```

  <a id="worked-capi_17358ef8cfa21d14"></a>
  **LMX example · `glm_quat_identity`**

  Count calls to `quat_identity` while processing the next item.

  ```lm2
  if: hasItem
      math\linear\cglm\quat_identity(q)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-101) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799)

  Source: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-94) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799) · [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-101) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17358ef8cfa21d14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24450)

  make given quaternion array's each element identity quaternion

  **Call shape [`glm_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24450):**

  ```lm2
  math\linear\cglm\quat_identity_array(input_q input_count)
  ```

  **Implementation in header:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-116) · [LMX adapter: math.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24437)

  Source: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-106) · [LMX adapter: math.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24437) · [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-116) · [LMX adapter: math.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24437)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7fab8163e303aa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L24349)

  inits quaternion with raw values

  **Call shape [`glm_quat_init`](../../docs/core_catalog/bindings/math.lm2#L24349):**

  ```lm2
  math\linear\cglm\quat_init(input_q input_x input_y input_z input_w)
  ```

  **Implementation in header:** [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-136) · [LMX adapter: math.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24327)

  Source: [quat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-125) · [LMX adapter: math.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24327) · [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-136) · [LMX adapter: math.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24327)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c30aded8ecd0e27a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13832)

  Create quaternion from pointer

  **Call shape [`glm_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13832):**

  ```lm2
  math\linear\cglm\quat_make(input_src input_dest)
  ```

  **Implementation in header:** [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-944) · [LMX adapter: math.lm2:13819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13819)

  Source: [quat.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-936) · [LMX adapter: math.lm2:13819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13819) · [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-944) · [LMX adapter: math.lm2:13819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13819)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55a1cd74b3cf1c10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29707)

  **Call shape [`glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29707):**

  ```lm2
  math\linear\cglm\glmc_quat_copy(input_q input_dest)
  ```

  **C implementation:** [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-43)

  Source: [quat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-38) · [LMX adapter: math.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29695) · [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6f07ab51703caed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L29803)

  **Call shape [`glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L29803):**

  ```lm2
  math\linear\cglm\glmc_quat_identity(input_q)
  ```

  **C implementation:** [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-13)

  Source: [quat.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-18) · [LMX adapter: math.lm2:29799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29799) · [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40dfe408a41be291).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24443)

  **Call shape [`glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24443):**

  ```lm2
  math\linear\cglm\glmc_quat_identity_array(input_q input_count)
  ```

  **C implementation:** [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-19)

  Source: [quat.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-22) · [LMX adapter: math.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24437) · [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4719f70e81633690).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L24339)

  **Call shape [`glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L24339):**

  ```lm2
  math\linear\cglm\glmc_quat_init(input_q input_x input_y input_z input_w)
  ```

  **C implementation:** [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-25)

  Source: [quat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-26) · [LMX adapter: math.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24327) · [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2dc97e5497c0afca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13825)

  **Call shape [`glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13825):**

  ```lm2
  math\linear\cglm\glmc_quat_make(input_src input_dest)
  ```

  **C implementation:** [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-241)

  Source: [quat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-170) · [LMX adapter: math.lm2:13819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13819) · [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dc85711a5405cb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L24888)

  **Call shape [`glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L24888):**

  ```lm2
  math\linear\cglm\glms_quat_identity()
  ```

  **Implementation in header:** [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:24883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24883)

  Source: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [LMX adapter: math.lm2:24883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24883)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_197ffcbf357d855a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24643)

  **Call shape [`glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24643):**

  ```lm2
  math\linear\cglm\glms_quat_identity_array(input_q input_count)
  ```

  **Implementation in header:** [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:24635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24635)

  Source: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [LMX adapter: math.lm2:24635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24635) · [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-94) · [LMX adapter: math.lm2:24635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24635)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_401b4032e2dfb0ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L10256)

  **Call shape [`glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L10256):**

  ```lm2
  math\linear\cglm\glms_quat_init(input_x input_y input_z input_w)
  ```

  **Implementation in header:** [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:10241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10241)

  Source: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [LMX adapter: math.lm2:10241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10241) · [quat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-113) · [LMX adapter: math.lm2:10241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccee383e4a9bed80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L9199)

  **Call shape [`glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L9199):**

  ```lm2
  math\linear\cglm\glms_quat_make(input_src)
  ```

  **Implementation in header:** [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595) · [LMX adapter: math.lm2:9193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9193)

  Source: [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595) · [LMX adapter: math.lm2:9193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9193) · [quat.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-590) · [LMX adapter: math.lm2:9193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4e118fccd6a7ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L34535)

  **Call shape [`quat_identity`](../../docs/core_catalog/bindings/math.lm2#L34535):**

  ```lm2
  math\linear\linmath\quat_identity(input_q)
  ```

  **Implementation in header:** [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34531)

  Source: [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8bcc1fee37f014fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:449 (linmath: quat_identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34531)

<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `q`, `r` | The two quaternions being interpolated. |
| `t` | Interpolation parameter: 0 selects the first quaternion, 1 the second. |
| `dest` | Interpolation destination; `glms_*` returns it by value. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24552)

  interpolates between two quaternions using linear interpolation (LERP)

  **Call shape [`glm_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24552):**

  ```lm2
  math\linear\cglm\quat_lerp(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-659) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  Source: [quat.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-648) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-659) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fde879c02479b968).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24561)

  interpolates between two quaternions using linear interpolation (LERP)

  **Call shape [`glm_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24561):**

  ```lm2
  math\linear\cglm\quat_lerpc(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-674) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  Source: [quat.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-663) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-674) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4a32d13c23b79a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24571)

  interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)

  **Call shape [`glm_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24571):**

  ```lm2
  math\linear\cglm\quat_nlerp(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-690) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  Source: [quat.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-678) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-690) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc1041796f792580).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24580)

  interpolates between two quaternions using spherical linear interpolation (SLERP)

  **Call shape [`glm_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24580):**

  ```lm2
  math\linear\cglm\quat_slerp(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-712) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  Source: [quat.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-701) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-712) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c311331999ed46f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24589)

  interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path

  **Call shape [`glm_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24589):**

  ```lm2
  math\linear\cglm\quat_slerp_longest(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-757) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  Source: [quat.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-746) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-757) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cd2cdfb547532ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24535)

  **Call shape [`glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24535):**

  ```lm2
  math\linear\cglm\glmc_quat_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-169)

  Source: [quat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-122) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa0ec3ebea31c458).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24543)

  **Call shape [`glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24543):**

  ```lm2
  math\linear\cglm\glmc_quat_lerpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-175)

  Source: [quat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-126) · [LMX adapter: math.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24525) · [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d350a94e75f00742).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24603)

  **Call shape [`glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24603):**

  ```lm2
  math\linear\cglm\glmc_quat_nlerp(input_q input_r input_t input_dest)
  ```

  **C implementation:** [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-181)

  Source: [quat.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-130) · [LMX adapter: math.lm2:24593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24593) · [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9463e80fb690d993).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24611)

  **Call shape [`glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24611):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp(input_q input_r input_t input_dest)
  ```

  **C implementation:** [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-187)

  Source: [quat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-134) · [LMX adapter: math.lm2:24593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24593) · [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2e414bb6d13c8ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24619)

  **Call shape [`glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24619):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp_longest(input_q input_r input_t input_dest)
  ```

  **C implementation:** [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-193)

  Source: [quat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=en#line-138) · [LMX adapter: math.lm2:24593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24593) · [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4be63a38e6e90f44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24680)

  **Call shape [`glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24680):**

  ```lm2
  math\linear\cglm\glms_quat_lerp(input_from input_to input_t)
  ```

  <a id="worked-capi_71b3229d8e8a0452"></a>
  **LMX example · `glms_quat_lerp`**

  Collect the inputs of `glms_quat_lerp` in one method description.

  ```lm2
  ReadGlmsQuatLerp:
      math\linear\cglm\versors: from
      math\linear\cglm\versors: to
      float: t
      return: math\linear\cglm\versors
      run:
          return: math\linear\cglm\glms_quat_lerp(from to t)
  ```

  Calling `run` yields a `versors` value that another method of the same input type can receive.

  **Implementation in header:** [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [quat.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-396) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71b3229d8e8a0452).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24688)

  **Call shape [`glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24688):**

  ```lm2
  math\linear\cglm\glms_quat_lerpc(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-413) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2261fd39ba081ea4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24698)

  **Call shape [`glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24698):**

  ```lm2
  math\linear\cglm\glms_quat_nlerp(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [quat.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-431) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8d76681b9dcc9ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24706)

  **Call shape [`glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24706):**

  ```lm2
  math\linear\cglm\glms_quat_slerp(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [quat.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-448) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc561607a833b8f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24714)

  **Call shape [`glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24714):**

  ```lm2
  math\linear\cglm\glms_quat_slerp_longest(input_from input_to input_t)
  ```

  **Implementation in header:** [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [quat.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-465) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7732a902f407a53b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
