# Translation, rotation and scale

Translation, rotation and scale — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Translation, rotation and scaling build or modify a transformation matrix. Operations ending in `_to` write to a separate destination. When composing transformations, multiplication order determines the point's final position.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-transforms"></a>
## Translation, rotation and scale

Affine transformations and their translation, rotation and scale components.


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `m` | Source 4 × 4 transform. |
| `t`, `r`, `s` | Decomposition outputs: translation, rotation and scale; `s` holds three scale factors. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L47809) — decompose affine transform.
- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L47810) — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L47811)
- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L47919)
- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L47920)
- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L47921)
- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L48662) — decompose affine transform.
- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L48663) — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L48664)


<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for `rotate2d`). Rotation forms without a separate destination modify it in place. |
| `angle`, `rad`, `angles` | An angle or three Euler angles in radians. |
| `axis`, `pivot` | Three-component rotation axis and pivot. |
| `ord` | Euler axis order for the operation that accepts an explicit order. |
| `dest` | Destination matrix; `glms_*` returns it by value. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L47846) — build rotation matrix from euler angles
- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L47847) — extract euler angles (in radians) using xyz order
- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L47848) — build rotation matrix from euler angles
- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L47849)
- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L47850) — build rotation matrix from euler angles
- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L47854) — build rotation matrix from euler angles
- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L47858) — build rotation matrix from euler angles
- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L47862) — build rotation matrix from euler angles
- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L47866) — build rotation matrix from euler angles
- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L47870) — build rotation matrix from euler angles
- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L49869) — rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0)
- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L49870) — rotate existing 2d transform matrix around Z axis by angle and store result in same matrix
- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49871) — creates NEW rotation matrix by angle around Z axis
- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L49872) — rotate existing 2d transform matrix around Z axis by angle and store result in dest
- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49873) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49874) — creates NEW rotation matrix by angle and axis at given point
- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L49875) — creates NEW rotation matrix by angle and axis
- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L49876) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L49877) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L49878) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L49879) — rotate existing transform matrix around given axis by angle
- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L49880) — rotate existing transform matrix by angle
- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L49881) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L49882) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L49883) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L49884) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L49907) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L49908) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L47953)
- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L47954)
- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L47955)
- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L47956)
- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L47958)
- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L47960)
- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L47962)
- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L47964)
- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L47966)
- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L48367)
- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L48368)
- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L48369)
- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L48370)
- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L48371)
- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L48372)
- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L48373)
- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L48374)
- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L48375)
- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L48376)
- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L48377)
- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L48378)
- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L48379)
- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L48380)
- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L48381)
- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L48396)
- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L48397)
- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L48666) — extract euler angles (in radians) using xyz order
- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L48667) — build rotation matrix from euler angles
- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L48668) — build rotation matrix from euler angles
- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L48672) — build rotation matrix from euler angles
- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L48676) — build rotation matrix from euler angles
- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L48680) — build rotation matrix from euler angles
- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L48684) — build rotation matrix from euler angles
- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L48688) — build rotation matrix from euler angles
- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L49099) — rotate existing transform matrix around given axis by angle
- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L49100) — rotate existing 2d transform matrix around given axis by angle
- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49101) — Create a 2D rotation matrix from an angle.
- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L49102) — rotate existing 2d transform matrix around given axis by angle
- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49103) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49104) — creates NEW rotation matrix by angle and axis at given point
- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L49105) — creates NEW rotation matrix by angle and axis
- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L49106) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L49107) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L49108) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L49109) — rotate existing transform matrix around given axis by angle
- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L49110) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L49111) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L49112) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L49113) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L49126) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L49127) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)


<a id="family-composition"></a>
### Composing and inverting transforms

| Arguments | Meaning and use |
| --- | --- |
| `m1`, `m2` | 4 × 4 transforms multiplied in the order `m1 × m2`. |
| `dest` | Destination matrix; `glms_*` returns a structure by value. |
| `mat`, `m` | Matrix to invert in place. Fast rigid-transform forms expect rotation and translation. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L49381) — inverse orthonormal rotation + translation matrix (ridig-body)
- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L49675) — this is similar to glm_mat4_mul but specialized to affine transform
- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L49676) — this is similar to glm_mat4_mul but specialized to affine transform
- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L47979)
- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L48214)
- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L48215)
- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L48702) — inverse orthonormal rotation + translation matrix (ridig-body)
- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L48945) — this is similar to glms_mat4_mul but specialized to affine transform
- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L48946) — this is similar to glm_mat4_mul but specialized to affine transform


<a id="family-scaling"></a>
### Scaling

| Arguments | Meaning and use |
| --- | --- |
| `m` | Transform matrix; `scale` modifies it in place and `scale_make` constructs a scale matrix. |
| `v`, `s` | `v` specifies per-axis scaling (two or three components); `s` applies one scale to all axes. |
| `dest` | Separate destination in `_to` forms; `glms_*` returns the matrix by value. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L49885) — scales existing transform matrix by v vector and stores result in same matrix
- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L49886) — scales existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L49887) — creates NEW 2d scale matrix by v vector
- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L49888) — scale existing 2d transform matrix by v vector and store result in dest
- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L49889) — applies uniform scale to existing 2d transform matrix v = [s, s] and stores result in same matrix
- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L49890) — creates NEW scale matrix by v vector
- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L49891) — scale existing transform matrix by v vector and store result in dest
- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L49892) — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L49893) — scale existing 2d transform matrix by v vector
- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L49894) — applies uniform scale to existing 2d transform matrix v = [s, s]
- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L49930) — returns true if matrix is uniform scaled.
- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L48382)
- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L48383)
- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L48384)
- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L48385)
- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L48386)
- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L48387)
- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L48388)
- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L48389)
- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L48414)
- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L49114) — scales existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L49115) — scales existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L49116) — creates NEW 2d scale matrix by v vector
- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L49117) — Apply uniform scaling to a 2D transform matrix and return the result.
- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L49118) — creates NEW scale matrix by v vector
- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L49119) — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L49141) — returns true if matrix is uniform scaled.


<a id="family-translation"></a>
### Translation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for 2D forms), extended with translation or filled by `_make`. |
| `v`, `x`, `y`, `z` | Translation vector or its component along the selected axis. |
| `dest`, `to` | Separate destination. Forms without one modify `m`; `glms_*` returns a matrix by value. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L49911) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L49912) — translate existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49913) — creates NEW translate 2d transform matrix by v vector
- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L49914) — translate existing 2d transform matrix by v vector and store result in dest
- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L49915) — translate existing 2d transform matrix by x factor
- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L49916) — translate existing 2d transform matrix by y factor
- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L49917) — creates NEW translate transform matrix by v vector
- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L49918) — translate existing transform matrix by v vector and store result in dest
- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L49919) — translate existing transform matrix by x factor
- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L49920) — translate existing transform matrix by y factor
- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L49921) — translate existing transform matrix by z factor
- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L49922) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L49923) — translate existing transform matrix by v vector and store result in same matrix
- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L49924) — translate existing transform matrix by x factor
- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L49925) — translate existing transform matrix by y factor
- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L49926) — translate existing transform matrix by v vector and store result in dest
- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L49927) — translate existing transform matrix by x factor
- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L49928) — translate existing transform matrix by y factor
- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L49929) — translate existing transform matrix by z factor
- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L48398)
- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L48399)
- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L48400)
- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L48401)
- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L48402)
- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L48403)
- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L48404)
- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L48405)
- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L48406)
- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L48407)
- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L48408)
- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L48409)
- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L48410)
- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L48411)
- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L48412)
- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L48413)
- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L49128) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L49129) — translate existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49130) — creates NEW translate 2d transform matrix by v vector
- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L49131) — translate existing 2d transform matrix by x factor
- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L49132) — translate existing 2d transform matrix by y factor
- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L49133) — creates NEW translate transform matrix by v vector
- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L49134) — translate existing transform matrix by x factor
- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L49135) — translate existing transform matrix by y factor
- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L49136) — translate existing transform matrix by z factor
- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L49137) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L49138) — translate existing transform matrix by x factor
- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L49139) — translate existing transform matrix by y factor
- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L49140) — translate existing transform matrix by z factor


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
