# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A quaternion represents a rotation, and multiplication composes rotations. Factor order determines transformation order. cglm stores `versor` components as `(x, y, z, w)`; interpolation operations have their own normalization requirements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L40889) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L39944) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L16656) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16661) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16666) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L16676) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16681) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16686) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L16696) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16701) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16706) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L16716) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16721) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16726) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L16736) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16741) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16746) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L16756) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16761) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16766) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17992) — convert mat3 to quaternion
- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18002) — convert mat4's rotation part to quaternion
- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L19449) — convert quaternion to mat3
- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L19454) — convert quaternion to mat3 (transposed)
- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L19459) — convert quaternion to mat4
- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L19464) — convert quaternion to mat4 (transposed)
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L16781)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L16791)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L16801)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L16811)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L16821)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L16831)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17972)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L17982)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L19394)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L19399)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L19404)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L19409)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L16513) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16518) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16523) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L16533) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16538) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16543) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L16553) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16558) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16563) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L16573) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16578) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16583) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L16593) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16598) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16603) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L16613) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16618) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16623) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17623)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L17648)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L19298)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L19303)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L19308)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L19313)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L41147)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L41170)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L40312)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L41236)


<a id="family-arithmetic"></a>
### Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `p`, `q`, `r` | cglm/linmath quaternions use `[x, y, z, w]`; `qf16` stores Q16.16 fields `a, b, c, d`, with real part `a`. In linmath `quat_conj`/`quat_mul`, `r` is the result; in `quat_mul_vec3`, it is an output vec3. |
| `dest` | Destination; `glms_*` returns it by value. Normalization without a separate destination modifies `q`. |
| `angle`, `axis`, `x`, `y`, `z` | The axis is a vector or three components; the rotation angle is in radians. |
| `s`, `power`, `weight` | Scale, exponent or averaging weight; in `qf16_*` these values are also Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L10900) — creates NEW quaternion with individual axis components
- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L18837) — add (componentwise) two quaternions and store result in dest
- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L19424)
- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L18810) — dot product of two quaternion
- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L19434) — returns imaginary part of quaternion
- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L19338) — returns length of imaginary part of quaternion
- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L19439) — returns normalized imaginary part of quaternion
- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L19444) — inverse of non-zero quaternion
- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L18842) — multiplies two quaternion and stores result in dest this is also called Hamilton Product
- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L19343) — returns norm (magnitude) of quaternion
- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L19348)
- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L19469) — normalize quaternion and store result in dest
- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L19353) — returns real part of quaternion
- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L18847) — subtract (componentwise) two quaternions and store result in dest
- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L11306) — creates NEW quaternion with axis vector
- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L13230)
- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L10895)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L18822)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L19369)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L18785)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L19379)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L19248)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L19384)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L19389)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L18827)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L19253)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L19258)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L19414)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L19263)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L18832)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L11301)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L13160)
- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8157) — creates NEW quaternion with individual axis components
- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L16934)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L18790)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L19278)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L18795)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L19283)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L19288)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L19293)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L18800)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L19318)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L19323)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L18805)
- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L9138) — creates NEW quaternion with axis vector
- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L13195)
- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L40324)
- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L40136)
- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L40302)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L40091)
- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L40375)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L40108)
- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L40329)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L40096)
- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L40364)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L40307)
- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L40079)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L40424)
- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L41348)
- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L41337)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L41360)


<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `q`, `ori` | Rotation quaternion `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Three-component vectors: the vector being rotated, source/target directions, up direction, camera position, pivot or rotation axis. |
| `m`, `model` | A 4 × 4 transform. Rotation forms without a separate destination modify the supplied matrix. |
| `angle` | Rotation angle in radians. |
| `dest`, `r` | Resulting vector, quaternion or matrix of the appropriate type. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L19328) — returns angle of quaternion
- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L19419)
- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L17012) — creates look rotation quaternion
- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L17483) — creates look rotation quaternion using source and destination positions p suffix stands for position
- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L16147) — compute quaternion rotating vector A to vector B
- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L17441) — creates view matrix using quaternion as camera orientation
- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18040) — rotate existing transform matrix using quaternion
- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18062) — rotate existing transform matrix using quaternion at pivot point
- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18067) — rotate NEW transform matrix using quaternion at pivot point
- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L19503) — rotate vector using using quaternion
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L19238)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L19364)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L17007)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L17478)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L15322)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L17436)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18035)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18744)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18052)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L17453)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L19268)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L19273)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L16995)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L17465)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L14678)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L17424)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18023)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18057)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L19480)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L19491)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L40050)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L40354)
- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L40961)


<a id="family-construction"></a>
### Construction and representation

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w` | Quaternion components: vector part `x, y, z`, real part `w`. |
| `q`, `src`, `dest` | Source quaternion and copy destination; `identity` writes the identity quaternion. |
| `count` | Number of quaternions in the array for `identity_array`. |

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L19429) — copy quaternion to another one
- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L19333) — makes given quat to identity
- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13832) — make given quaternion array's each element identity quaternion
- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L10919) — inits quaternion with raw values
- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13712) — Create quaternion from pointer
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L19374)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L19243)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13822)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L10914)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13647)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L13932)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13827)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L8734)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L21151)
- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L41225)


<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `q`, `r` | The two quaternions being interpolated. |
| `t` | Interpolation parameter: 0 selects the first quaternion, 1 the second. |
| `dest` | Interpolation destination; `glms_*` returns it by value. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L12508) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12513) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L12518) — interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)
- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L12523) — interpolates between two quaternions using spherical linear interpolation (SLERP)
- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L12528) — interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L12433)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12438)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L12690)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L12695)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L12700)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L12775)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12780)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L12785)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L12790)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L12795)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
