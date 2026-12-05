# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A quaternion represents a rotation, and multiplication composes rotations. Factor order determines transformation order. cglm stores `versor` components as `(x, y, z, w)`; interpolation operations have their own normalization requirements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L46539) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L45488) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L47851) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47852) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47853) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L47855) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47856) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47857) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L47859) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47860) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47861) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L47863) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47864) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47865) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L47867) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47868) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47869) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L47871) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47872) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47873) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L49565) — convert mat3 to quaternion
- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L49605) — convert mat4's rotation part to quaternion
- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L49846) — convert quaternion to mat3
- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L49847) — convert quaternion to mat3 (transposed)
- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L49848) — convert quaternion to mat4
- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L49849) — convert quaternion to mat4 (transposed)
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L47957)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L47959)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L47961)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L47963)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L47965)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L47967)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L48147)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L48187)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L48346)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L48347)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L48348)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L48349)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L48669) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48670) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48671) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L48673) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48674) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48675) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L48677) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48678) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48679) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L48681) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48682) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48683) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L48685) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48686) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48687) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L48689) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48690) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48691) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L48880)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L48919)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L49079)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L49080)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L49081)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L49082)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L49636)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L49658)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L49821)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L49833)


<a id="family-arithmetic"></a>
### Arithmetic

| Arguments | Meaning and use |
| --- | --- |
| `p`, `q`, `r` | cglm/linmath quaternions use `[x, y, z, w]`; `qf16` stores Q16.16 fields `a, b, c, d`, with real part `a`. In linmath `quat_conj`/`quat_mul`, `r` is the result; in `quat_mul_vec3`, it is an output vec3. |
| `dest` | Destination; `glms_*` returns it by value. Normalization without a separate destination modifies `q`. |
| `angle`, `axis`, `x`, `y`, `z` | The axis is a vector or three components; the rotation angle is in radians. |
| `s`, `power`, `weight` | Scale, exponent or averaging weight; in `qf16_*` these values are also Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L49823) — creates NEW quaternion with individual axis components
- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L49824) — add (componentwise) two quaternions and store result in dest
- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49828)
- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L49830) — dot product of two quaternion
- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L49837) — returns imaginary part of quaternion
- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L49838) — returns length of imaginary part of quaternion
- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L49839) — returns normalized imaginary part of quaternion
- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L49841) — inverse of non-zero quaternion
- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L49850) — multiplies two quaternion and stores result in dest this is also called Hamilton Product
- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L49853) — returns norm (magnitude) of quaternion
- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L49854)
- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L49855) — normalize quaternion and store result in dest
- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L49856) — returns real part of quaternion
- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L49863) — subtract (componentwise) two quaternions and store result in dest
- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L49864) — creates NEW quaternion with axis vector
- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L50197)
- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L48325)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L48326)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L48329)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L48331)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L48337)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L48338)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L48339)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L48341)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L48350)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L48352)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L48353)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L48354)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L48355)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L48362)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L48363)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L48643)
- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L49059) — creates NEW quaternion with individual axis components
- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L49060)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L49061)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49064)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L49065)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L49071)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L49072)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L49074)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L49083)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L49085)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L49086)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L49093)
- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L49094) — creates NEW quaternion with axis vector
- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L49377)
- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L49808)
- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L49809)
- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L49810)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L49811)
- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L49812)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L49814)
- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L49815)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L49816)
- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L49817)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L49818)
- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L49819)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L49822)
- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L49827)
- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L47737)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L49851)


<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `q`, `ori` | Rotation quaternion `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Three-component vectors: the vector being rotated, source/target directions, up direction, camera position, pivot or rotation axis. |
| `m`, `model` | A 4 × 4 transform. Rotation forms without a separate destination modify the supplied matrix. |
| `angle` | Rotation angle in radians. |
| `dest`, `r` | Resulting vector, quaternion or matrix of the appropriate type. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L49825) — returns angle of quaternion
- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L49826)
- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L49831) — creates look rotation quaternion
- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L49832) — creates look rotation quaternion using source and destination positions p suffix stands for position
- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L49834) — compute quaternion rotating vector A to vector B
- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L49844) — creates view matrix using quaternion as camera orientation
- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L49857) — rotate existing transform matrix using quaternion
- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49858) — rotate existing transform matrix using quaternion at pivot point
- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49859) — rotate NEW transform matrix using quaternion at pivot point
- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L49860) — rotate vector using using quaternion
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L48327)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L48328)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L48332)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L48333)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L48334)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L48344)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L48356)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L48357)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L48358)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L48359)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L49062)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L49063)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L49066)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L49067)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L49068)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L49077)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L49087)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49088)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49089)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L49090)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L49813)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L49820)
- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L47739)


<a id="family-construction"></a>
### Construction and representation

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w` | Quaternion components: vector part `x, y, z`, real part `w`. |
| `q`, `src`, `dest` | Source quaternion and copy destination; `identity` writes the identity quaternion. |
| `count` | Number of quaternions in the array for `identity_array`. |

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L49829) — copy quaternion to another one
- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L49835) — makes given quat to identity
- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49836) — make given quaternion array's each element identity quaternion
- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L49840) — inits quaternion with raw values
- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L49845) — Create quaternion from pointer
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L48330)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L48335)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48336)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L48340)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L48345)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L49069)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49070)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L49073)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L49078)
- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L47736)


<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `q`, `r` | The two quaternions being interpolated. |
| `t` | Interpolation parameter: 0 selects the first quaternion, 1 the second. |
| `dest` | Interpolation destination; `glms_*` returns it by value. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L49842) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L49843) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L49852) — interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)
- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L49861) — interpolates between two quaternions using spherical linear interpolation (SLERP)
- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L49862) — interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L48342)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L48343)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L48351)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L48360)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L48361)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L49075)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L49076)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L49084)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L49091)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L49092)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
