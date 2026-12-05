# Translation, rotation and scale

Translation, rotation and scale — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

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

- `math\linear\glm_decompose` — decompose affine transform.
- `math\linear\glm_decompose_rs` — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- `math\linear\glm_decompose_scalev`
- `math\linear\glmc_decompose`
- `math\linear\glmc_decompose_rs`
- `math\linear\glmc_decompose_scalev`
- `math\linear\glms_decompose` — decompose affine transform.
- `math\linear\glms_decompose_rs` — decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here
- `math\linear\glms_decompose_scalev`


<a id="family-rotation"></a>
### Rotation

- `math\linear\glm_euler` — build rotation matrix from euler angles
- `math\linear\glm_euler_angles` — extract euler angles (in radians) using xyz order
- `math\linear\glm_euler_by_order` — build rotation matrix from euler angles
- `math\linear\glm_euler_order`
- `math\linear\glm_euler_xyz` — build rotation matrix from euler angles
- `math\linear\glm_euler_xzy` — build rotation matrix from euler angles
- `math\linear\glm_euler_yxz` — build rotation matrix from euler angles
- `math\linear\glm_euler_yzx` — build rotation matrix from euler angles
- `math\linear\glm_euler_zxy` — build rotation matrix from euler angles
- `math\linear\glm_euler_zyx` — build rotation matrix from euler angles
- `math\linear\glm_rotate` — rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0)
- `math\linear\glm_rotate2d` — rotate existing 2d transform matrix around Z axis by angle and store result in same matrix
- `math\linear\glm_rotate2d_make` — creates NEW rotation matrix by angle around Z axis
- `math\linear\glm_rotate2d_to` — rotate existing 2d transform matrix around Z axis by angle and store result in dest
- `math\linear\glm_rotate_at` — rotate existing transform around given axis by angle at given pivot point (rotation center)
- `math\linear\glm_rotate_atm` — creates NEW rotation matrix by angle and axis at given point
- `math\linear\glm_rotate_make` — creates NEW rotation matrix by angle and axis
- `math\linear\glm_rotate_x` — rotate existing transform matrix around X axis by angle and store result in dest
- `math\linear\glm_rotate_y` — rotate existing transform matrix around Y axis by angle and store result in dest
- `math\linear\glm_rotate_z` — rotate existing transform matrix around Z axis by angle and store result in dest
- `math\linear\glm_rotated` — rotate existing transform matrix around given axis by angle
- `math\linear\glm_rotated2d` — rotate existing transform matrix by angle
- `math\linear\glm_rotated_at` — rotate existing transform around given axis by angle at given pivot point (rotation center)
- `math\linear\glm_rotated_x` — rotate existing transform matrix around X axis by angle and store result in dest
- `math\linear\glm_rotated_y` — rotate existing transform matrix around Y axis by angle and store result in dest
- `math\linear\glm_rotated_z` — rotate existing transform matrix around Z axis by angle and store result in dest
- `math\linear\glm_spin` — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- `math\linear\glm_spinned` — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- `math\linear\glmc_euler`
- `math\linear\glmc_euler_angles`
- `math\linear\glmc_euler_by_order`
- `math\linear\glmc_euler_xyz`
- `math\linear\glmc_euler_xzy`
- `math\linear\glmc_euler_yxz`
- `math\linear\glmc_euler_yzx`
- `math\linear\glmc_euler_zxy`
- `math\linear\glmc_euler_zyx`
- `math\linear\glmc_rotate`
- `math\linear\glmc_rotate2d`
- `math\linear\glmc_rotate2d_make`
- `math\linear\glmc_rotate2d_to`
- `math\linear\glmc_rotate_at`
- `math\linear\glmc_rotate_atm`
- `math\linear\glmc_rotate_make`
- `math\linear\glmc_rotate_x`
- `math\linear\glmc_rotate_y`
- `math\linear\glmc_rotate_z`
- `math\linear\glmc_rotated`
- `math\linear\glmc_rotated_at`
- `math\linear\glmc_rotated_x`
- `math\linear\glmc_rotated_y`
- `math\linear\glmc_rotated_z`
- `math\linear\glmc_spin`
- `math\linear\glmc_spinned`
- `math\linear\glms_euler_angles` — extract euler angles (in radians) using xyz order
- `math\linear\glms_euler_by_order` — build rotation matrix from euler angles
- `math\linear\glms_euler_xyz` — build rotation matrix from euler angles
- `math\linear\glms_euler_xzy` — build rotation matrix from euler angles
- `math\linear\glms_euler_yxz` — build rotation matrix from euler angles
- `math\linear\glms_euler_yzx` — build rotation matrix from euler angles
- `math\linear\glms_euler_zxy` — build rotation matrix from euler angles
- `math\linear\glms_euler_zyx` — build rotation matrix from euler angles
- `math\linear\glms_rotate` — rotate existing transform matrix around given axis by angle
- `math\linear\glms_rotate2d` — rotate existing 2d transform matrix around given axis by angle
- `math\linear\glms_rotate2d_make` — Create a 2D rotation matrix from an angle.
- `math\linear\glms_rotate2d_to` — rotate existing 2d transform matrix around given axis by angle
- `math\linear\glms_rotate_at` — rotate existing transform around given axis by angle at given pivot point (rotation center)
- `math\linear\glms_rotate_atm` — creates NEW rotation matrix by angle and axis at given point
- `math\linear\glms_rotate_make` — creates NEW rotation matrix by angle and axis
- `math\linear\glms_rotate_x` — rotate existing transform matrix around X axis by angle and store result in dest
- `math\linear\glms_rotate_y` — rotate existing transform matrix around Y axis by angle and store result in dest
- `math\linear\glms_rotate_z` — rotate existing transform matrix around Z axis by angle and store result in dest
- `math\linear\glms_rotated` — rotate existing transform matrix around given axis by angle
- `math\linear\glms_rotated_at` — rotate existing transform around given axis by angle at given pivot point (rotation center)
- `math\linear\glms_rotated_x` — rotate existing transform matrix around X axis by angle and store result in dest
- `math\linear\glms_rotated_y` — rotate existing transform matrix around Y axis by angle and store result in dest
- `math\linear\glms_rotated_z` — rotate existing transform matrix around Z axis by angle and store result in dest
- `math\linear\glms_spin` — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)
- `math\linear\glms_spinned` — rotate existing transform matrix around given axis by angle around self (doesn't affected by position)


<a id="family-composition"></a>
### Composing and inverting transforms

- `math\linear\glm_inv_tr` — inverse orthonormal rotation + translation matrix (ridig-body)
- `math\linear\glm_mul` — this is similar to glm_mat4_mul but specialized to affine transform
- `math\linear\glm_mul_rot` — this is similar to glm_mat4_mul but specialized to affine transform
- `math\linear\glmc_inv_tr`
- `math\linear\glmc_mul`
- `math\linear\glmc_mul_rot`
- `math\linear\glms_inv_tr` — inverse orthonormal rotation + translation matrix (ridig-body)
- `math\linear\glms_mul` — this is similar to glms_mat4_mul but specialized to affine transform
- `math\linear\glms_mul_rot` — this is similar to glm_mat4_mul but specialized to affine transform


<a id="family-scaling"></a>
### Scaling

- `math\linear\glm_scale` — scales existing transform matrix by v vector and stores result in same matrix
- `math\linear\glm_scale2d` — scales existing 2d transform matrix by v vector and stores result in same matrix
- `math\linear\glm_scale2d_make` — creates NEW 2d scale matrix by v vector
- `math\linear\glm_scale2d_to` — scale existing 2d transform matrix by v vector and store result in dest
- `math\linear\glm_scale2d_uni` — applies uniform scale to existing 2d transform matrix v = [s, s] and stores result in same matrix
- `math\linear\glm_scale_make` — creates NEW scale matrix by v vector
- `math\linear\glm_scale_to` — scale existing transform matrix by v vector and store result in dest
- `math\linear\glm_scale_uni` — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- `math\linear\glm_scaled2d` — scale existing 2d transform matrix by v vector
- `math\linear\glm_scaled2d_uni` — applies uniform scale to existing 2d transform matrix v = [s, s]
- `math\linear\glm_uniscaled` — returns true if matrix is uniform scaled.
- `math\linear\glmc_scale`
- `math\linear\glmc_scale2d`
- `math\linear\glmc_scale2d_make`
- `math\linear\glmc_scale2d_to`
- `math\linear\glmc_scale2d_uni`
- `math\linear\glmc_scale_make`
- `math\linear\glmc_scale_to`
- `math\linear\glmc_scale_uni`
- `math\linear\glmc_uniscaled`
- `math\linear\glms_scale` — scales existing transform matrix by v vector and stores result in same matrix
- `math\linear\glms_scale2d` — scales existing 2d transform matrix by v vector and stores result in same matrix
- `math\linear\glms_scale2d_make` — creates NEW 2d scale matrix by v vector
- `math\linear\glms_scale2d_uni` — Apply uniform scaling to a 2D transform matrix and return the result.
- `math\linear\glms_scale_make` — creates NEW scale matrix by v vector
- `math\linear\glms_scale_uni` — applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix
- `math\linear\glms_uniscaled` — returns true if matrix is uniform scaled.


<a id="family-translation"></a>
### Translation

- `math\linear\glm_translate` — translate existing transform matrix by v vector and stores result in same matrix
- `math\linear\glm_translate2d` — translate existing 2d transform matrix by v vector and stores result in same matrix
- `math\linear\glm_translate2d_make` — creates NEW translate 2d transform matrix by v vector
- `math\linear\glm_translate2d_to` — translate existing 2d transform matrix by v vector and store result in dest
- `math\linear\glm_translate2d_x` — translate existing 2d transform matrix by x factor
- `math\linear\glm_translate2d_y` — translate existing 2d transform matrix by y factor
- `math\linear\glm_translate_make` — creates NEW translate transform matrix by v vector
- `math\linear\glm_translate_to` — translate existing transform matrix by v vector and store result in dest
- `math\linear\glm_translate_x` — translate existing transform matrix by x factor
- `math\linear\glm_translate_y` — translate existing transform matrix by y factor
- `math\linear\glm_translate_z` — translate existing transform matrix by z factor
- `math\linear\glm_translated` — translate existing transform matrix by v vector and stores result in same matrix
- `math\linear\glm_translated2d` — translate existing transform matrix by v vector and store result in same matrix
- `math\linear\glm_translated2d_x` — translate existing transform matrix by x factor
- `math\linear\glm_translated2d_y` — translate existing transform matrix by y factor
- `math\linear\glm_translated_to` — translate existing transform matrix by v vector and store result in dest
- `math\linear\glm_translated_x` — translate existing transform matrix by x factor
- `math\linear\glm_translated_y` — translate existing transform matrix by y factor
- `math\linear\glm_translated_z` — translate existing transform matrix by z factor
- `math\linear\glmc_translate`
- `math\linear\glmc_translate2d`
- `math\linear\glmc_translate2d_make`
- `math\linear\glmc_translate2d_to`
- `math\linear\glmc_translate2d_x`
- `math\linear\glmc_translate2d_y`
- `math\linear\glmc_translate_make`
- `math\linear\glmc_translate_to`
- `math\linear\glmc_translate_x`
- `math\linear\glmc_translate_y`
- `math\linear\glmc_translate_z`
- `math\linear\glmc_translated`
- `math\linear\glmc_translated_to`
- `math\linear\glmc_translated_x`
- `math\linear\glmc_translated_y`
- `math\linear\glmc_translated_z`
- `math\linear\glms_translate` — translate existing transform matrix by v vector and stores result in same matrix
- `math\linear\glms_translate2d` — translate existing 2d transform matrix by v vector and stores result in same matrix
- `math\linear\glms_translate2d_make` — creates NEW translate 2d transform matrix by v vector
- `math\linear\glms_translate2d_x` — translate existing 2d transform matrix by x factor
- `math\linear\glms_translate2d_y` — translate existing 2d transform matrix by y factor
- `math\linear\glms_translate_make` — creates NEW translate transform matrix by v vector
- `math\linear\glms_translate_x` — translate existing transform matrix by x factor
- `math\linear\glms_translate_y` — translate existing transform matrix by y factor
- `math\linear\glms_translate_z` — translate existing transform matrix by z factor
- `math\linear\glms_translated` — translate existing transform matrix by v vector and stores result in same matrix
- `math\linear\glms_translated_x` — translate existing transform matrix by x factor
- `math\linear\glms_translated_y` — translate existing transform matrix by y factor
- `math\linear\glms_translated_z` — translate existing transform matrix by z factor


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
