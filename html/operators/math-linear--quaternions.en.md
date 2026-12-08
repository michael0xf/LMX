# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A quaternion represents a rotation, and multiplication composes rotations. Factor order determines transformation order. cglm stores `versor` components as `(x, y, z, w)`; interpolation operations have their own normalization requirements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L34179) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33366) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22661)

  creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22661):**

  ```lm2
  math\linear\cglm\euler_xyz_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-488)

  Source: [euler.h:479](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L479) · [euler.h:488](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5cc68970f63f084b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22668)

  creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22668):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_lh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-38)

  Source: [euler_to_quat_lh.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L29) · [euler_to_quat_lh.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_520ad81c885f1789).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22675)

  creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)

  **Call shape [`glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22675):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_rh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-37)

  Source: [euler_to_quat_rh.h:28](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L28) · [euler_to_quat_rh.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_adcca001cadef739).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22682)

  creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22682):**

  ```lm2
  math\linear\cglm\euler_xzy_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-505)

  Source: [euler.h:496](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L496) · [euler.h:505](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f1ab7b668b0d176).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22689)

  creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22689):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_lh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-61)

  Source: [euler_to_quat_lh.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L52) · [euler_to_quat_lh.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9b8668959b9b276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22696)

  creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)

  **Call shape [`glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22696):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_rh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-61)

  Source: [euler_to_quat_rh.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L52) · [euler_to_quat_rh.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d36b4965920d0bf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22703)

  creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22703):**

  ```lm2
  math\linear\cglm\euler_yxz_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-522)

  Source: [euler.h:513](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L513) · [euler.h:522](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4672d5e95e34096a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22710)

  creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22710):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_lh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-84)

  Source: [euler_to_quat_lh.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L75) · [euler_to_quat_lh.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06be3bccca7a5d6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22717)

  creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)

  **Call shape [`glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22717):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_rh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-85)

  Source: [euler_to_quat_rh.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L76) · [euler_to_quat_rh.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af7b9c1e496d6036).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22724)

  creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22724):**

  ```lm2
  math\linear\cglm\euler_yzx_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-539)

  Source: [euler.h:530](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L530) · [euler.h:539](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e67f12b7ff3cfdd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22731)

  creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22731):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_lh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-107)

  Source: [euler_to_quat_lh.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L98) · [euler_to_quat_lh.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38fefed19067fe81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22738)

  creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)

  **Call shape [`glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22738):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_rh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108)

  Source: [euler_to_quat_rh.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L99) · [euler_to_quat_rh.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_739f0fb394a05eeb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22745)

  creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22745):**

  ```lm2
  math\linear\cglm\euler_zxy_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-556)

  Source: [euler.h:547](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L547) · [euler.h:556](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18534006e19f34d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22752)

  creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22752):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_lh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-130)

  Source: [euler_to_quat_lh.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L121) · [euler_to_quat_lh.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b437f6a00f46ba9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22759)

  creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)

  **Call shape [`glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22759):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_rh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-132)

  Source: [euler_to_quat_rh.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L123) · [euler_to_quat_rh.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8047b544ff5cc286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22766)

  creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22766):**

  ```lm2
  math\linear\cglm\euler_zyx_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-573)

  Source: [euler.h:564](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L564) · [euler.h:573](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6787b8827efbbb79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22773)

  creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L22773):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_lh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-153)

  Source: [euler_to_quat_lh.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L144) · [euler_to_quat_lh.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a1ee5aab9f8ca0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22780)

  creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)

  **Call shape [`glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L22780):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_rh(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-155)

  Source: [euler_to_quat_rh.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L146) · [euler_to_quat_rh.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58cfa58aca0f2e71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17075)

  convert mat3 to quaternion

  **Call shape [`glm_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17075):**

  ```lm2
  math\linear\cglm\mat3_quat(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-267)

  Source: [mat3.h:259](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L259) · [mat3.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2891b2d1dcb18843).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L19068)

  convert mat4's rotation part to quaternion

  **Call shape [`glm_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L19068):**

  ```lm2
  math\linear\cglm\mat4_quat(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-450)

  Source: [mat4.h:442](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L442) · [mat4.h:450](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72d92d38732c369a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24508)

  convert quaternion to mat3

  **Call shape [`glm_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24508):**

  ```lm2
  math\linear\cglm\quat_mat3(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-578)

  Source: [quat.h:570](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L570) · [quat.h:578](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_601240f3797aa9c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24515)

  convert quaternion to mat3 (transposed)

  **Call shape [`glm_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24515):**

  ```lm2
  math\linear\cglm\quat_mat3t(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-617)

  Source: [quat.h:609](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L609) · [quat.h:617](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccaa736cfbe1b031).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24539)

  convert quaternion to mat4

  **Call shape [`glm_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24539):**

  ```lm2
  math\linear\cglm\quat_mat4(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-484)

  Source: [quat.h:476](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L476) · [quat.h:484](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_436a9d086d2afb2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24546)

  convert quaternion to mat4 (transposed)

  **Call shape [`glm_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24546):**

  ```lm2
  math\linear\cglm\quat_mat4t(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-531)

  Source: [quat.h:523](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L523) · [quat.h:531](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c0c42f62f4ec091).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22786)

  **Call shape [`glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L22786):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-67)

  Source: [euler.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L54) · [euler.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4b3c12c8c4aeb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22792)

  **Call shape [`glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L22792):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-73)

  Source: [euler.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L58) · [euler.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77646948f55772d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22798)

  **Call shape [`glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L22798):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-79)

  Source: [euler.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L62) · [euler.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b84d30bb795f9207).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22804)

  **Call shape [`glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L22804):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-85)

  Source: [euler.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L66) · [euler.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c58e0b8b60414ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22810)

  **Call shape [`glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L22810):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-91)

  Source: [euler.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L70) · [euler.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e623a712fe63a2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22816)

  **Call shape [`glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L22816):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx_quat(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-97)

  Source: [euler.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L74) · [euler.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f14decc153f00689).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17068)

  **Call shape [`glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17068):**

  ```lm2
  math\linear\cglm\glmc_mat3_quat(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-67)

  Source: [mat3.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L57) · [mat3.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f108a5817d1cad5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L19061)

  **Call shape [`glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L19061):**

  ```lm2
  math\linear\cglm\glmc_mat4_quat(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-97)

  Source: [mat4.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L78) · [mat4.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4039ebd3b06ff369).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24495)

  **Call shape [`glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L24495):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-157)

  Source: [quat.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L114) · [quat.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b6c164fef0dcd09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24501)

  **Call shape [`glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L24501):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3t(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-163)

  Source: [quat.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L118) · [quat.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b709f5e3f097bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24526)

  **Call shape [`glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L24526):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-145)

  Source: [quat.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L106) · [quat.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a49a4cee849aafd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24532)

  **Call shape [`glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L24532):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4t(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-151)

  Source: [quat.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L110) · [quat.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa48fe179174b278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L27821)

  creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)

  **Result:** quaternion

  **Call shape [`glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L27821):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-167)

  Source: [euler.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L158) · [euler.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca6d7ea73e0264c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27827)

  creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)

  **Call shape [`glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27827):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_lh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-33)

  Source: [euler_to_quat_lh.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L24) · [euler_to_quat_lh.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60883d9cc5479a0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27833)

  creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)

  **Call shape [`glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27833):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_rh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-33)

  Source: [euler_to_quat_rh.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L24) · [euler_to_quat_rh.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ecb44a618ae34dc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L27840)

  creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)

  **Result:** quaternion

  **Call shape [`glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L27840):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-182)

  Source: [euler.h:173](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L173) · [euler.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8dc8dbc9f408a02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27846)

  creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)

  **Call shape [`glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27846):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_lh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-48)

  Source: [euler_to_quat_lh.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L39) · [euler_to_quat_lh.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c398a63d10d1cc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27852)

  creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)

  **Call shape [`glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27852):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_rh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-48)

  Source: [euler_to_quat_rh.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L39) · [euler_to_quat_rh.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad7544c43f12e498).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L27859)

  creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)

  **Result:** quaternion

  **Call shape [`glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L27859):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-197)

  Source: [euler.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L188) · [euler.h:197](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e9b3b86c9700c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27865)

  creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)

  **Call shape [`glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27865):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_lh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-63)

  Source: [euler_to_quat_lh.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L54) · [euler_to_quat_lh.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93b005c80bbb85ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27871)

  creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)

  **Call shape [`glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27871):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_rh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-63)

  Source: [euler_to_quat_rh.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L54) · [euler_to_quat_rh.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3f7b5a3c6248f9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L27878)

  creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)

  **Result:** quaternion

  **Call shape [`glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L27878):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-212)

  Source: [euler.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L203) · [euler.h:212](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_424bc2d493483310).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27884)

  creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)

  **Call shape [`glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27884):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_lh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-78)

  Source: [euler_to_quat_lh.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L69) · [euler_to_quat_lh.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afe7186f3bb8571c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27890)

  creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)

  **Call shape [`glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27890):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_rh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-78)

  Source: [euler_to_quat_rh.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L69) · [euler_to_quat_rh.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36514bef5cd85b85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L27897)

  creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)

  **Result:** quaternion

  **Call shape [`glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L27897):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-227)

  Source: [euler.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L218) · [euler.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7d1402db1cdf4cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27903)

  creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)

  **Call shape [`glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27903):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_lh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-93)

  Source: [euler_to_quat_lh.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L84) · [euler_to_quat_lh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2dee99c035fbc914).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27909)

  creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)

  **Call shape [`glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27909):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_rh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-93)

  Source: [euler_to_quat_rh.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L84) · [euler_to_quat_rh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1014db6f8e011952).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L27916)

  creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)

  **Result:** quaternion

  **Call shape [`glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L27916):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-242)

  Source: [euler.h:233](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L233) · [euler.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e764c9a2d837840b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27922)

  creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)

  **Call shape [`glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L27922):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_lh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=en#line-108)

  Source: [euler_to_quat_lh.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L99) · [euler_to_quat_lh.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78cc827869811a50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27928)

  creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)

  **Call shape [`glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L27928):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_rh(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=en#line-108)

  Source: [euler_to_quat_rh.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L99) · [euler_to_quat_rh.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b048dd313b436db9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12792)

  **Call shape [`glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12792):**

  ```lm2
  math\linear\cglm\glms_mat3_quat(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191)

  Source: [mat3.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L191) · [mat3.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cec871dbe91a489).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L13459)

  **Call shape [`glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L13459):**

  ```lm2
  math\linear\cglm\glms_mat4_quat(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300)

  Source: [mat4.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L300) · [mat4.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07246ab4ba66c73c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L30177)

  **Call shape [`glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L30177):**

  ```lm2
  math\linear\cglm\glms_quat_mat3(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372)

  Source: [quat.h:372](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L372) · [quat.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63c2794ec8edc8cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L30183)

  **Call shape [`glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L30183):**

  ```lm2
  math\linear\cglm\glms_quat_mat3t(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386)

  Source: [quat.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L386) · [quat.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_260c2f6f033f02c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L30192)

  **Call shape [`glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L30192):**

  ```lm2
  math\linear\cglm\glms_quat_mat4(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344)

  Source: [quat.h:344](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L344) · [quat.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_967c49506bfe9f00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L30198)

  **Call shape [`glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L30198):**

  ```lm2
  math\linear\cglm\glms_quat_mat4t(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358)

  Source: [quat.h:358](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L358) · [quat.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f44acaa118584523).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L34464)

  **Call shape [`mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L34464):**

  ```lm2
  math\linear\linmath\mat4x4_from_quat(input_M input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502)

  Source: [linmath.h:502](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7548bf46b7a529f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_from_quat](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)

- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L34436)

  **Call shape [`mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L34436):**

  ```lm2
  math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532)

  Source: [linmath.h:532](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb29e7bbed411826).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4o_mul_quat](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)

- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L33700)

  Unit quaternion to rotation matrix

  **Call shape [`qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L33700):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-124)

  Source: [fixquat.c:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L123) · [fixquat.h:52](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e895db2fac699dbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_to_matrix](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L53)

- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L34516)

  **Call shape [`quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L34516):**

  ```lm2
  math\linear\linmath\quat_from_mat4x4(input_q input_M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546)

  Source: [linmath.h:546](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3ac1e07691cec9fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_from_mat4x4](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)

<a id="family-arithmetic"></a>
### Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `p`, `q`, `r` | cglm/linmath quaternions use `[x, y, z, w]`; `qf16` stores Q16.16 fields `a, b, c, d`, with real part `a`. In linmath `quat_conj`/`quat_mul`, `r` is the result; in `quat_mul_vec3`, it is an output vec3. |
| `dest` | Destination; `glms_*` returns it by value. Normalization without a separate destination modifies `q`. |
| `angle`, `axis`, `x`, `y`, `z` | The axis is a vector or three components; the rotation angle is in radians. |
| `s`, `power`, `weight` | Scale, exponent or averaging weight; in `qf16_*` these values are also Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L24437)

  creates NEW quaternion with individual axis components

  **Call shape [`glm_quat`](../../docs/core_catalog/bindings/math.lm2#L24437):**

  ```lm2
  math\linear\cglm\quat(input_q input_angle input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-179)

  Source: [quat.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L168) · [quat.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1c4aa760e8e4f41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L29912)

  add (componentwise) two quaternions and store result in dest

  **Call shape [`glm_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29912):**

  ```lm2
  math\linear\cglm\quat_add(input_p input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-349)

  Source: [quat.h:340](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L340) · [quat.h:349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca160fc41977cfbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29981)

  conjugate of quaternion

  **Call shape [`glm_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29981):**

  ```lm2
  math\linear\cglm\quat_conjugate(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-321)

  Source: [quat.h:313](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L313) · [quat.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a5014f58a3d44c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29946)

  dot product of two quaternion

  **Call shape [`glm_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29946):**

  ```lm2
  math\linear\cglm\quat_dot(input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-309)

  Source: [quat.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L301) · [quat.h:309](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0fb1c52a043878ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24601)

  returns imaginary part of quaternion

  **Call shape [`glm_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24601):**

  ```lm2
  math\linear\cglm\quat_imag(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-385)

  Source: [quat.h:377](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L377) · [quat.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85f0f0528cfc895).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L30038)

  returns length of imaginary part of quaternion

  **Call shape [`glm_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L30038):**

  ```lm2
  math\linear\cglm\quat_imaglen(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-409)

  Source: [quat.h:402](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L402) · [quat.h:409](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d746cf5d218f0b88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24608)

  returns normalized imaginary part of quaternion

  **Call shape [`glm_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24608):**

  ```lm2
  math\linear\cglm\quat_imagn(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-398)

  Source: [quat.h:391](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L391) · [quat.h:398](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d98c24d7919ef645).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_quat_imagn](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1167)

- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29995)

  inverse of non-zero quaternion

  **Call shape [`glm_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29995):**

  ```lm2
  math\linear\cglm\quat_inv(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-334)

  Source: [quat.h:326](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L326) · [quat.h:334](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36b1028e2bc2d4d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29920)

  multiplies two quaternion and stores result in dest this is also called Hamilton Product

  **Call shape [`glm_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29920):**

  ```lm2
  math\linear\cglm\quat_mul(input_p input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-455)

  Source: [quat.h:441](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L441) · [quat.h:455](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32378c5153e06ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L30044)

  returns norm (magnitude) of quaternion

  **Call shape [`glm_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L30044):**

  ```lm2
  math\linear\cglm\quat_norm(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-234)

  Source: [quat.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L227) · [quat.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f429ccdb72066dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L30075)

  Macros: GLM_QUAT_IDENTITY_INIT GLM_QUAT_IDENTITY

  **Call shape [`glm_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L30075):**

  ```lm2
  math\linear\cglm\quat_normalize(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-297)

  Source: [quat.h:8](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L8) · [quat.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bcd857a0f165e19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L30002)

  normalize quaternion and store result in dest

  **Call shape [`glm_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L30002):**

  ```lm2
  math\linear\cglm\quat_normalize_to(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-246)

  Source: [quat.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L238) · [quat.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e398760657ccb109).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L30050)

  returns real part of quaternion

  **Call shape [`glm_quat_real`](../../docs/core_catalog/bindings/math.lm2#L30050):**

  ```lm2
  math\linear\cglm\quat_real(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-373)

  Source: [quat.h:366](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L366) · [quat.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79dc5992ac0e3ac6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29928)

  subtract (componentwise) two quaternions and store result in dest

  **Call shape [`glm_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29928):**

  ```lm2
  math\linear\cglm\quat_sub(input_p input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-362)

  Source: [quat.h:353](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L353) · [quat.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0ab32a4e8c54fe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L24484)

  creates NEW quaternion with axis vector

  **Call shape [`glm_quatv`](../../docs/core_catalog/bindings/math.lm2#L24484):**

  ```lm2
  math\linear\cglm\quatv(input_q input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-152)

  Source: [quat.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L143) · [quat.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ca60dc0dc2b0f5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L24410)

  **Call shape [`glm_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24410):**

  ```lm2
  math\linear\cglm\versor_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-367)

  Source: [io.h:367](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L367) · [io.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ffdc56f44d3a94cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L24427)

  **Call shape [`glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L24427):**

  ```lm2
  math\linear\cglm\glmc_quat(input_q input_angle input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-31)

  Source: [quat.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L30) · [quat.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9e74b49789275f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29890)

  **Call shape [`glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L29890):**

  ```lm2
  math\linear\cglm\glmc_quat_add(input_p input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-91)

  Source: [quat.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L70) · [quat.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7eee6d3d1dda7bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29956)

  **Call shape [`glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L29956):**

  ```lm2
  math\linear\cglm\glmc_quat_conjugate(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-79)

  Source: [quat.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L62) · [quat.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507ae540379321c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29939)

  **Call shape [`glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L29939):**

  ```lm2
  math\linear\cglm\glmc_quat_dot(input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-73)

  Source: [quat.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L58) · [quat.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fe5de6ea41a5b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24581)

  **Call shape [`glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L24581):**

  ```lm2
  math\linear\cglm\glmc_quat_imag(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-109)

  Source: [quat.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L82) · [quat.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e94cb97383bed6ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L30016)

  **Call shape [`glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L30016):**

  ```lm2
  math\linear\cglm\glmc_quat_imaglen(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-121)

  Source: [quat.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L90) · [quat.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a00d89b2b68648c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24587)

  **Call shape [`glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L24587):**

  ```lm2
  math\linear\cglm\glmc_quat_imagn(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-115)

  Source: [quat.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L86) · [quat.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_984bbebe6f0d0d58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_quat_imagn](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1167)

- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29968)

  **Call shape [`glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L29968):**

  ```lm2
  math\linear\cglm\glmc_quat_inv(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-85)

  Source: [quat.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L66) · [quat.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8035cb5e165a2256).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29897)

  **Call shape [`glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L29897):**

  ```lm2
  math\linear\cglm\glmc_quat_mul(input_p input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-139)

  Source: [quat.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L102) · [quat.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_664ade40271e54e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L30021)

  **Call shape [`glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L30021):**

  ```lm2
  math\linear\cglm\glmc_quat_norm(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-55)

  Source: [quat.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L46) · [quat.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21000115198cfa6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L30063)

  **Call shape [`glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L30063):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-67)

  Source: [quat.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L54) · [quat.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_883204ad1ece2bf2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29974)

  **Call shape [`glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29974):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize_to(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-61)

  Source: [quat.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L50) · [quat.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52342a2088f32a64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L30026)

  **Call shape [`glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L30026):**

  ```lm2
  math\linear\cglm\glmc_quat_real(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-103)

  Source: [quat.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L78) · [quat.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e14bd5a5df286067).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29904)

  **Call shape [`glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L29904):**

  ```lm2
  math\linear\cglm\glmc_quat_sub(input_p input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-97)

  Source: [quat.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L74) · [quat.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ede08e9a1d08d797).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L24476)

  **Call shape [`glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L24476):**

  ```lm2
  math\linear\cglm\glmc_quatv(input_q input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-37)

  Source: [quat.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L34) · [quat.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2364eb0bea04e09d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24404)

  **Call shape [`glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24404):**

  ```lm2
  math\linear\cglm\glmc_versor_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [io.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-43)

  Source: [io.h:40](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L40) · [io.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_edfc0418b0fe7670).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L9264)

  creates NEW quaternion with individual axis components

  **Result:** quaternion

  **Call shape [`glms_quat`](../../docs/core_catalog/bindings/math.lm2#L9264):**

  ```lm2
  math\linear\cglm\glms_quat(input_angle input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-150)

  Source: [quat.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L139) · [quat.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8bbde799de9ef3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L10282)

  makes given quat to identity

  **Result:** identity quaternion

  **Call shape [`glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L10282):**

  ```lm2
  math\linear\cglm\glms_quat_(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82) · [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98) · [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118) · [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165) · [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178) · [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190) · [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205) · [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217) · [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231) · [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246) · [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261) · [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274) · [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287) · [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298) · [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310) · [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330) · [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-344) · [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-358) · [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-372) · [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-386) · [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403) · [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420) · [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438) · [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455) · [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472) · [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487) · [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502) · [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519) · [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534) · [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549) · [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563) · [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581) · [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595)

  Source: [quat.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L75) · [quat.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1bb7fe7d6f690ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L30107)

  **Call shape [`glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L30107):**

  ```lm2
  math\linear\cglm\glms_quat_add(input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-246)

  Source: [quat.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L246) · [quat.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef6d5a191f0760d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L30139)

  **Call shape [`glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L30139):**

  ```lm2
  math\linear\cglm\glms_quat_conjugate(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-217)

  Source: [quat.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L217) · [quat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_886848ba0dcd36bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L30130)

  **Call shape [`glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L30130):**

  ```lm2
  math\linear\cglm\glms_quat_dot(input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-205)

  Source: [quat.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L205) · [quat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2194da480cfece9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L30163)

  **Call shape [`glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L30163):**

  ```lm2
  math\linear\cglm\glms_quat_imaglen(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-287)

  Source: [quat.h:287](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L287) · [quat.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_321055e187cd32af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L30212)

  **Call shape [`glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L30212):**

  ```lm2
  math\linear\cglm\glms_quat_imagn(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-274)

  Source: [quat.h:274](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L274) · [quat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8ed1c3180df3a7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L30144)

  **Call shape [`glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L30144):**

  ```lm2
  math\linear\cglm\glms_quat_inv(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-231)

  Source: [quat.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L231) · [quat.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1da69383a1faec1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L30113)

  **Call shape [`glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L30113):**

  ```lm2
  math\linear\cglm\glms_quat_mul(input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-330)

  Source: [quat.h:330](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L330) · [quat.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1dfb4bea85271b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L30168)

  **Call shape [`glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L30168):**

  ```lm2
  math\linear\cglm\glms_quat_norm(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-178)

  Source: [quat.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L178) · [quat.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a9d8bddc013282b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L30149)

  **Call shape [`glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L30149):**

  ```lm2
  math\linear\cglm\glms_quat_normalize(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-190)

  Source: [quat.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L190) · [quat.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62d00984a0a2f64f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L30119)

  **Call shape [`glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L30119):**

  ```lm2
  math\linear\cglm\glms_quat_sub(input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-261)

  Source: [quat.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L261) · [quat.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15cf092a9349e356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14981)

  creates NEW quaternion with axis vector

  **Result:** quaternion

  **Call shape [`glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14981):**

  ```lm2
  math\linear\cglm\glms_quatv(input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-133)

  Source: [quat.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L124) · [quat.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b47cf99c93a03516).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24744)

  **Call shape [`glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L24744):**

  ```lm2
  math\linear\cglm\glms_versor_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-91)

  Source: [io.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L91) · [io.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c8091135693e8b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L33784)

  Add two quaternions, dest = q + r

  **Call shape [`qf16_add`](../../docs/core_catalog/bindings/math.lm2#L33784):**

  ```lm2
  math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-25)

  Source: [fixquat.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L23) · [fixquat.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_7e5420bcffd72436).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)

- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L33809)

  Weighted average of two quaternions Think of it as q = w * q1 + (1 - w) * q2, but the internal algorithm considers attitudes.

  **Call shape [`qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L33809):**

  ```lm2
  math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-89)

  Source: [fixquat.c:87](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L87) · [fixquat.h:44](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2449dd299436a853).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_avg](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L46)

- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L33728)

  Conjugate of quaternion

  **Call shape [`qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L33728):**

  ```lm2
  math\linear\libfixmatrix\qf16_conj(input_dest input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-5)

  Source: [fixquat.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L4) · [fixquat.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_424ff4a7a943b459).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_conj](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L18)

- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33762)

  Divide quaternion by scalar

  **Call shape [`qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33762):**

  ```lm2
  math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-43)

  Source: [fixquat.c:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L42) · [fixquat.h:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0d7ed99fafeb573e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L30)

- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L34018)

  Dot product of two quaternions

  **Call shape [`qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L34018):**

  ```lm2
  math\linear\libfixmatrix\qf16_dot(input_q input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-51)

  Source: [fixquat.h:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L32) · [fixquat.h:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b8b10c164bbc214e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_dot](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)

- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L33835)

  **Call shape [`qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L33835):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58)

  Source: [fixquat.h:58](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_caf67d397fb6d1ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_from_v3d](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)

- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33792)

  Multiply two quaternions, dest = q * r.

  **Call shape [`qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33792):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-14)

  Source: [fixquat.c:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L13) · [fixquat.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8ec9bb6f01782916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_mul](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L21)

- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33770)

  Multiply quaternion by scalar

  **Call shape [`qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33770):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-34)

  Source: [fixquat.c:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L33) · [fixquat.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_7c4add17fbb1e0a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L27)

- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L34006)

  Quaternion norm

  **Call shape [`qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L34006):**

  ```lm2
  math\linear\libfixmatrix\qf16_norm(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-57)

  Source: [fixquat.c:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L56) · [fixquat.h:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_5ca2106055515a97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_norm](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L36)

- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L33735)

  Normalize quaternion

  **Call shape [`qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L33735):**

  ```lm2
  math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-63)

  Source: [fixquat.c:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L62) · [fixquat.h:38](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_ab3d6b934ae953d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_normalize](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L39)

- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L33749)

  Quaternion power (exponentation)

  **Call shape [`qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L33749):**

  ```lm2
  math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-69)

  Source: [fixquat.c:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L68) · [fixquat.h:41](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_f7e0c40787bdfe37).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_pow](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L42)

- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L33911)

  **Call shape [`qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L33911):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66)

  Source: [fixquat.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0080df7c5e529414).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_to_v3d](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)

- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L34527)

  **Call shape [`quat_conj`](../../docs/core_catalog/bindings/math.lm2#L34527):**

  ```lm2
  math\linear\linmath\quat_conj(input_r input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467)

  Source: [linmath.h:467](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_0c6ed2899402f2dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_conj](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)

- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L34540)

  **Call shape [`quat_mul`](../../docs/core_catalog/bindings/math.lm2#L34540):**

  ```lm2
  math\linear\linmath\quat_mul(input_r input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454)

  Source: [linmath.h:454](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_820f9701500fc647).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_mul](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)

- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L34621)

  **Call shape [`quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L34621):**

  ```lm2
  math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482)

  Source: [linmath.h:482](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2dbf83450b655fa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_mul_vec3](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)

<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `q`, `ori` | Rotation quaternion `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Three-component vectors: the vector being rotated, source/target directions, up direction, camera position, pivot or rotation axis. |
| `m`, `model` | A 4 × 4 transform. Rotation forms without a separate destination modify the supplied matrix. |
| `angle` | Rotation angle in radians. |
| `dest`, `r` | Resulting vector, quaternion or matrix of the appropriate type. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L30032)

  returns angle of quaternion

  **Call shape [`glm_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L30032):**

  ```lm2
  math\linear\cglm\quat_angle(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-420)

  Source: [quat.h:413](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L413) · [quat.h:420](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10e69ae1930261cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24594)

  axis of quaternion

  **Call shape [`glm_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24594):**

  ```lm2
  math\linear\cglm\quat_axis(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-437)

  Source: [quat.h:429](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L429) · [quat.h:437](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b1101405642b4ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L22649)

  creates look rotation quaternion

  **Call shape [`glm_quat_for`](../../docs/core_catalog/bindings/math.lm2#L22649):**

  ```lm2
  math\linear\cglm\quat_for(input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-819)

  Source: [quat.h:810](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L810) · [quat.h:819](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_585c336c1b7c3470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22571)

  creates look rotation quaternion using source and destination positions p suffix stands for position

  **Call shape [`glm_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22571):**

  ```lm2
  math\linear\cglm\quat_forp(input_from input_to input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-844)

  Source: [quat.h:833](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L833) · [quat.h:844](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_657527918721db07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22629)

  compute quaternion rotating vector A to vector B

  **Call shape [`glm_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22629):**

  ```lm2
  math\linear\cglm\quat_from_vecs(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-205)

  Source: [quat.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L196) · [quat.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ec9f48341c9cbba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L22837)

  creates view matrix using quaternion as camera orientation

  **Call shape [`glm_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22837):**

  ```lm2
  math\linear\cglm\quat_look(input_eye input_ori input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-801)

  Source: [quat.h:792](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L792) · [quat.h:801](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c53974077fff667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19089)

  rotate existing transform matrix using quaternion

  **Call shape [`glm_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19089):**

  ```lm2
  math\linear\cglm\quat_rotate(input_m input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-887)

  Source: [quat.h:878](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L878) · [quat.h:887](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd7705aee67b41d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19110)

  rotate existing transform matrix using quaternion at pivot point

  **Call shape [`glm_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19110):**

  ```lm2
  math\linear\cglm\quat_rotate_at(input_m input_q input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-902)

  Source: [quat.h:893](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L893) · [quat.h:902](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L902)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_466734ad535f41f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L19118)

  rotate NEW transform matrix using quaternion at pivot point

  **Call shape [`glm_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L19118):**

  ```lm2
  math\linear\cglm\quat_rotate_atm(input_m input_q input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-926)

  Source: [quat.h:912](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L912) · [quat.h:926](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L926)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9662f95e768749).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24634)

  rotate vector using using quaternion

  **Call shape [`glm_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24634):**

  ```lm2
  math\linear\cglm\quat_rotatev(input_q input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-859)

  Source: [quat.h:850](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L850) · [quat.h:859](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31cdce01698188c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L30011)

  **Call shape [`glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L30011):**

  ```lm2
  math\linear\cglm\glmc_quat_angle(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-127)

  Source: [quat.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L94) · [quat.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c23ae2ce134b9cf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24575)

  **Call shape [`glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L24575):**

  ```lm2
  math\linear\cglm\glmc_quat_axis(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-133)

  Source: [quat.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L98) · [quat.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_578cb843d346c7e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L22641)

  **Call shape [`glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L22641):**

  ```lm2
  math\linear\cglm\glmc_quat_for(input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-205)

  Source: [quat.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L146) · [quat.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_94f9f399fa7c423a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22562)

  **Call shape [`glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L22562):**

  ```lm2
  math\linear\cglm\glmc_quat_forp(input_from input_to input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-211)

  Source: [quat.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L150) · [quat.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1559d8899d2cbcc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22621)

  **Call shape [`glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L22621):**

  ```lm2
  math\linear\cglm\glmc_quat_from_vecs(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-49)

  Source: [quat.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L42) · [quat.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_780828be1cb63c52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22829)

  **Call shape [`glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22829):**

  ```lm2
  math\linear\cglm\glmc_quat_look(input_eye input_ori input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-199)

  Source: [quat.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L142) · [quat.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aa65687e03d5422).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19081)

  **Call shape [`glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19081):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate(input_m input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-223)

  Source: [quat.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L158) · [quat.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8baba662a421076b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19130)

  **Call shape [`glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19130):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_at(input_model input_q input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-229)

  Source: [quat.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L162) · [quat.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0907491eb2746e92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L19102)

  **Call shape [`glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L19102):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_atm(input_m input_q input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-235)

  Source: [quat.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L166) · [quat.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10d7f82c6a8b353a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24621)

  **Call shape [`glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24621):**

  ```lm2
  math\linear\cglm\glmc_quat_rotatev(input_from input_to input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-217)

  Source: [quat.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L154) · [quat.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dc8211c35554a622).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L30158)

  **Call shape [`glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L30158):**

  ```lm2
  math\linear\cglm\glms_quat_angle(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-298)

  Source: [quat.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L298) · [quat.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45f563228e041e6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L30207)

  **Call shape [`glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L30207):**

  ```lm2
  math\linear\cglm\glms_quat_axis(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-310)

  Source: [quat.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L310) · [quat.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a3c25b1519c09f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L27941)

  **Call shape [`glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L27941):**

  ```lm2
  math\linear\cglm\glms_quat_for(input_dir input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-502)

  Source: [quat.h:502](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L502) · [quat.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e368fc9a602f940).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L28132)

  **Call shape [`glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L28132):**

  ```lm2
  math\linear\cglm\glms_quat_forp(input_from input_to input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-519)

  Source: [quat.h:519](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L519) · [quat.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_024d500f3fdf7e04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L27764)

  **Call shape [`glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L27764):**

  ```lm2
  math\linear\cglm\glms_quat_from_vecs(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-165)

  Source: [quat.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L165) · [quat.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_256cb9dc76601d00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L23493)

  **Call shape [`glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L23493):**

  ```lm2
  math\linear\cglm\glms_quat_look(input_eye input_ori)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-487)

  Source: [quat.h:487](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L487) · [quat.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fded54886c77ad0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L20036)

  **Call shape [`glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L20036):**

  ```lm2
  math\linear\cglm\glms_quat_rotate(input_m input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-549)

  Source: [quat.h:549](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L549) · [quat.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f5b9d876a89cf2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L20052)

  **Call shape [`glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L20052):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_at(input_m input_q input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-563)

  Source: [quat.h:563](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L563) · [quat.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c769f98810201a91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L24769)

  **Call shape [`glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L24769):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_atm(input_q input_pivot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-581)

  Source: [quat.h:581](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L581) · [quat.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d42269d3fd81992).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24780)

  **Call shape [`glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L24780):**

  ```lm2
  math\linear\cglm\glms_quat_rotatev(input_q input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-534)

  Source: [quat.h:534](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L534) · [quat.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_908c6d132529def6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L33823)

  Unit quaternion from axis and angle. Axis should have unit length and angle in radians.

  **Call shape [`qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L33823):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-112)

  Source: [fixquat.h:48](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L48) · [fixquat.h:50](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_46412928403c9f3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_from_axis_angle](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)

- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L33925)

  Rotate vector using quaternion

  **Call shape [`qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L33925):**

  ```lm2
  math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixquat.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-142)

  Source: [fixquat.h:55](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L55) · [fixquat.h:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_adf80ad7aeb7cb19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_rotate](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)

- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L34505)

  **Call shape [`quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L34505):**

  ```lm2
  math\linear\linmath\quat_rotate(input_r input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474)

  Source: [linmath.h:474](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ddda6f6d81b91bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_rotate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)

<a id="family-construction"></a>
### Construction and representation

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w` | Quaternion components: vector part `x, y, z`, real part `w`. |
| `q`, `src`, `dest` | Source quaternion and copy destination; `identity` writes the identity quaternion. |
| `count` | Number of quaternions in the array for `identity_array`. |

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29988)

  copy quaternion to another one

  **Call shape [`glm_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29988):**

  ```lm2
  math\linear\cglm\quat_copy(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-192)

  Source: [quat.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L184) · [quat.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5871231e110cde7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L30069)

  makes given quat to identity

  **Call shape [`glm_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L30069):**

  ```lm2
  math\linear\cglm\quat_identity(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-101)

  Source: [quat.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L94) · [quat.h:101](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17358ef8cfa21d14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24564)

  make given quaternion array's each element identity quaternion

  **Call shape [`glm_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24564):**

  ```lm2
  math\linear\cglm\quat_identity_array(input_q input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-116)

  Source: [quat.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L106) · [quat.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7fab8163e303aa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L24463)

  inits quaternion with raw values

  **Call shape [`glm_quat_init`](../../docs/core_catalog/bindings/math.lm2#L24463):**

  ```lm2
  math\linear\cglm\quat_init(input_q input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-136)

  Source: [quat.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L125) · [quat.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c30aded8ecd0e27a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13952)

  Create quaternion from pointer

  **Call shape [`glm_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13952):**

  ```lm2
  math\linear\cglm\quat_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-944)

  Source: [quat.h:936](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L936) · [quat.h:944](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55a1cd74b3cf1c10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29962)

  **Call shape [`glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L29962):**

  ```lm2
  math\linear\cglm\glmc_quat_copy(input_q input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-43)

  Source: [quat.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L38) · [quat.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6f07ab51703caed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L30058)

  **Call shape [`glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L30058):**

  ```lm2
  math\linear\cglm\glmc_quat_identity(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-13)

  Source: [quat.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L18) · [quat.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40dfe408a41be291).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24557)

  **Call shape [`glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24557):**

  ```lm2
  math\linear\cglm\glmc_quat_identity_array(input_q input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-19)

  Source: [quat.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L22) · [quat.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4719f70e81633690).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L24453)

  **Call shape [`glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L24453):**

  ```lm2
  math\linear\cglm\glmc_quat_init(input_q input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-25)

  Source: [quat.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L26) · [quat.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2dc97e5497c0afca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13945)

  **Call shape [`glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13945):**

  ```lm2
  math\linear\cglm\glmc_quat_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-241)

  Source: [quat.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L170) · [quat.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dc85711a5405cb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L25002)

  **Call shape [`glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L25002):**

  ```lm2
  math\linear\cglm\glms_quat_identity()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-82)

  Source: [quat.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_197ffcbf357d855a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24757)

  **Call shape [`glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L24757):**

  ```lm2
  math\linear\cglm\glms_quat_identity_array(input_q input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-98)

  Source: [quat.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L98) · [quat.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_401b4032e2dfb0ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L10238)

  **Call shape [`glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L10238):**

  ```lm2
  math\linear\cglm\glms_quat_init(input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-118)

  Source: [quat.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L118) · [quat.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccee383e4a9bed80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L9182)

  **Call shape [`glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L9182):**

  ```lm2
  math\linear\cglm\glms_quat_make(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-595)

  Source: [quat.h:595](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L595) · [quat.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4e118fccd6a7ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L34847)

  **Call shape [`quat_identity`](../../docs/core_catalog/bindings/math.lm2#L34847):**

  ```lm2
  math\linear\linmath\quat_identity(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449)

  Source: [linmath.h:449](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8bcc1fee37f014fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_identity](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)

<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `q`, `r` | The two quaternions being interpolated. |
| `t` | Interpolation parameter: 0 selects the first quaternion, 1 the second. |
| `dest` | Interpolation destination; `glms_*` returns it by value. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24666)

  interpolates between two quaternions using linear interpolation (LERP)

  **Call shape [`glm_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24666):**

  ```lm2
  math\linear\cglm\quat_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-659)

  Source: [quat.h:648](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L648) · [quat.h:659](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fde879c02479b968).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24675)

  interpolates between two quaternions using linear interpolation (LERP)

  **Call shape [`glm_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24675):**

  ```lm2
  math\linear\cglm\quat_lerpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-674)

  Source: [quat.h:663](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L663) · [quat.h:674](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L674)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4a32d13c23b79a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24685)

  interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)

  **Call shape [`glm_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24685):**

  ```lm2
  math\linear\cglm\quat_nlerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-690)

  Source: [quat.h:678](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L678) · [quat.h:690](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc1041796f792580).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24694)

  interpolates between two quaternions using spherical linear interpolation (SLERP)

  **Call shape [`glm_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24694):**

  ```lm2
  math\linear\cglm\quat_slerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-712)

  Source: [quat.h:701](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L701) · [quat.h:712](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c311331999ed46f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24703)

  interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path

  **Call shape [`glm_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24703):**

  ```lm2
  math\linear\cglm\quat_slerp_longest(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=en#line-757)

  Source: [quat.h:746](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L746) · [quat.h:757](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L757)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cd2cdfb547532ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24649)

  **Call shape [`glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24649):**

  ```lm2
  math\linear\cglm\glmc_quat_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-169)

  Source: [quat.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L122) · [quat.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa0ec3ebea31c458).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24657)

  **Call shape [`glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24657):**

  ```lm2
  math\linear\cglm\glmc_quat_lerpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-175)

  Source: [quat.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L126) · [quat.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d350a94e75f00742).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24717)

  **Call shape [`glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24717):**

  ```lm2
  math\linear\cglm\glmc_quat_nlerp(input_q input_r input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-181)

  Source: [quat.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L130) · [quat.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9463e80fb690d993).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24725)

  **Call shape [`glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24725):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp(input_q input_r input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-187)

  Source: [quat.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L134) · [quat.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2e414bb6d13c8ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24733)

  **Call shape [`glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24733):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp_longest(input_q input_r input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=en#line-193)

  Source: [quat.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L138) · [quat.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4be63a38e6e90f44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24794)

  **Call shape [`glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L24794):**

  ```lm2
  math\linear\cglm\glms_quat_lerp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-403)

  Source: [quat.h:403](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L403) · [quat.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71b3229d8e8a0452).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24802)

  **Call shape [`glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24802):**

  ```lm2
  math\linear\cglm\glms_quat_lerpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-420)

  Source: [quat.h:420](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L420) · [quat.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2261fd39ba081ea4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24812)

  **Call shape [`glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L24812):**

  ```lm2
  math\linear\cglm\glms_quat_nlerp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-438)

  Source: [quat.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L438) · [quat.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8d76681b9dcc9ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24820)

  **Call shape [`glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L24820):**

  ```lm2
  math\linear\cglm\glms_quat_slerp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-455)

  Source: [quat.h:455](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L455) · [quat.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc561607a833b8f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24828)

  **Call shape [`glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L24828):**

  ```lm2
  math\linear\cglm\glms_quat_slerp_longest(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=en#line-472)

  Source: [quat.h:472](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L472) · [quat.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7732a902f407a53b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
