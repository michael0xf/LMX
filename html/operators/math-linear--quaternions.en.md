# Quaternions

Quaternions — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_linmath.lm3) | [Catalog](../../docs/core_catalog/catalog/base_linmath.lmx) |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Catalog](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

<a id="purpose-quaternions"></a>
## Quaternions

Rotation representation, quaternion composition and interpolation.

- [`math\linear\glm_euler_xyz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L388) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\glm_euler_xyz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L389) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\glm_euler_xyz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L390) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\glm_euler_xzy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L392) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\glm_euler_xzy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L393) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\glm_euler_xzy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L394) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\glm_euler_yxz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L396) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\glm_euler_yxz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L397) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\glm_euler_yxz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L398) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\glm_euler_yzx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L400) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\glm_euler_yzx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L401) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\glm_euler_yzx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L402) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\glm_euler_zxy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L404) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\glm_euler_zxy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L405) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\glm_euler_zxy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L406) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\glm_euler_zyx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L408) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\glm_euler_zyx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L409) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\glm_euler_zyx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L410) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\glm_mat3_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L624) — convert mat3 to quaternion
- [`math\linear\glm_mat4_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L684) — convert mat4's rotation part to quaternion
- [`math\linear\glm_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L857) — creates NEW quaternion with individual axis components
- [`math\linear\glm_quat_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L858) — add (componentwise) two quaternions and store result in dest
- [`math\linear\glm_quat_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L859) — returns angle of quaternion
- [`math\linear\glm_quat_axis`](../../docs/core_catalog/catalog/extras_cglm.lmx#L860)
- [`math\linear\glm_quat_conjugate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L861)
- [`math\linear\glm_quat_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L862) — copy quaternion to another one
- [`math\linear\glm_quat_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L863) — dot product of two quaternion
- [`math\linear\glm_quat_for`](../../docs/core_catalog/catalog/extras_cglm.lmx#L864) — creates look rotation quaternion
- [`math\linear\glm_quat_forp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L865) — creates look rotation quaternion using source and destination positions p suffix stands for position
- [`math\linear\glm_quat_from_vecs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L866) — compute quaternion rotating vector A to vector B
- [`math\linear\glm_quat_identity`](../../docs/core_catalog/catalog/extras_cglm.lmx#L867) — makes given quat to identity
- [`math\linear\glm_quat_identity_array`](../../docs/core_catalog/catalog/extras_cglm.lmx#L868) — make given quaternion array's each element identity quaternion
- [`math\linear\glm_quat_imag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L869) — returns imaginary part of quaternion
- [`math\linear\glm_quat_imaglen`](../../docs/core_catalog/catalog/extras_cglm.lmx#L870) — returns length of imaginary part of quaternion
- [`math\linear\glm_quat_imagn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L871) — returns normalized imaginary part of quaternion
- [`math\linear\glm_quat_init`](../../docs/core_catalog/catalog/extras_cglm.lmx#L872) — inits quaternion with raw values
- [`math\linear\glm_quat_inv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L873) — inverse of non-zero quaternion
- [`math\linear\glm_quat_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L874) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\glm_quat_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L875) — interpolates between two quaternions using linear interpolation (LERP)
- [`math\linear\glm_quat_look`](../../docs/core_catalog/catalog/extras_cglm.lmx#L876) — creates view matrix using quaternion as camera orientation
- [`math\linear\glm_quat_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L877) — Create quaternion from pointer
- [`math\linear\glm_quat_mat3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L878) — convert quaternion to mat3
- [`math\linear\glm_quat_mat3t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L879) — convert quaternion to mat3 (transposed)
- [`math\linear\glm_quat_mat4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L880) — convert quaternion to mat4
- [`math\linear\glm_quat_mat4t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L881) — convert quaternion to mat4 (transposed)
- [`math\linear\glm_quat_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L882) — multiplies two quaternion and stores result in dest this is also called Hamilton Product
- [`math\linear\glm_quat_nlerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L886) — interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP)
- [`math\linear\glm_quat_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L887) — returns norm (magnitude) of quaternion
- [`math\linear\glm_quat_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L888)
- [`math\linear\glm_quat_normalize_to`](../../docs/core_catalog/catalog/extras_cglm.lmx#L889) — normalize quaternion and store result in dest
- [`math\linear\glm_quat_real`](../../docs/core_catalog/catalog/extras_cglm.lmx#L890) — returns real part of quaternion
- [`math\linear\glm_quat_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L891) — rotate existing transform matrix using quaternion
- [`math\linear\glm_quat_rotate_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L892) — rotate existing transform matrix using quaternion at pivot point
- [`math\linear\glm_quat_rotate_atm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L893) — rotate NEW transform matrix using quaternion at pivot point
- [`math\linear\glm_quat_rotatev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L894) — rotate vector using using quaternion
- [`math\linear\glm_quat_slerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L895) — interpolates between two quaternions using spherical linear interpolation (SLERP)
- [`math\linear\glm_quat_slerp_longest`](../../docs/core_catalog/catalog/extras_cglm.lmx#L896) — interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path
- [`math\linear\glm_quat_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L897) — subtract (componentwise) two quaternions and store result in dest
- [`math\linear\glm_quatv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L898) — creates NEW quaternion with axis vector
- [`math\linear\glm_versor_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1223)
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1295)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1297)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1299)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1301)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1303)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1305)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1486)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1527)
- [`math\linear\glmc_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1666)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1667)
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1668)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1669)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1670)
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1671)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1672)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1673)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1674)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1675)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1676)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1677)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1678)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1679)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1680)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1681)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1682)
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1683)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1684)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1685)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1686)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1687)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1688)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1689)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1690)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1691)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1692)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1693)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1694)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1695)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1696)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1697)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1698)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1699)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1700)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1701)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1702)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1703)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1704)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1997)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2076) — creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2077) — creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw)
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2078) — creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw)
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2080) — creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2081) — creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch)
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2082) — creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch)
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2084) — creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2085) — creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw)
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2086) — creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw)
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2088) — creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2089) — creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll)
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2090) — creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll)
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2092) — creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2093) — creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch)
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2094) — creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch)
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2096) — creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2097) — creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll)
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2098) — creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll)
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2294)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2336)
- [`math\linear\glms_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2478) — creates NEW quaternion with individual axis components
- [`math\linear\glms_quat_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2480)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2481)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2482)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2483)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2484)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2485)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2486)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2487)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2488)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2489)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2490)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2491)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2492)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2493)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2494)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2495)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2496)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2497)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2498)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2499)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2500)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2501)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2502)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2503)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2504)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2505)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2506)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2507)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2508)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2509)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2510)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2511)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2512)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2513)
- [`math\linear\glms_quatv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2514) — creates NEW quaternion with axis vector
- [`math\linear\glms_versor_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2803)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/catalog/base_linmath.lmx#L54)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/catalog/base_linmath.lmx#L76)
- [`math\linear\qf16_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L65)
- [`math\linear\qf16_avg`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L66)
- [`math\linear\qf16_conj`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L67)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L68)
- [`math\linear\qf16_dot`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L69)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L70)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L71)
- [`math\linear\qf16_mul`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L72)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L73)
- [`math\linear\qf16_norm`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L74)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L75)
- [`math\linear\qf16_pow`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L76)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L77)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L78)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L79)
- [`math\linear\quat_conj`](../../docs/core_catalog/catalog/base_linmath.lmx#L77)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/catalog/base_linmath.lmx#L78)
- [`math\linear\quat_identity`](../../docs/core_catalog/catalog/base_linmath.lmx#L79)
- [`math\linear\quat_mul`](../../docs/core_catalog/catalog/base_linmath.lmx#L80)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/catalog/base_linmath.lmx#L81)
- [`math\linear\quat_rotate`](../../docs/core_catalog/catalog/base_linmath.lmx#L82)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
