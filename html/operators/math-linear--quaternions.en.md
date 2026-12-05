# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A quaternion represents a rotation, and multiplication composes rotations. Factor order determines transformation order. cglm stores `versor` components as `(x, y, z, w)`; interpolation operations have their own normalization requirements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_linmath.lm3) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\glm_euler_xyz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22006) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22019) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22032) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\glm_euler_xzy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22058) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22071) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22084) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\glm_euler_yxz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22110) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22123) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22136) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\glm_euler_yzx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22162) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22175) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22188) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\glm_euler_zxy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22214) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22227) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22240) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\glm_euler_zyx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22266) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22279) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22292) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\glm_mat3_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25005) — convert mat3 to quaternion
- [`math\linear\glm_mat4_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25533) — convert mat4's rotation part to quaternion
- [`math\linear\glm_quat_mat3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27971) — convert quaternion to mat3
- [`math\linear\glm_quat_mat3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27984) — convert quaternion to mat3 (transposed)
- [`math\linear\glm_quat_mat4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27997) — convert quaternion to mat4
- [`math\linear\glm_quat_mat4t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28010) — convert quaternion to mat4 (transposed)
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32819)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32845)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32871)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32897)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32923)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32949)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35404)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35933)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38116)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38129)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38142)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38155)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42475) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42487) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42499) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42523) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42535) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42547) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42571) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42583) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42595) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42619) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42631) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42643) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42667) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42679) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42691) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42715) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42727) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42739) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45234)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45723)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47833)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47845)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47857)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47869)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/base_linmath.lm3#L642)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/base_linmath.lm3#L962)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L970)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/base_linmath.lm3#L989)


<a id="family-arithmetic"></a>
### Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `p`, `q`, `r` | cglm/linmath quaternions use `[x, y, z, w]`; `qf16` stores Q16.16 fields `a, b, c, d`, with real part `a`. In linmath `quat_conj`/`quat_mul`, `r` is the result; in `quat_mul_vec3`, it is an output vec3. |
| `dest` | Destination; `glms_*` returns it by value. Normalization without a separate destination modifies `q`. |
| `angle`, `axis`, `x`, `y`, `z` | The axis is a vector or three components; the rotation angle is in radians. |
| `s`, `power`, `weight` | Scale, exponent or averaging weight; in `qf16_*` these values are also Q16.16. |

- [`math\linear\glm_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27685) — creates NEW quaternion with individual axis components
- [`math\linear\glm_quat_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27701) — add (componentwise) two quaternions and store result in dest
- [`math\linear\glm_quat_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27740)
- [`math\linear\glm_quat_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27766) — dot product of two quaternion
- [`math\linear\glm_quat_imag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27847) — returns imaginary part of quaternion
- [`math\linear\glm_quat_imaglen`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27860) — returns length of imaginary part of quaternion
- [`math\linear\glm_quat_imagn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27872) — returns normalized imaginary part of quaternion
- [`math\linear\glm_quat_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27901) — inverse of non-zero quaternion
- [`math\linear\glm_quat_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28023) — multiplies two quaternion and stores result in dest this is also called Hamilton Product
- [`math\linear\glm_quat_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28052) — returns norm (magnitude) of quaternion
- [`math\linear\glm_quat_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28064)
- [`math\linear\glm_quat_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28076) — normalize quaternion and store result in dest
- [`math\linear\glm_quat_real`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28089) — returns real part of quaternion
- [`math\linear\glm_quat_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28187) — subtract (componentwise) two quaternions and store result in dest
- [`math\linear\glm_quatv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28201) — creates NEW quaternion with axis vector
- [`math\linear\glm_versor_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32320)
- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37830)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37846)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37885)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37911)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37992)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38005)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38017)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38046)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38168)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38197)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38209)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38221)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38234)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38332)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38346)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42138)
- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47576) — creates NEW quaternion with individual axis components
- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47591)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47603)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47640)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47652)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47729)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47741)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47768)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47881)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47908)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47920)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48013)
- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48026) — creates NEW quaternion with axis vector
- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51709)
- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L792)
- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L806)
- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L821)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L834)
- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L848)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L875)
- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L889)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L903)
- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L917)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L929)
- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L942)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L983)
- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/base_linmath.lm3#L976)
- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/base_linmath.lm3#L1014)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/base_linmath.lm3#L1028)


<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `q`, `ori` | Rotation quaternion `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Three-component vectors: the vector being rotated, source/target directions, up direction, camera position, pivot or rotation axis. |
| `m`, `model` | A 4 × 4 transform. Rotation forms without a separate destination modify the supplied matrix. |
| `angle` | Rotation angle in radians. |
| `dest`, `r` | Resulting vector, quaternion or matrix of the appropriate type. |

- [`math\linear\glm_quat_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27715) — returns angle of quaternion
- [`math\linear\glm_quat_axis`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27727)
- [`math\linear\glm_quat_for`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27779) — creates look rotation quaternion
- [`math\linear\glm_quat_forp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27793) — creates look rotation quaternion using source and destination positions p suffix stands for position
- [`math\linear\glm_quat_from_vecs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27808) — compute quaternion rotating vector A to vector B
- [`math\linear\glm_quat_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27944) — creates view matrix using quaternion as camera orientation
- [`math\linear\glm_quat_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28101) — rotate existing transform matrix using quaternion
- [`math\linear\glm_quat_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28115) — rotate existing transform matrix using quaternion at pivot point
- [`math\linear\glm_quat_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28129) — rotate NEW transform matrix using quaternion at pivot point
- [`math\linear\glm_quat_rotatev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28143) — rotate vector using using quaternion
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37860)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37872)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37924)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37938)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37953)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38089)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38246)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38260)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38274)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38288)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47616)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47628)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47665)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47678)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47692)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47808)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47932)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47945)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47959)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47972)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L861)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L956)
- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/base_linmath.lm3#L1042)


<a id="family-construction"></a>
### Construction and representation

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w` | Quaternion components: vector part `x, y, z`, real part `w`. |
| `q`, `src`, `dest` | Source quaternion and copy destination; `identity` writes the identity quaternion. |
| `count` | Number of quaternions in the array for `identity_array`. |

- [`math\linear\glm_quat_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27753) — copy quaternion to another one
- [`math\linear\glm_quat_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27822) — makes given quat to identity
- [`math\linear\glm_quat_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27834) — make given quaternion array's each element identity quaternion
- [`math\linear\glm_quat_init`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27885) — inits quaternion with raw values
- [`math\linear\glm_quat_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27958) — Create quaternion from pointer
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37898)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37967)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37979)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38030)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38103)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47705)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47716)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47753)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47821)
- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/base_linmath.lm3#L1002)


<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `q`, `r` | The two quaternions being interpolated. |
| `t` | Interpolation parameter: 0 selects the first quaternion, 1 the second. |
| `dest` | Interpolation destination; `glms_*` returns it by value. |

- [`math\linear\glm_quat_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27914) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\glm_quat_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27929) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\glm_quat_nlerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28037) — interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)
- [`math\linear\glm_quat_slerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28157) — interpolates between two quaternions using spherical linear interpolation (SLERP)
- [`math\linear\glm_quat_slerp_longest`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28172) — interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38059)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38074)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38182)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38302)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38317)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47780)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47794)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47894)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47985)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47999)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
