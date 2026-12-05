# Translation, rotation and scale

Translation, rotation and scale — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Translation, rotation and scaling build or modify a transformation matrix. Operations ending in `_to` write to a separate destination. When composing transformations, multiplication order determines the point's final position.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-transforms"></a>
## Translation, rotation and scale

Affine transformations and their translation, rotation and scale components.


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `m` | Source 4 × 4 transform. |
| `t`, `r`, `s` | Decomposition outputs: translation, rotation and scale; `s` holds three scale factors. |

- [`math\linear\glm_decompose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21489) — decompose affine transform.
- [`math\linear\glm_decompose_rs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21504) — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- [`math\linear\glm_decompose_scalev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21518)
- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32724)
- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32739)
- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32753)
- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42384) — decompose affine transform.
- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42399) — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42413)


<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for `rotate2d`). Rotation forms without a separate destination modify it in place. |
| `angle`, `rad`, `angles` | An angle or three Euler angles in radians. |
| `axis`, `pivot` | Three-component rotation axis and pivot. |
| `ord` | Euler axis order for the operation that accepts an explicit order. |
| `dest` | Destination matrix; `glms_*` returns it by value. |

- [`math\linear\glm_euler`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21941) — build rotation matrix from euler angles
- [`math\linear\glm_euler_angles`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21954) — extract euler angles (in radians) using xyz order
- [`math\linear\glm_euler_by_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21967) — build rotation matrix from euler angles
- [`math\linear\glm_euler_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21981)
- [`math\linear\glm_euler_xyz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21993) — build rotation matrix from euler angles
- [`math\linear\glm_euler_xzy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22045) — build rotation matrix from euler angles
- [`math\linear\glm_euler_yxz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22097) — build rotation matrix from euler angles
- [`math\linear\glm_euler_yzx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22149) — build rotation matrix from euler angles
- [`math\linear\glm_euler_zxy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22201) — build rotation matrix from euler angles
- [`math\linear\glm_euler_zyx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22253) — build rotation matrix from euler angles
- [`math\linear\glm_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28275) — rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0)
- [`math\linear\glm_rotate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28289) — rotate existing 2d transform matrix around Z axis by angle and store result in same matrix
- [`math\linear\glm_rotate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28302) — creates NEW rotation matrix by angle around Z axis
- [`math\linear\glm_rotate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28315) — rotate existing 2d transform matrix around Z axis by angle and store result in dest
- [`math\linear\glm_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28329) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glm_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28344) — creates NEW rotation matrix by angle and axis at given point
- [`math\linear\glm_rotate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28359) — creates NEW rotation matrix by angle and axis
- [`math\linear\glm_rotate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28373) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glm_rotate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28387) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glm_rotate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28401) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glm_rotated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28415) — rotate existing transform matrix around given axis by angle
- [`math\linear\glm_rotated2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28429) — rotate existing transform matrix by angle
- [`math\linear\glm_rotated_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28442) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glm_rotated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28457) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glm_rotated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28471) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glm_rotated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28485) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glm_spin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28789) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glm_spinned`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28803) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32766)
- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32779)
- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32792)
- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32806)
- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32832)
- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32858)
- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32884)
- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32910)
- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32936)
- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38408)
- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38422)
- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38435)
- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38448)
- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38462)
- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38477)
- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38492)
- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38506)
- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38520)
- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38534)
- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38548)
- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38562)
- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38577)
- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38591)
- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38605)
- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38805)
- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38819)
- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42438) — extract euler angles (in radians) using xyz order
- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42450) — build rotation matrix from euler angles
- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42463) — build rotation matrix from euler angles
- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42511) — build rotation matrix from euler angles
- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42559) — build rotation matrix from euler angles
- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42607) — build rotation matrix from euler angles
- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42655) — build rotation matrix from euler angles
- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42703) — build rotation matrix from euler angles
- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48098) — rotate existing transform matrix around given axis by angle
- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48112) — rotate existing 2d transform matrix around given axis by angle
- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48125) — Create a 2D rotation matrix from an angle.
- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48137) — rotate existing 2d transform matrix around given axis by angle
- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48150) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48165) — creates NEW rotation matrix by angle and axis at given point
- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48179) — creates NEW rotation matrix by angle and axis
- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48192) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48205) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48218) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48231) — rotate existing transform matrix around given axis by angle
- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48245) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48260) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48273) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48286) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48453) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48467) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)


<a id="family-composition"></a>
### Composing and inverting transforms

| Arguments | Meaning and use |
| --- | --- |
| `m1`, `m2` | 4 × 4 transforms multiplied in the order `m1 × m2`. |
| `dest` | Destination matrix; `glms_*` returns a structure by value. |
| `mat`, `m` | Matrix to invert in place. Fast rigid-transform forms expect rotation and translation. |

- [`math\linear\glm_inv_tr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22505) — inverse orthonormal rotation + translation matrix (ridig-body)
- [`math\linear\glm_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25915) — this is similar to glm_mat4_mul but specialized to affine transform
- [`math\linear\glm_mul_rot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25929) — this is similar to glm_mat4_mul but specialized to affine transform
- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33120)
- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36289)
- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36303)
- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42903) — inverse orthonormal rotation + translation matrix (ridig-body)
- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46050) — this is similar to glms_mat4_mul but specialized to affine transform
- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46063) — this is similar to glm_mat4_mul but specialized to affine transform


<a id="family-scaling"></a>
### Scaling

| Arguments | Meaning and use |
| --- | --- |
| `m` | Transform matrix; `scale` modifies it in place and `scale_make` constructs a scale matrix. |
| `v`, `s` | `v` specifies per-axis scaling (two or three components); `s` applies one scale to all axes. |
| `dest` | Separate destination in `_to` forms; `glms_*` returns the matrix by value. |

- [`math\linear\glm_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28499) — scales existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glm_scale2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28512) — scales existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glm_scale2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28525) — creates NEW 2d scale matrix by v vector
- [`math\linear\glm_scale2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28538) — scale existing 2d transform matrix by v vector and store result in dest
- [`math\linear\glm_scale2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28552) — applies uniform scale to existing 2d transform matrix v = [s, s] and stores result in same matrix
- [`math\linear\glm_scale_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28565) — creates NEW scale matrix by v vector
- [`math\linear\glm_scale_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28578) — scale existing transform matrix by v vector and store result in dest
- [`math\linear\glm_scale_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28592) — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- [`math\linear\glm_scaled2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28605) — scale existing 2d transform matrix by v vector
- [`math\linear\glm_scaled2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28618) — applies uniform scale to existing 2d transform matrix v = [s, s]
- [`math\linear\glm_uniscaled`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29093) — returns true if matrix is uniform scaled.
- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38619)
- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38632)
- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38645)
- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38658)
- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38672)
- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38685)
- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38698)
- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38712)
- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39044)
- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48299) — scales existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48312) — scales existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48325) — creates NEW 2d scale matrix by v vector
- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48337) — Apply uniform scaling to a 2D transform matrix and return the result.
- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48350) — creates NEW scale matrix by v vector
- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48362) — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48648) — returns true if matrix is uniform scaled.


<a id="family-translation"></a>
### Translation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for 2D forms), extended with translation or filled by `_make`. |
| `v`, `x`, `y`, `z` | Translation vector or its component along the selected axis. |
| `dest`, `to` | Separate destination. Forms without one modify `m`; `glms_*` returns a matrix by value. |

- [`math\linear\glm_translate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28843) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glm_translate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28856) — translate existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glm_translate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28869) — creates NEW translate 2d transform matrix by v vector
- [`math\linear\glm_translate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28882) — translate existing 2d transform matrix by v vector and store result in dest
- [`math\linear\glm_translate2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28896) — translate existing 2d transform matrix by x factor
- [`math\linear\glm_translate2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28909) — translate existing 2d transform matrix by y factor
- [`math\linear\glm_translate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28922) — creates NEW translate transform matrix by v vector
- [`math\linear\glm_translate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28935) — translate existing transform matrix by v vector and store result in dest
- [`math\linear\glm_translate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28949) — translate existing transform matrix by x factor
- [`math\linear\glm_translate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28962) — translate existing transform matrix by y factor
- [`math\linear\glm_translate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28975) — translate existing transform matrix by z factor
- [`math\linear\glm_translated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28988) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glm_translated2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29001) — translate existing transform matrix by v vector and store result in same matrix
- [`math\linear\glm_translated2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29014) — translate existing transform matrix by x factor
- [`math\linear\glm_translated2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29027) — translate existing transform matrix by y factor
- [`math\linear\glm_translated_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29040) — translate existing transform matrix by v vector and store result in dest
- [`math\linear\glm_translated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29054) — translate existing transform matrix by x factor
- [`math\linear\glm_translated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29067) — translate existing transform matrix by y factor
- [`math\linear\glm_translated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29080) — translate existing transform matrix by z factor
- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38833)
- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38846)
- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38859)
- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38872)
- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38886)
- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38899)
- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38912)
- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38925)
- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38939)
- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38952)
- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38965)
- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38978)
- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38991)
- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39005)
- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39018)
- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39031)
- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48481) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48494) — translate existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48507) — creates NEW translate 2d transform matrix by v vector
- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48519) — translate existing 2d transform matrix by x factor
- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48532) — translate existing 2d transform matrix by y factor
- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48545) — creates NEW translate transform matrix by v vector
- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48557) — translate existing transform matrix by x factor
- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48570) — translate existing transform matrix by y factor
- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48583) — translate existing transform matrix by z factor
- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48596) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48609) — translate existing transform matrix by x factor
- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48622) — translate existing transform matrix by y factor
- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48635) — translate existing transform matrix by z factor


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
