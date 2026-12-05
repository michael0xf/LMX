# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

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

- `math\linear\glm_euler_xyz_quat` — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- `math\linear\glm_euler_xyz_quat_lh` — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- `math\linear\glm_euler_xyz_quat_rh` — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- `math\linear\glm_euler_xzy_quat` — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- `math\linear\glm_euler_xzy_quat_lh` — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- `math\linear\glm_euler_xzy_quat_rh` — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- `math\linear\glm_euler_yxz_quat` — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- `math\linear\glm_euler_yxz_quat_lh` — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- `math\linear\glm_euler_yxz_quat_rh` — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- `math\linear\glm_euler_yzx_quat` — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- `math\linear\glm_euler_yzx_quat_lh` — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- `math\linear\glm_euler_yzx_quat_rh` — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- `math\linear\glm_euler_zxy_quat` — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- `math\linear\glm_euler_zxy_quat_lh` — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- `math\linear\glm_euler_zxy_quat_rh` — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- `math\linear\glm_euler_zyx_quat` — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- `math\linear\glm_euler_zyx_quat_lh` — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- `math\linear\glm_euler_zyx_quat_rh` — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- `math\linear\glm_mat3_quat` — convert mat3 to quaternion
- `math\linear\glm_mat4_quat` — convert mat4's rotation part to quaternion
- `math\linear\glm_quat_mat3` — convert quaternion to mat3
- `math\linear\glm_quat_mat3t` — convert quaternion to mat3 (transposed)
- `math\linear\glm_quat_mat4` — convert quaternion to mat4
- `math\linear\glm_quat_mat4t` — convert quaternion to mat4 (transposed)
- `math\linear\glmc_euler_xyz_quat`
- `math\linear\glmc_euler_xzy_quat`
- `math\linear\glmc_euler_yxz_quat`
- `math\linear\glmc_euler_yzx_quat`
- `math\linear\glmc_euler_zxy_quat`
- `math\linear\glmc_euler_zyx_quat`
- `math\linear\glmc_mat3_quat`
- `math\linear\glmc_mat4_quat`
- `math\linear\glmc_quat_mat3`
- `math\linear\glmc_quat_mat3t`
- `math\linear\glmc_quat_mat4`
- `math\linear\glmc_quat_mat4t`
- `math\linear\glms_euler_xyz_quat` — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- `math\linear\glms_euler_xyz_quat_lh` — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- `math\linear\glms_euler_xyz_quat_rh` — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- `math\linear\glms_euler_xzy_quat` — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- `math\linear\glms_euler_xzy_quat_lh` — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- `math\linear\glms_euler_xzy_quat_rh` — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- `math\linear\glms_euler_yxz_quat` — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- `math\linear\glms_euler_yxz_quat_lh` — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- `math\linear\glms_euler_yxz_quat_rh` — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- `math\linear\glms_euler_yzx_quat` — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- `math\linear\glms_euler_yzx_quat_lh` — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- `math\linear\glms_euler_yzx_quat_rh` — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- `math\linear\glms_euler_zxy_quat` — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- `math\linear\glms_euler_zxy_quat_lh` — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- `math\linear\glms_euler_zxy_quat_rh` — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- `math\linear\glms_euler_zyx_quat` — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- `math\linear\glms_euler_zyx_quat_lh` — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- `math\linear\glms_euler_zyx_quat_rh` — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- `math\linear\glms_mat3_quat`
- `math\linear\glms_mat4_quat`
- `math\linear\glms_quat_mat3`
- `math\linear\glms_quat_mat3t`
- `math\linear\glms_quat_mat4`
- `math\linear\glms_quat_mat4t`
- `math\linear\mat4x4_from_quat`
- `math\linear\mat4x4o_mul_quat`
- `math\linear\qf16_to_matrix`
- `math\linear\quat_from_mat4x4`


<a id="family-arithmetic"></a>
### Arithmetic

- `math\linear\glm_quat` — creates NEW quaternion with individual axis components
- `math\linear\glm_quat_add` — add (componentwise) two quaternions and store result in dest
- `math\linear\glm_quat_conjugate`
- `math\linear\glm_quat_dot` — dot product of two quaternion
- `math\linear\glm_quat_imag` — returns imaginary part of quaternion
- `math\linear\glm_quat_imaglen` — returns length of imaginary part of quaternion
- `math\linear\glm_quat_imagn` — returns normalized imaginary part of quaternion
- `math\linear\glm_quat_inv` — inverse of non-zero quaternion
- `math\linear\glm_quat_mul` — multiplies two quaternion and stores result in dest this is also called Hamilton Product
- `math\linear\glm_quat_norm` — returns norm (magnitude) of quaternion
- `math\linear\glm_quat_normalize`
- `math\linear\glm_quat_normalize_to` — normalize quaternion and store result in dest
- `math\linear\glm_quat_real` — returns real part of quaternion
- `math\linear\glm_quat_sub` — subtract (componentwise) two quaternions and store result in dest
- `math\linear\glm_quatv` — creates NEW quaternion with axis vector
- `math\linear\glm_versor_print`
- `math\linear\glmc_quat`
- `math\linear\glmc_quat_add`
- `math\linear\glmc_quat_conjugate`
- `math\linear\glmc_quat_dot`
- `math\linear\glmc_quat_imag`
- `math\linear\glmc_quat_imaglen`
- `math\linear\glmc_quat_imagn`
- `math\linear\glmc_quat_inv`
- `math\linear\glmc_quat_mul`
- `math\linear\glmc_quat_norm`
- `math\linear\glmc_quat_normalize`
- `math\linear\glmc_quat_normalize_to`
- `math\linear\glmc_quat_real`
- `math\linear\glmc_quat_sub`
- `math\linear\glmc_quatv`
- `math\linear\glmc_versor_print`
- `math\linear\glms_quat` — creates NEW quaternion with individual axis components
- `math\linear\glms_quat_`
- `math\linear\glms_quat_add`
- `math\linear\glms_quat_conjugate`
- `math\linear\glms_quat_dot`
- `math\linear\glms_quat_imaglen`
- `math\linear\glms_quat_imagn`
- `math\linear\glms_quat_inv`
- `math\linear\glms_quat_mul`
- `math\linear\glms_quat_norm`
- `math\linear\glms_quat_normalize`
- `math\linear\glms_quat_sub`
- `math\linear\glms_quatv` — creates NEW quaternion with axis vector
- `math\linear\glms_versor_print`
- `math\linear\qf16_add`
- `math\linear\qf16_avg`
- `math\linear\qf16_conj`
- `math\linear\qf16_div_s`
- `math\linear\qf16_dot`
- `math\linear\qf16_from_v3d`
- `math\linear\qf16_mul`
- `math\linear\qf16_mul_s`
- `math\linear\qf16_norm`
- `math\linear\qf16_normalize`
- `math\linear\qf16_pow`
- `math\linear\qf16_to_v3d`
- `math\linear\quat_conj`
- `math\linear\quat_mul`
- `math\linear\quat_mul_vec3`


<a id="family-rotation"></a>
### Rotation

- `math\linear\glm_quat_angle` — returns angle of quaternion
- `math\linear\glm_quat_axis`
- `math\linear\glm_quat_for` — creates look rotation quaternion
- `math\linear\glm_quat_forp` — creates look rotation quaternion using source and destination positions p suffix stands for position
- `math\linear\glm_quat_from_vecs` — compute quaternion rotating vector A to vector B
- `math\linear\glm_quat_look` — creates view matrix using quaternion as camera orientation
- `math\linear\glm_quat_rotate` — rotate existing transform matrix using quaternion
- `math\linear\glm_quat_rotate_at` — rotate existing transform matrix using quaternion at pivot point
- `math\linear\glm_quat_rotate_atm` — rotate NEW transform matrix using quaternion at pivot point
- `math\linear\glm_quat_rotatev` — rotate vector using using quaternion
- `math\linear\glmc_quat_angle`
- `math\linear\glmc_quat_axis`
- `math\linear\glmc_quat_for`
- `math\linear\glmc_quat_forp`
- `math\linear\glmc_quat_from_vecs`
- `math\linear\glmc_quat_look`
- `math\linear\glmc_quat_rotate`
- `math\linear\glmc_quat_rotate_at`
- `math\linear\glmc_quat_rotate_atm`
- `math\linear\glmc_quat_rotatev`
- `math\linear\glms_quat_angle`
- `math\linear\glms_quat_axis`
- `math\linear\glms_quat_for`
- `math\linear\glms_quat_forp`
- `math\linear\glms_quat_from_vecs`
- `math\linear\glms_quat_look`
- `math\linear\glms_quat_rotate`
- `math\linear\glms_quat_rotate_at`
- `math\linear\glms_quat_rotate_atm`
- `math\linear\glms_quat_rotatev`
- `math\linear\qf16_from_axis_angle`
- `math\linear\qf16_rotate`
- `math\linear\quat_rotate`


<a id="family-construction"></a>
### Construction and representation

- `math\linear\glm_quat_copy` — copy quaternion to another one
- `math\linear\glm_quat_identity` — makes given quat to identity
- `math\linear\glm_quat_identity_array` — make given quaternion array's each element identity quaternion
- `math\linear\glm_quat_init` — inits quaternion with raw values
- `math\linear\glm_quat_make` — Create quaternion from pointer
- `math\linear\glmc_quat_copy`
- `math\linear\glmc_quat_identity`
- `math\linear\glmc_quat_identity_array`
- `math\linear\glmc_quat_init`
- `math\linear\glmc_quat_make`
- `math\linear\glms_quat_identity`
- `math\linear\glms_quat_identity_array`
- `math\linear\glms_quat_init`
- `math\linear\glms_quat_make`
- `math\linear\quat_identity`


<a id="family-interpolate"></a>
### Interpolation

- `math\linear\glm_quat_lerp` — interpolates between two quaternions using linear interpolation (LERP)
- `math\linear\glm_quat_lerpc` — interpolates between two quaternions using linear interpolation (LERP)
- `math\linear\glm_quat_nlerp` — interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)
- `math\linear\glm_quat_slerp` — interpolates between two quaternions using spherical linear interpolation (SLERP)
- `math\linear\glm_quat_slerp_longest` — interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path
- `math\linear\glmc_quat_lerp`
- `math\linear\glmc_quat_lerpc`
- `math\linear\glmc_quat_nlerp`
- `math\linear\glmc_quat_slerp`
- `math\linear\glmc_quat_slerp_longest`
- `math\linear\glms_quat_lerp`
- `math\linear\glms_quat_lerpc`
- `math\linear\glms_quat_nlerp`
- `math\linear\glms_quat_slerp`
- `math\linear\glms_quat_slerp_longest`


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
