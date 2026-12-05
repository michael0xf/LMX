# Translation, rotation and scale

Translation, rotation and scale — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Translation, rotation and scaling build or modify a transformation matrix. Operations ending in `_to` write to a separate destination. When composing transformations, multiplication order determines the point's final position.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-transforms"></a>
## Translation, rotation and scale

Affine transformations and their translation, rotation and scale components.


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `m` | Source 4 × 4 transform. |
| `t`, `r`, `s` | Decomposition outputs: translation, rotation and scale; `s` holds three scale factors. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L18113) — decompose affine transform.
- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18079) — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18095)
- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18118)
- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18084)
- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18100)
- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L13331) — decompose affine transform.
- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L13344) — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L17578)


<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for `rotate2d`). Rotation forms without a separate destination modify it in place. |
| `angle`, `rad`, `angles` | An angle or three Euler angles in radians. |
| `axis`, `pivot` | Three-component rotation axis and pivot. |
| `ord` | Euler axis order for the operation that accepts an explicit order. |
| `dest` | Destination matrix; `glms_*` returns it by value. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L16646) — build rotation matrix from euler angles
- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17962) — extract euler angles (in radians) using xyz order
- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L16854) — build rotation matrix from euler angles
- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L14351)
- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L16651) — build rotation matrix from euler angles
- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L16671) — build rotation matrix from euler angles
- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L16691) — build rotation matrix from euler angles
- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L16711) — build rotation matrix from euler angles
- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L16731) — build rotation matrix from euler angles
- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L16751) — build rotation matrix from euler angles
- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L11116) — rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0)
- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L10113) — rotate existing 2d transform matrix around Z axis by angle and store result in same matrix
- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L10118) — creates NEW rotation matrix by angle around Z axis
- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L11168) — rotate existing 2d transform matrix around Z axis by angle and store result in dest
- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L12631) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L12636) — creates NEW rotation matrix by angle and axis at given point
- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L11121) — creates NEW rotation matrix by angle and axis
- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L11173) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L11178) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L11183) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L11126) — rotate existing transform matrix around given axis by angle
- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L10123) — rotate existing transform matrix by angle
- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L12641) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L11188) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L11193) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L11198) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L11131) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L11136) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L16771)
- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17967)
- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L16635)
- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L16776)
- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L16786)
- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L16796)
- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L16806)
- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L16816)
- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L16826)
- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L11071)
- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L10063)
- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L10068)
- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L11148)
- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L12606)
- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L12611)
- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L11076)
- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L11210)
- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L11215)
- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L11220)
- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L11081)
- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L12616)
- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L11153)
- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L11158)
- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L11163)
- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L11086)
- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L11091)
- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17583) — extract euler angles (in radians) using xyz order
- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L16842) — build rotation matrix from euler angles
- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L16508) — build rotation matrix from euler angles
- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L16528) — build rotation matrix from euler angles
- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L16548) — build rotation matrix from euler angles
- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L16568) — build rotation matrix from euler angles
- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L16588) — build rotation matrix from euler angles
- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L16608) — build rotation matrix from euler angles
- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L11096) — rotate existing transform matrix around given axis by angle
- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L10073) — rotate existing 2d transform matrix around given axis by angle
- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L8144) — Create a 2D rotation matrix from an angle.
- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L10078) — rotate existing 2d transform matrix around given axis by angle
- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L12621) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L11232) — creates NEW rotation matrix by angle and axis at given point
- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L9143) — creates NEW rotation matrix by angle and axis
- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L10083) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L10088) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L10093) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L11101) — rotate existing transform matrix around given axis by angle
- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L12626) — rotate existing transform around given axis by angle at given pivot point (rotation center)
- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L10098) — rotate existing transform matrix around X axis by angle and store result in dest
- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L10103) — rotate existing transform matrix around Y axis by angle and store result in dest
- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L10108) — rotate existing transform matrix around Z axis by angle and store result in dest
- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L11106) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L11111) — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)


<a id="family-composition"></a>
### Composing and inverting transforms

| Arguments | Meaning and use |
| --- | --- |
| `m1`, `m2` | 4 × 4 transforms multiplied in the order `m1 × m2`. |
| `dest` | Destination matrix; `glms_*` returns a structure by value. |
| `mat`, `m` | Matrix to invert in place. Fast rigid-transform forms expect rotation and translation. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L18566) — inverse orthonormal rotation + translation matrix (ridig-body)
- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L17946) — this is similar to glm_mat4_mul but specialized to affine transform
- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L17951) — this is similar to glm_mat4_mul but specialized to affine transform
- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L18481)
- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L17891)
- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L17896)
- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L17588) — inverse orthonormal rotation + translation matrix (ridig-body)
- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L17829) — this is similar to glms_mat4_mul but specialized to affine transform
- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L17834) — this is similar to glm_mat4_mul but specialized to affine transform


<a id="family-scaling"></a>
### Scaling

| Arguments | Meaning and use |
| --- | --- |
| `m` | Transform matrix; `scale` modifies it in place and `scale_make` constructs a scale matrix. |
| `v`, `s` | `v` specifies per-axis scaling (two or three components); `s` applies one scale to all axes. |
| `dest` | Separate destination in `_to` forms; `glms_*` returns the matrix by value. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L18254) — scales existing transform matrix by v vector and stores result in same matrix
- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L18259) — scales existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L18264) — creates NEW 2d scale matrix by v vector
- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L18441) — scale existing 2d transform matrix by v vector and store result in dest
- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10304) — applies uniform scale to existing 2d transform matrix v = [s, s] and stores result in same matrix
- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L18269) — creates NEW scale matrix by v vector
- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L18446) — scale existing transform matrix by v vector and store result in dest
- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L10309) — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L18274) — scale existing 2d transform matrix by v vector
- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10314) — applies uniform scale to existing 2d transform matrix v = [s, s]
- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L17773) — returns true if matrix is uniform scaled.
- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18129)
- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L18134)
- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L18139)
- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L18361)
- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10184)
- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18144)
- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18366)
- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L10189)
- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L17573)
- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L18219) — scales existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L18224) — scales existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L20063) — creates NEW 2d scale matrix by v vector
- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10244) — Apply uniform scaling to a 2D transform matrix and return the result.
- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L20068) — creates NEW scale matrix by v vector
- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L10249) — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L17678) — returns true if matrix is uniform scaled.


<a id="family-translation"></a>
### Translation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for 2D forms), extended with translation or filled by `_make`. |
| `v`, `x`, `y`, `z` | Translation vector or its component along the selected axis. |
| `dest`, `to` | Separate destination. Forms without one modify `m`; `glms_*` returns a matrix by value. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L18279) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L18284) — translate existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L18289) — creates NEW translate 2d transform matrix by v vector
- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L18451) — translate existing 2d transform matrix by v vector and store result in dest
- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L10376) — translate existing 2d transform matrix by x factor
- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L10422) — translate existing 2d transform matrix by y factor
- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L18294) — creates NEW translate transform matrix by v vector
- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L18456) — translate existing transform matrix by v vector and store result in dest
- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L10381) — translate existing transform matrix by x factor
- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L10427) — translate existing transform matrix by y factor
- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L10463) — translate existing transform matrix by z factor
- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L18299) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L18304) — translate existing transform matrix by v vector and store result in same matrix
- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L10386) — translate existing transform matrix by x factor
- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L10432) — translate existing transform matrix by y factor
- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L18461) — translate existing transform matrix by v vector and store result in dest
- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L10391) — translate existing transform matrix by x factor
- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L10437) — translate existing transform matrix by y factor
- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L10468) — translate existing transform matrix by z factor
- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18149)
- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L18154)
- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L18159)
- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L18371)
- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L10325)
- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L10330)
- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18164)
- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18376)
- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L10335)
- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L10340)
- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L10345)
- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18169)
- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18381)
- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L10356)
- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L10402)
- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L10448)
- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L18229) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L18234) — translate existing 2d transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L20073) — creates NEW translate 2d transform matrix by v vector
- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L10361) — translate existing 2d transform matrix by x factor
- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L10407) — translate existing 2d transform matrix by y factor
- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L20078) — creates NEW translate transform matrix by v vector
- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L10366) — translate existing transform matrix by x factor
- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L10412) — translate existing transform matrix by y factor
- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L10453) — translate existing transform matrix by z factor
- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L18239) — translate existing transform matrix by v vector and stores result in same matrix
- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L10371) — translate existing transform matrix by x factor
- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L10417) — translate existing transform matrix by y factor
- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L10458) — translate existing transform matrix by z factor


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
