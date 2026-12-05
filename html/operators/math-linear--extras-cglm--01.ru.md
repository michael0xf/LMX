# cglm — cglm/aabb2d.h … cglm/call/clipspace/persp_lh_no.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/aabb2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_aabb2d_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L216) | check if two AABB intersects `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb2d_aabb ( vec2 aabb [ 2 ] , vec2 other [ 2 ] )` |
| [`math\linear\glm_aabb2d_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L204) | computes center point of AABB `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_center ( vec2 aabb [ 2 ] , vec2 dest )` |
| [`math\linear\glm_aabb2d_circle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L231) | check if AABB intersects with a circle `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb2d_circle ( vec2 aabb [ 2 ] , vec3 c )` |
| [`math\linear\glm_aabb2d_contains`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L265) | check if AABB contains other AABB `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb2d_contains ( vec2 aabb [ 2 ] , vec2 other [ 2 ] )` |
| [`math\linear\glm_aabb2d_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L38) | copy all members of \[aabb\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_copy ( vec2 aabb [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glm_aabb2d_crop`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L108) | crops a bounding aabb with another one. `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_crop ( vec2 aabb [ 2 ] , vec2 cropAabb [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glm_aabb2d_crop_until`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L130) | crops a bounding aabb with another one. `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_crop_until ( vec2 aabb [ 2 ] , vec2 cropAabb [ 2 ] , vec2 clampAabb [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glm_aabb2d_diag`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L169) | distance between of min and max `static inline __attribute ( ( always_inline ) ) float glm_aabb2d_diag ( vec2 aabb [ 2 ] )` |
| [`math\linear\glm_aabb2d_invalidate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L145) | invalidate AABB min and max values `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_invalidate ( vec2 aabb [ 2 ] )` |
| [`math\linear\glm_aabb2d_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L157) | check if AABB is valid or not `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb2d_isvalid ( vec2 aabb [ 2 ] )` |
| [`math\linear\glm_aabb2d_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L87) | merges two AABB bounding aabb and creates new one `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_merge ( vec2 aabb1 [ 2 ] , vec2 aabb2 [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glm_aabb2d_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L252) | check if point is inside of AABB `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb2d_point ( vec2 aabb [ 2 ] , vec2 point )` |
| [`math\linear\glm_aabb2d_radius`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L192) | radius of sphere which surrounds AABB `static inline __attribute ( ( always_inline ) ) float glm_aabb2d_radius ( vec2 aabb [ 2 ] )` |
| [`math\linear\glm_aabb2d_sizev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L181) | `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_sizev ( vec2 aabb [ 2 ] , vec2 dest )` |
| [`math\linear\glm_aabb2d_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L52) | apply transform to Axis-Aligned Bounding aabb `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_transform ( vec2 aabb [ 2 ] , mat3 m , vec2 dest [ 2 ] )` |
| [`math\linear\glm_aabb2d_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/aabb2d.h#L25) | make \[aabb\] zero `static inline __attribute ( ( always_inline ) ) void glm_aabb2d_zero ( vec2 aabb [ 2 ] )` |

#### `cglm/affine-mat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_inv_tr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-mat.h#L167) | inverse orthonormal rotation + translation matrix (ridig-body) `static inline __attribute ( ( always_inline ) ) void glm_inv_tr ( mat4 mat )` |
| [`math\linear\glm_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-mat.h#L56) | this is similar to glm\_mat4\_mul but specialized to affine transform `static inline __attribute ( ( always_inline ) ) void glm_mul ( mat4 m1 , mat4 m2 , mat4 dest )` |
| [`math\linear\glm_mul_rot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-mat.h#L116) | this is similar to glm\_mat4\_mul but specialized to affine transform `static inline __attribute ( ( always_inline ) ) void glm_mul_rot ( mat4 m1 , mat4 m2 , mat4 dest )` |

#### `cglm/affine-post.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_rotated`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L201) | rotate existing transform matrix around given axis by angle `static inline __attribute ( ( always_inline ) ) void glm_rotated ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glm_rotated_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L220) | rotate existing transform around given axis by angle at given pivot point (rotation center) `static inline __attribute ( ( always_inline ) ) void glm_rotated_at ( mat4 m , vec3 pivot , float angle , vec3 axis )` |
| [`math\linear\glm_rotated_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L121) | rotate existing transform matrix around X axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotated_x ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glm_rotated_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L148) | rotate existing transform matrix around Y axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotated_y ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glm_rotated_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L175) | rotate existing transform matrix around Z axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotated_z ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glm_spinned`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L241) | rotate existing transform matrix around given axis by angle around self (doesn't affected by position) `static inline __attribute ( ( always_inline ) ) void glm_spinned ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glm_translated`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L44) | translate existing transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_translated ( mat4 m , vec3 v )` |
| [`math\linear\glm_translated_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L62) | translate existing transform matrix by v vector and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_translated_to ( mat4 m , vec3 v , mat4 dest )` |
| [`math\linear\glm_translated_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L77) | translate existing transform matrix by x factor `static inline __attribute ( ( always_inline ) ) void glm_translated_x ( mat4 m , float x )` |
| [`math\linear\glm_translated_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L91) | translate existing transform matrix by y factor `static inline __attribute ( ( always_inline ) ) void glm_translated_y ( mat4 m , float y )` |
| [`math\linear\glm_translated_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-post.h#L105) | translate existing transform matrix by z factor `static inline __attribute ( ( always_inline ) ) void glm_translated_z ( mat4 m , float z )` |

#### `cglm/affine-pre.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L236) | rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0) `static inline __attribute ( ( always_inline ) ) void glm_rotate ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glm_rotate_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L253) | rotate existing transform around given axis by angle at given pivot point (rotation center) `static inline __attribute ( ( always_inline ) ) void glm_rotate_at ( mat4 m , vec3 pivot , float angle , vec3 axis )` |
| [`math\linear\glm_rotate_atm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L278) | creates NEW rotation matrix by angle and axis at given point `static inline __attribute ( ( always_inline ) ) void glm_rotate_atm ( mat4 m , vec3 pivot , float angle , vec3 axis )` |
| [`math\linear\glm_rotate_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L144) | rotate existing transform matrix around X axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotate_x ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glm_rotate_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L169) | rotate existing transform matrix around Y axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotate_y ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glm_rotate_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L194) | rotate existing transform matrix around Z axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotate_z ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glm_spin`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L298) | rotate existing transform matrix around given axis by angle around self (doesn't affected by position) `static inline __attribute ( ( always_inline ) ) void glm_spin ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glm_translate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L43) | translate existing transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_translate ( mat4 m , vec3 v )` |
| [`math\linear\glm_translate_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L75) | translate existing transform matrix by v vector and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_translate_to ( mat4 m , vec3 v , mat4 dest )` |
| [`math\linear\glm_translate_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L88) | translate existing transform matrix by x factor `static inline __attribute ( ( always_inline ) ) void glm_translate_x ( mat4 m , float x )` |
| [`math\linear\glm_translate_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L106) | translate existing transform matrix by y factor `static inline __attribute ( ( always_inline ) ) void glm_translate_y ( mat4 m , float y )` |
| [`math\linear\glm_translate_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine-pre.h#L124) | translate existing transform matrix by z factor `static inline __attribute ( ( always_inline ) ) void glm_translate_z ( mat4 m , float z )` |

#### `cglm/affine.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_decompose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L230) | decompose affine transform, TODO: extract shear factors. `static inline __attribute ( ( always_inline ) ) void glm_decompose ( mat4 m , vec4 t , mat4 r , vec3 s )` |
| [`math\linear\glm_decompose_rs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L190) | decompose rotation matrix (mat4) and scale vector \[Sx, Sy, Sz\] DON'T pass projected matrix here `static inline __attribute ( ( always_inline ) ) void glm_decompose_rs ( mat4 m , mat4 r , vec3 s )` |
| [`math\linear\glm_decompose_scalev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L158) | `static inline __attribute ( ( always_inline ) ) void glm_decompose_scalev ( mat4 m , vec3 s )` |
| [`math\linear\glm_rotate_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L128) | creates NEW rotation matrix by angle and axis `static inline __attribute ( ( always_inline ) ) void glm_rotate_make ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glm_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L99) | scales existing transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_scale ( mat4 m , vec3 v )` |
| [`math\linear\glm_scale_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L83) | creates NEW scale matrix by v vector `static inline __attribute ( ( always_inline ) ) void glm_scale_make ( mat4 m , vec3 v )` |
| [`math\linear\glm_scale_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L67) | scale existing transform matrix by v vector and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_scale_to ( mat4 m , vec3 v , mat4 dest )` |
| [`math\linear\glm_scale_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L112) | applies uniform scale to existing transform matrix v = \[s, s, s\] and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_scale_uni ( mat4 m , float s )` |
| [`math\linear\glm_translate_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L52) | creates NEW translate transform matrix by v vector `static inline __attribute ( ( always_inline ) ) void glm_translate_make ( mat4 m , vec3 v )` |
| [`math\linear\glm_uniscaled`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine.h#L174) | returns true if matrix is uniform scaled. `static inline __attribute ( ( always_inline ) ) _Bool glm_uniscaled ( mat4 m )` |

#### `cglm/affine2d-post.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_rotated2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d-post.h#L76) | rotate existing transform matrix by angle `static inline __attribute ( ( always_inline ) ) void glm_rotated2d ( mat3 m , float angle )` |
| [`math\linear\glm_scaled2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d-post.h#L102) | scale existing 2d transform matrix by v vector `static inline __attribute ( ( always_inline ) ) void glm_scaled2d ( mat3 m , vec2 v )` |
| [`math\linear\glm_scaled2d_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d-post.h#L122) | applies uniform scale to existing 2d transform matrix v = \[s, s\] `static inline __attribute ( ( always_inline ) ) void glm_scaled2d_uni ( mat3 m , float s )` |
| [`math\linear\glm_translated2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d-post.h#L34) | translate existing transform matrix by v vector and store result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_translated2d ( mat3 m , vec2 v )` |
| [`math\linear\glm_translated2d_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d-post.h#L48) | translate existing transform matrix by x factor `static inline __attribute ( ( always_inline ) ) void glm_translated2d_x ( mat3 m , float x )` |
| [`math\linear\glm_translated2d_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d-post.h#L62) | translate existing transform matrix by y factor `static inline __attribute ( ( always_inline ) ) void glm_translated2d_y ( mat3 m , float y )` |

#### `cglm/affine2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_rotate2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L218) | rotate existing 2d transform matrix around Z axis by angle and store result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_rotate2d ( mat3 m , float angle )` |
| [`math\linear\glm_rotate2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L190) | creates NEW rotation matrix by angle around Z axis `static inline __attribute ( ( always_inline ) ) void glm_rotate2d_make ( mat3 m , float angle )` |
| [`math\linear\glm_rotate2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L246) | rotate existing 2d transform matrix around Z axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_rotate2d_to ( mat3 m , float angle , mat3 dest )` |
| [`math\linear\glm_scale2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L153) | scales existing 2d transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_scale2d ( mat3 m , vec2 v )` |
| [`math\linear\glm_scale2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L138) | creates NEW 2d scale matrix by v vector `static inline __attribute ( ( always_inline ) ) void glm_scale2d_make ( mat3 m , vec2 v )` |
| [`math\linear\glm_scale2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L116) | scale existing 2d transform matrix by v vector and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_scale2d_to ( mat3 m , vec2 v , mat3 dest )` |
| [`math\linear\glm_scale2d_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L172) | applies uniform scale to existing 2d transform matrix v = \[s, s\] and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_scale2d_uni ( mat3 m , float s )` |
| [`math\linear\glm_translate2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L41) | translate existing 2d transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_translate2d ( mat3 m , vec2 v )` |
| [`math\linear\glm_translate2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L100) | creates NEW translate 2d transform matrix by v vector `static inline __attribute ( ( always_inline ) ) void glm_translate2d_make ( mat3 m , vec2 v )` |
| [`math\linear\glm_translate2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L59) | translate existing 2d transform matrix by v vector and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_translate2d_to ( mat3 m , vec2 v , mat3 dest )` |
| [`math\linear\glm_translate2d_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L72) | translate existing 2d transform matrix by x factor `static inline __attribute ( ( always_inline ) ) void glm_translate2d_x ( mat3 m , float x )` |
| [`math\linear\glm_translate2d_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/affine2d.h#L86) | translate existing 2d transform matrix by y factor `static inline __attribute ( ( always_inline ) ) void glm_translate2d_y ( mat3 m , float y )` |

#### `cglm/applesimd.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat3_applesimd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L57) | converts mat3 to Apple's simd type simd\_float3x3 `CGLM_INLINE simd_float3x3 glm_mat3_applesimd ( mat3 m )` |
| [`math\linear\glm_mat4_applesimd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L25) | converts mat4 to Apple's simd type simd\_float4x4 `CGLM_INLINE simd_float4x4 glm_mat4_applesimd ( mat4 m )` |
| [`math\linear\glm_vec3_applesimd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L91) | converts vec3 to Apple's simd type simd\_float3 `CGLM_INLINE simd_float3 glm_vec3_applesimd ( vec3 v )` |
| [`math\linear\glm_vec4_applesimd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L81) | converts vec4 to Apple's simd type simd\_float4 `CGLM_INLINE simd_float4 glm_vec4_applesimd ( vec4 v )` |
| [`math\linear\glms_mat3_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L116) | `CGLM_INLINE simd_float3x3 glms_mat3_ ( applesimd ) ( mat3s m )` |
| [`math\linear\glms_mat4_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L115) | `CGLM_INLINE simd_float4x4 glms_mat4_ ( applesimd ) ( mat4s m )` |
| [`math\linear\glms_vec3_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L118) | `CGLM_INLINE simd_float3 glms_vec3_ ( applesimd ) ( vec3s v )` |
| [`math\linear\glms_vec4_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L117) | `CGLM_INLINE simd_float4 glms_vec4_ ( applesimd ) ( vec4s v )` |

#### `cglm/bezier.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_bezier`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/bezier.h#L50) | `static inline __attribute ( ( always_inline ) ) float glm_bezier ( float s , float p0 , float c0 , float c1 , float p1 )` |
| [`math\linear\glm_decasteljau`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/bezier.h#L111) | iterative way to solve cubic equation `static inline __attribute ( ( always_inline ) ) float glm_decasteljau ( float prm , float p0 , float c0 , float c1 , float p1 )` |
| [`math\linear\glm_hermite`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/bezier.h#L84) | `static inline __attribute ( ( always_inline ) ) float glm_hermite ( float s , float p0 , float t0 , float t1 , float p1 )` |

#### `cglm/box.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_aabb_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L219) | check if two AABB intersects `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb_aabb ( vec3 box [ 2 ] , vec3 other [ 2 ] )` |
| [`math\linear\glm_aabb_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L207) | computes center point of AABB `static inline __attribute ( ( always_inline ) ) void glm_aabb_center ( vec3 box [ 2 ] , vec3 dest )` |
| [`math\linear\glm_aabb_contains`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L275) | check if AABB contains other AABB `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb_contains ( vec3 box [ 2 ] , vec3 other [ 2 ] )` |
| [`math\linear\glm_aabb_crop`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L88) | crops a bounding box with another one. `static inline __attribute ( ( always_inline ) ) void glm_aabb_crop ( vec3 box [ 2 ] , vec3 cropBox [ 2 ] , vec3 dest [ 2 ] )` |
| [`math\linear\glm_aabb_crop_until`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L112) | crops a bounding box with another one. `static inline __attribute ( ( always_inline ) ) void glm_aabb_crop_until ( vec3 box [ 2 ] , vec3 cropBox [ 2 ] , vec3 clampBox [ 2 ] , vec3 dest [ 2 ] )` |
| [`math\linear\glm_aabb_frustum`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L136) | check if AABB intersects with frustum planes `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb_frustum ( vec3 box [ 2 ] , vec4 planes [ 6 ] )` |
| [`math\linear\glm_aabb_invalidate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L160) | invalidate AABB min and max values `static inline __attribute ( ( always_inline ) ) void glm_aabb_invalidate ( vec3 box [ 2 ] )` |
| [`math\linear\glm_aabb_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L172) | check if AABB is valid or not `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb_isvalid ( vec3 box [ 2 ] )` |
| [`math\linear\glm_aabb_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L65) | merges two AABB bounding box and creates new one `static inline __attribute ( ( always_inline ) ) void glm_aabb_merge ( vec3 box1 [ 2 ] , vec3 box2 [ 2 ] , vec3 dest [ 2 ] )` |
| [`math\linear\glm_aabb_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L261) | check if point is inside of AABB `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb_point ( vec3 box [ 2 ] , vec3 point )` |
| [`math\linear\glm_aabb_radius`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L195) | radius of sphere which surrounds AABB `static inline __attribute ( ( always_inline ) ) float glm_aabb_radius ( vec3 box [ 2 ] )` |
| [`math\linear\glm_aabb_size`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L184) | distance between of min and max `static inline __attribute ( ( always_inline ) ) float glm_aabb_size ( vec3 box [ 2 ] )` |
| [`math\linear\glm_aabb_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L238) | check if AABB intersects with sphere `static inline __attribute ( ( always_inline ) ) _Bool glm_aabb_sphere ( vec3 box [ 2 ] , vec4 s )` |
| [`math\linear\glm_aabb_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/box.h#L25) | apply transform to Axis-Aligned Bounding Box `static inline __attribute ( ( always_inline ) ) void glm_aabb_transform ( vec3 box [ 2 ] , mat4 m , vec3 dest [ 2 ] )` |

#### `cglm/call/aabb2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_aabb2d_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L72) | `CGLM_EXPORT bool glmc_aabb2d_aabb ( vec2 aabb [ 2 ] , vec2 other [ 2 ] )` |
| [`math\linear\glmc_aabb2d_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L68) | `CGLM_EXPORT void glmc_aabb2d_center ( vec2 aabb [ 2 ] , vec2 dest )` |
| [`math\linear\glmc_aabb2d_circle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L84) | `CGLM_EXPORT bool glmc_aabb2d_circle ( vec2 aabb [ 2 ] , vec3 s )` |
| [`math\linear\glmc_aabb2d_contains`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L80) | `CGLM_EXPORT bool glmc_aabb2d_contains ( vec2 aabb [ 2 ] , vec2 other [ 2 ] )` |
| [`math\linear\glmc_aabb2d_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L25) | `CGLM_EXPORT void glmc_aabb2d_copy ( vec2 aabb [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glmc_aabb2d_crop`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L37) | `CGLM_EXPORT void glmc_aabb2d_crop ( vec2 aabb [ 2 ] , vec2 cropAabb [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glmc_aabb2d_crop_until`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L41) | `CGLM_EXPORT void glmc_aabb2d_crop_until ( vec2 aabb [ 2 ] , vec2 cropAabb [ 2 ] , vec2 clampAabb [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glmc_aabb2d_diag`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L56) | `CGLM_EXPORT float glmc_aabb2d_diag ( vec2 aabb [ 2 ] )` |
| [`math\linear\glmc_aabb2d_invalidate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L48) | `CGLM_EXPORT void glmc_aabb2d_invalidate ( vec2 aabb [ 2 ] )` |
| [`math\linear\glmc_aabb2d_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L52) | `CGLM_EXPORT bool glmc_aabb2d_isvalid ( vec2 aabb [ 2 ] )` |
| [`math\linear\glmc_aabb2d_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L33) | `CGLM_EXPORT void glmc_aabb2d_merge ( vec2 aabb1 [ 2 ] , vec2 aabb2 [ 2 ] , vec2 dest [ 2 ] )` |
| [`math\linear\glmc_aabb2d_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L76) | `CGLM_EXPORT bool glmc_aabb2d_point ( vec2 aabb [ 2 ] , vec2 point )` |
| [`math\linear\glmc_aabb2d_radius`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L64) | `CGLM_EXPORT float glmc_aabb2d_radius ( vec2 aabb [ 2 ] )` |
| [`math\linear\glmc_aabb2d_sizev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L60) | `CGLM_EXPORT void glmc_aabb2d_sizev ( vec2 aabb [ 2 ] , vec2 dest )` |
| [`math\linear\glmc_aabb2d_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L29) | `CGLM_EXPORT void glmc_aabb2d_transform ( vec2 aabb [ 2 ] , mat3 m , vec2 dest [ 2 ] )` |
| [`math\linear\glmc_aabb2d_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/aabb2d.h#L21) | `CGLM_EXPORT void glmc_aabb2d_zero ( vec2 aabb [ 2 ] )` |

#### `cglm/call/affine.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_decompose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L102) | `CGLM_EXPORT void glmc_decompose ( mat4 m , vec4 t , mat4 r , vec3 s )` |
| [`math\linear\glmc_decompose_rs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L98) | `CGLM_EXPORT void glmc_decompose_rs ( mat4 m , mat4 r , vec3 s )` |
| [`math\linear\glmc_decompose_scalev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L90) | `CGLM_EXPORT void glmc_decompose_scalev ( mat4 m , vec3 s )` |
| [`math\linear\glmc_inv_tr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L162) | `CGLM_EXPORT void glmc_inv_tr ( mat4 mat )` |
| [`math\linear\glmc_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L154) | `CGLM_EXPORT void glmc_mul ( mat4 m1 , mat4 m2 , mat4 dest )` |
| [`math\linear\glmc_mul_rot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L158) | `CGLM_EXPORT void glmc_mul_rot ( mat4 m1 , mat4 m2 , mat4 dest )` |
| [`math\linear\glmc_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L74) | `CGLM_EXPORT void glmc_rotate ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glmc_rotate_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L78) | `CGLM_EXPORT void glmc_rotate_at ( mat4 m , vec3 pivot , float angle , vec3 axis )` |
| [`math\linear\glmc_rotate_atm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L82) | `CGLM_EXPORT void glmc_rotate_atm ( mat4 m , vec3 pivot , float angle , vec3 axis )` |
| [`math\linear\glmc_rotate_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L70) | `CGLM_EXPORT void glmc_rotate_make ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glmc_rotate_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L58) | `CGLM_EXPORT void glmc_rotate_x ( mat4 m , float rad , mat4 dest )` |
| [`math\linear\glmc_rotate_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L62) | `CGLM_EXPORT void glmc_rotate_y ( mat4 m , float rad , mat4 dest )` |
| [`math\linear\glmc_rotate_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L66) | `CGLM_EXPORT void glmc_rotate_z ( mat4 m , float rad , mat4 dest )` |
| [`math\linear\glmc_rotated`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L140) | `CGLM_EXPORT void glmc_rotated ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glmc_rotated_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L144) | `CGLM_EXPORT void glmc_rotated_at ( mat4 m , vec3 pivot , float angle , vec3 axis )` |
| [`math\linear\glmc_rotated_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L128) | `CGLM_EXPORT void glmc_rotated_x ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glmc_rotated_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L132) | `CGLM_EXPORT void glmc_rotated_y ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glmc_rotated_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L136) | `CGLM_EXPORT void glmc_rotated_z ( mat4 m , float angle , mat4 dest )` |
| [`math\linear\glmc_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L50) | `CGLM_EXPORT void glmc_scale ( mat4 m , vec3 v )` |
| [`math\linear\glmc_scale_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L42) | `CGLM_EXPORT void glmc_scale_make ( mat4 m , vec3 v )` |
| [`math\linear\glmc_scale_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L46) | `CGLM_EXPORT void glmc_scale_to ( mat4 m , vec3 v , mat4 dest )` |
| [`math\linear\glmc_scale_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L54) | `CGLM_EXPORT void glmc_scale_uni ( mat4 m , float s )` |
| [`math\linear\glmc_spin`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L86) | `CGLM_EXPORT void glmc_spin ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glmc_spinned`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L148) | `CGLM_EXPORT void glmc_spinned ( mat4 m , float angle , vec3 axis )` |
| [`math\linear\glmc_translate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L26) | `CGLM_EXPORT void glmc_translate ( mat4 m , vec3 v )` |
| [`math\linear\glmc_translate_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L18) | `CGLM_EXPORT void glmc_translate_make ( mat4 m , vec3 v )` |
| [`math\linear\glmc_translate_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L22) | `CGLM_EXPORT void glmc_translate_to ( mat4 m , vec3 v , mat4 dest )` |
| [`math\linear\glmc_translate_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L30) | `CGLM_EXPORT void glmc_translate_x ( mat4 m , float to )` |
| [`math\linear\glmc_translate_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L34) | `CGLM_EXPORT void glmc_translate_y ( mat4 m , float to )` |
| [`math\linear\glmc_translate_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L38) | `CGLM_EXPORT void glmc_translate_z ( mat4 m , float to )` |
| [`math\linear\glmc_translated`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L108) | `CGLM_EXPORT void glmc_translated ( mat4 m , vec3 v )` |
| [`math\linear\glmc_translated_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L112) | `CGLM_EXPORT void glmc_translated_to ( mat4 m , vec3 v , mat4 dest )` |
| [`math\linear\glmc_translated_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L116) | `CGLM_EXPORT void glmc_translated_x ( mat4 m , float x )` |
| [`math\linear\glmc_translated_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L120) | `CGLM_EXPORT void glmc_translated_y ( mat4 m , float y )` |
| [`math\linear\glmc_translated_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L124) | `CGLM_EXPORT void glmc_translated_z ( mat4 m , float z )` |
| [`math\linear\glmc_uniscaled`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine.h#L94) | `CGLM_EXPORT bool glmc_uniscaled ( mat4 m )` |

#### `cglm/call/affine2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_rotate2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L58) | `CGLM_EXPORT void glmc_rotate2d ( mat3 m , float angle )` |
| [`math\linear\glmc_rotate2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L54) | `CGLM_EXPORT void glmc_rotate2d_make ( mat3 m , float angle )` |
| [`math\linear\glmc_rotate2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L62) | `CGLM_EXPORT void glmc_rotate2d_to ( mat3 m , float angle , mat3 dest )` |
| [`math\linear\glmc_scale2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L46) | `CGLM_EXPORT void glmc_scale2d ( mat3 m , vec2 v )` |
| [`math\linear\glmc_scale2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L42) | `CGLM_EXPORT void glmc_scale2d_make ( mat3 m , vec2 v )` |
| [`math\linear\glmc_scale2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L38) | `CGLM_EXPORT void glmc_scale2d_to ( mat3 m , vec2 v , mat3 dest )` |
| [`math\linear\glmc_scale2d_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L50) | `CGLM_EXPORT void glmc_scale2d_uni ( mat3 m , float s )` |
| [`math\linear\glmc_translate2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L26) | `CGLM_EXPORT void glmc_translate2d ( mat3 m , vec2 v )` |
| [`math\linear\glmc_translate2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L18) | `CGLM_EXPORT void glmc_translate2d_make ( mat3 m , vec2 v )` |
| [`math\linear\glmc_translate2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L22) | `CGLM_EXPORT void glmc_translate2d_to ( mat3 m , vec2 v , mat3 dest )` |
| [`math\linear\glmc_translate2d_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L30) | `CGLM_EXPORT void glmc_translate2d_x ( mat3 m , float to )` |
| [`math\linear\glmc_translate2d_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/affine2d.h#L34) | `CGLM_EXPORT void glmc_translate2d_y ( mat3 m , float to )` |

#### `cglm/call/bezier.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_bezier`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/bezier.h#L18) | `CGLM_EXPORT float glmc_bezier ( float s , float p0 , float c0 , float c1 , float p1 )` |
| [`math\linear\glmc_decasteljau`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/bezier.h#L26) | `CGLM_EXPORT float glmc_decasteljau ( float prm , float p0 , float c0 , float c1 , float p1 )` |
| [`math\linear\glmc_hermite`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/bezier.h#L22) | `CGLM_EXPORT float glmc_hermite ( float s , float p0 , float t0 , float t1 , float p1 )` |

#### `cglm/call/box.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_aabb_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L61) | `CGLM_EXPORT bool glmc_aabb_aabb ( vec3 box [ 2 ] , vec3 other [ 2 ] )` |
| [`math\linear\glmc_aabb_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L57) | `CGLM_EXPORT void glmc_aabb_center ( vec3 box [ 2 ] , vec3 dest )` |
| [`math\linear\glmc_aabb_contains`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L69) | `CGLM_EXPORT bool glmc_aabb_contains ( vec3 box [ 2 ] , vec3 other [ 2 ] )` |
| [`math\linear\glmc_aabb_crop`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L26) | `CGLM_EXPORT void glmc_aabb_crop ( vec3 box [ 2 ] , vec3 cropBox [ 2 ] , vec3 dest [ 2 ] )` |
| [`math\linear\glmc_aabb_crop_until`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L30) | `CGLM_EXPORT void glmc_aabb_crop_until ( vec3 box [ 2 ] , vec3 cropBox [ 2 ] , vec3 clampBox [ 2 ] , vec3 dest [ 2 ] )` |
| [`math\linear\glmc_aabb_frustum`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L37) | `CGLM_EXPORT bool glmc_aabb_frustum ( vec3 box [ 2 ] , vec4 planes [ 6 ] )` |
| [`math\linear\glmc_aabb_invalidate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L41) | `CGLM_EXPORT void glmc_aabb_invalidate ( vec3 box [ 2 ] )` |
| [`math\linear\glmc_aabb_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L45) | `CGLM_EXPORT bool glmc_aabb_isvalid ( vec3 box [ 2 ] )` |
| [`math\linear\glmc_aabb_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L22) | `CGLM_EXPORT void glmc_aabb_merge ( vec3 box1 [ 2 ] , vec3 box2 [ 2 ] , vec3 dest [ 2 ] )` |
| [`math\linear\glmc_aabb_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L65) | `CGLM_EXPORT bool glmc_aabb_point ( vec3 box [ 2 ] , vec3 point )` |
| [`math\linear\glmc_aabb_radius`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L53) | `CGLM_EXPORT float glmc_aabb_radius ( vec3 box [ 2 ] )` |
| [`math\linear\glmc_aabb_size`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L49) | `CGLM_EXPORT float glmc_aabb_size ( vec3 box [ 2 ] )` |
| [`math\linear\glmc_aabb_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L73) | `CGLM_EXPORT bool glmc_aabb_sphere ( vec3 box [ 2 ] , vec4 s )` |
| [`math\linear\glmc_aabb_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/box.h#L18) | `CGLM_EXPORT void glmc_aabb_transform ( vec3 box [ 2 ] , mat4 m , vec3 dest [ 2 ] )` |

#### `cglm/call/cam.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_frustum`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L18) | `CGLM_EXPORT void glmc_frustum ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_look`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L80) | `CGLM_EXPORT void glmc_look ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glmc_look_anyup`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L84) | `CGLM_EXPORT void glmc_look_anyup ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glmc_lookat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L76) | `CGLM_EXPORT void glmc_lookat ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |
| [`math\linear\glmc_ortho`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L25) | `CGLM_EXPORT void glmc_ortho ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L32) | `CGLM_EXPORT void glmc_ortho_aabb ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_p`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L36) | `CGLM_EXPORT void glmc_ortho_aabb_p ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_pz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L40) | `CGLM_EXPORT void glmc_ortho_aabb_pz ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_default`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L44) | `CGLM_EXPORT void glmc_ortho_default ( float aspect , mat4 dest )` |
| [`math\linear\glmc_ortho_default_s`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L48) | `CGLM_EXPORT void glmc_ortho_default_s ( float aspect , float size , mat4 dest )` |
| [`math\linear\glmc_persp_aspect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L132) | `CGLM_EXPORT float glmc_persp_aspect ( mat4 proj )` |
| [`math\linear\glmc_persp_decomp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L88) | `CGLM_EXPORT void glmc_persp_decomp ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_far`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L120) | `CGLM_EXPORT void glmc_persp_decomp_far ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decomp_near`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L124) | `CGLM_EXPORT void glmc_persp_decomp_near ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glmc_persp_decomp_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L102) | `CGLM_EXPORT void glmc_persp_decomp_x ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L108) | `CGLM_EXPORT void glmc_persp_decomp_y ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glmc_persp_decomp_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L114) | `CGLM_EXPORT void glmc_persp_decomp_z ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decompv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L98) | `CGLM_EXPORT void glmc_persp_decompv ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glmc_persp_fovy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L128) | `CGLM_EXPORT float glmc_persp_fovy ( mat4 proj )` |
| [`math\linear\glmc_persp_move_far`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L60) | `CGLM_EXPORT void glmc_persp_move_far ( mat4 proj , float deltaFar )` |
| [`math\linear\glmc_persp_sizes`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L136) | `CGLM_EXPORT void glmc_persp_sizes ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glmc_perspective`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L52) | `CGLM_EXPORT void glmc_perspective ( float fovy , float aspect , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_perspective_default`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L64) | `CGLM_EXPORT void glmc_perspective_default ( float aspect , mat4 dest )` |
| [`math\linear\glmc_perspective_default_infinite`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L68) | `CGLM_EXPORT void glmc_perspective_default_infinite ( float aspect , mat4 dest )` |
| [`math\linear\glmc_perspective_infinite`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L56) | `CGLM_EXPORT void glmc_perspective_infinite ( float fovy , float aspect , float nearZ , mat4 dest )` |
| [`math\linear\glmc_perspective_resize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/cam.h#L72) | `CGLM_EXPORT void glmc_perspective_resize ( float aspect , mat4 proj )` |

#### `cglm/call/clipspace/ortho_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ortho_aabb_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_no.h#L25) | `CGLM_EXPORT void glmc_ortho_aabb_lh_no ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_p_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_no.h#L29) | `CGLM_EXPORT void glmc_ortho_aabb_p_lh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_no.h#L33) | `CGLM_EXPORT void glmc_ortho_aabb_pz_lh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_default_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_no.h#L37) | `CGLM_EXPORT void glmc_ortho_default_lh_no ( float aspect , mat4 dest )` |
| [`math\linear\glmc_ortho_default_s_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_no.h#L41) | `CGLM_EXPORT void glmc_ortho_default_s_lh_no ( float aspect , float size , mat4 dest )` |
| [`math\linear\glmc_ortho_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_no.h#L18) | `CGLM_EXPORT void glmc_ortho_lh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/call/clipspace/ortho_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ortho_aabb_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_zo.h#L25) | `CGLM_EXPORT void glmc_ortho_aabb_lh_zo ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_zo.h#L29) | `CGLM_EXPORT void glmc_ortho_aabb_p_lh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_zo.h#L33) | `CGLM_EXPORT void glmc_ortho_aabb_pz_lh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_default_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_zo.h#L37) | `CGLM_EXPORT void glmc_ortho_default_lh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glmc_ortho_default_s_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_zo.h#L41) | `CGLM_EXPORT void glmc_ortho_default_s_lh_zo ( float aspect , float size , mat4 dest )` |
| [`math\linear\glmc_ortho_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_lh_zo.h#L18) | `CGLM_EXPORT void glmc_ortho_lh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/call/clipspace/ortho_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ortho_aabb_p_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_no.h#L29) | `CGLM_EXPORT void glmc_ortho_aabb_p_rh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_no.h#L33) | `CGLM_EXPORT void glmc_ortho_aabb_pz_rh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_no.h#L25) | `CGLM_EXPORT void glmc_ortho_aabb_rh_no ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glmc_ortho_default_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_no.h#L37) | `CGLM_EXPORT void glmc_ortho_default_rh_no ( float aspect , mat4 dest )` |
| [`math\linear\glmc_ortho_default_s_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_no.h#L41) | `CGLM_EXPORT void glmc_ortho_default_s_rh_no ( float aspect , float size , mat4 dest )` |
| [`math\linear\glmc_ortho_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_no.h#L18) | `CGLM_EXPORT void glmc_ortho_rh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/call/clipspace/ortho_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_zo.h#L29) | `CGLM_EXPORT void glmc_ortho_aabb_p_rh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_zo.h#L33) | `CGLM_EXPORT void glmc_ortho_aabb_pz_rh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glmc_ortho_aabb_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_zo.h#L25) | `CGLM_EXPORT void glmc_ortho_aabb_rh_zo ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glmc_ortho_default_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_zo.h#L37) | `CGLM_EXPORT void glmc_ortho_default_rh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glmc_ortho_default_s_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_zo.h#L41) | `CGLM_EXPORT void glmc_ortho_default_s_rh_zo ( float aspect , float size , mat4 dest )` |
| [`math\linear\glmc_ortho_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/ortho_rh_zo.h#L18) | `CGLM_EXPORT void glmc_ortho_rh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/call/clipspace/persp_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_frustum_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L18) | `CGLM_EXPORT void glmc_frustum_lh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_persp_aspect_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L86) | `CGLM_EXPORT float glmc_persp_aspect_lh_no ( mat4 proj )` |
| [`math\linear\glmc_persp_decomp_far_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L70) | `CGLM_EXPORT void glmc_persp_decomp_far_lh_no ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decomp_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L41) | `CGLM_EXPORT void glmc_persp_decomp_lh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_near_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L74) | `CGLM_EXPORT void glmc_persp_decomp_near_lh_no ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glmc_persp_decomp_x_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L52) | `CGLM_EXPORT void glmc_persp_decomp_x_lh_no ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_y_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L58) | `CGLM_EXPORT void glmc_persp_decomp_y_lh_no ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glmc_persp_decomp_z_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L64) | `CGLM_EXPORT void glmc_persp_decomp_z_lh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decompv_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L48) | `CGLM_EXPORT void glmc_persp_decompv_lh_no ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glmc_persp_fovy_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L82) | `CGLM_EXPORT float glmc_persp_fovy_lh_no ( mat4 proj )` |
| [`math\linear\glmc_persp_move_far_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L37) | `CGLM_EXPORT void glmc_persp_move_far_lh_no ( mat4 proj , float deltaFar )` |
| [`math\linear\glmc_persp_sizes_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L78) | `CGLM_EXPORT void glmc_persp_sizes_lh_no ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glmc_perspective_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L25) | `CGLM_EXPORT void glmc_perspective_lh_no ( float fovy , float aspect , float nearVal , float farVal , mat4 dest )` |
| [`math\linear\glmc_perspective_resize_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_no.h#L33) | `CGLM_EXPORT void glmc_perspective_resize_lh_no ( float aspect , mat4 proj )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
