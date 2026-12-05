# cglm — cglm/mat2.h … cglm/struct/clipspace/ortho_lh_no.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/mat2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L82) | Copy mat2 (mat) to mat2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2_copy ( mat2 mat , mat2 dest )` |
| [`math\linear\glm_mat2_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L321) | `static inline __attribute ( ( always_inline ) ) float glm_mat2_det ( mat2 m )` |
| [`math\linear\glm_mat2_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L104) | Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity. `static inline __attribute ( ( always_inline ) ) void glm_mat2_identity ( mat2 m )` |
| [`math\linear\glm_mat2_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L117) | Given an array of mat2’s (mats) make each matrix an identity matrix. `static inline __attribute ( ( always_inline ) ) void glm_mat2_identity_array ( mat2 * __restrict mats , size_t count )` |
| [`math\linear\glm_mat2_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L255) | Inverse mat2 (mat) and store in mat2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2_inv ( mat2 mat , mat2 dest )` |
| [`math\linear\glm_mat2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L67) | Create mat2 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat2_make ( const float * __restrict src , mat2 dest )` |
| [`math\linear\glm_mat2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L154) | Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2_mul ( mat2 m1 , mat2 m2 , mat2 dest )` |
| [`math\linear\glm_mat2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L183) | Multiply mat2 (m) by vec2 (v) and store in vec2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2_mulv ( mat2 m , vec2 v , vec2 dest )` |
| [`math\linear\glm_mat2_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L357) | Helper for R (row vector) \* M (matrix) \* C (column vector) `static inline __attribute ( ( always_inline ) ) float glm_mat2_rmc ( vec2 r , mat2 m , vec2 c )` |
| [`math\linear\glm_mat2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L231) | Multiply mat2 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat2_scale ( mat2 m , float s )` |
| [`math\linear\glm_mat2_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L277) | Swap two columns in mat2 (mat) and store in same matrix. `static inline __attribute ( ( always_inline ) ) void glm_mat2_swap_col ( mat2 mat , int col1 , int col2 )` |
| [`math\linear\glm_mat2_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L299) | Swap two rows in mat2 (mat) and store in same matrix. `static inline __attribute ( ( always_inline ) ) void glm_mat2_swap_row ( mat2 mat , int row1 , int row2 )` |
| [`math\linear\glm_mat2_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L337) | Returns trace of matrix. `static inline __attribute ( ( always_inline ) ) float glm_mat2_trace ( mat2 m )` |
| [`math\linear\glm_mat2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L216) | Transpose mat2 (m) and store result in the same matrix. `static inline __attribute ( ( always_inline ) ) void glm_mat2_transpose ( mat2 m )` |
| [`math\linear\glm_mat2_transpose_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L196) | Transpose mat2 (mat) and store in mat2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2_transpose_to ( mat2 mat , mat2 dest )` |
| [`math\linear\glm_mat2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2.h#L133) | Zero out the mat2 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat2_zero ( mat2 m )` |

#### `cglm/mat2x3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat2x3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L41) | Copy mat2x3 (src) to mat2x3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_copy ( mat2x3 src , mat2x3 dest )` |
| [`math\linear\glm_mat2x3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L66) | Create mat2x3 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_make ( const float * __restrict src , mat2x3 dest )` |
| [`math\linear\glm_mat2x3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L89) | Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_mul ( mat2x3 m1 , mat3x2 m2 , mat3 dest )` |
| [`math\linear\glm_mat2x3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L119) | Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_mulv ( mat2x3 m , vec2 v , vec3 dest )` |
| [`math\linear\glm_mat2x3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L149) | Multiply mat2x3 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_scale ( mat2x3 m , float s )` |
| [`math\linear\glm_mat2x3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L135) | Transpose mat2x3 (src) and store in mat3x2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_transpose ( mat2x3 src , mat3x2 dest )` |
| [`math\linear\glm_mat2x3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x3.h#L53) | Zero out the mat2x3 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat2x3_zero ( mat2x3 m )` |

#### `cglm/mat2x4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat2x4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L42) | Copy mat2x4 (src) to mat2x4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_copy ( mat2x4 src , mat2x4 dest )` |
| [`math\linear\glm_mat2x4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L67) | Create mat2x4 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_make ( const float * __restrict src , mat2x4 dest )` |
| [`math\linear\glm_mat2x4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L92) | Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_mul ( mat2x4 m1 , mat4x2 m2 , mat4 dest )` |
| [`math\linear\glm_mat2x4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L131) | Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_mulv ( mat2x4 m , vec2 v , vec4 dest )` |
| [`math\linear\glm_mat2x4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L163) | Multiply mat2x4 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_scale ( mat2x4 m , float s )` |
| [`math\linear\glm_mat2x4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L148) | Transpose mat2x4 (src) and store in mat4x2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_transpose ( mat2x4 src , mat4x2 dest )` |
| [`math\linear\glm_mat2x4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat2x4.h#L54) | Zero out the mat2x4 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat2x4_zero ( mat2x4 m )` |

#### `cglm/mat3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L74) | copy all members of \[mat\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_mat3_copy ( mat3 mat , mat3 dest )` |
| [`math\linear\glm_mat3_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L333) | `static inline __attribute ( ( always_inline ) ) float glm_mat3_det ( mat3 mat )` |
| [`math\linear\glm_mat3_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L104) | `static inline __attribute ( ( always_inline ) ) void glm_mat3_identity ( mat3 mat )` |
| [`math\linear\glm_mat3_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L119) | make given matrix array's each element identity matrix `static inline __attribute ( ( always_inline ) ) void glm_mat3_identity_array ( mat3 * __restrict mat , size_t count )` |
| [`math\linear\glm_mat3_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L349) | inverse mat3 and store in dest `static inline __attribute ( ( always_inline ) ) void glm_mat3_inv ( mat3 mat , mat3 dest )` |
| [`math\linear\glm_mat3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L438) | Create mat3 matrix from pointer `static inline __attribute ( ( always_inline ) ) void glm_mat3_make ( const float * __restrict src , mat3 dest )` |
| [`math\linear\glm_mat3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L156) | multiply m1 and m2 to dest `static inline __attribute ( ( always_inline ) ) void glm_mat3_mul ( mat3 m1 , mat3 m2 , mat3 dest )` |
| [`math\linear\glm_mat3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L238) | multiply mat3 with vec3 (column vector) and store in dest vector `static inline __attribute ( ( always_inline ) ) void glm_mat3_mulv ( mat3 m , vec3 v , vec3 dest )` |
| [`math\linear\glm_mat3_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L267) | convert mat3 to quaternion `static inline __attribute ( ( always_inline ) ) void glm_mat3_quat ( mat3 m , versor dest )` |
| [`math\linear\glm_mat3_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L424) | helper for R (row vector) \* M (matrix) \* C (column vector) `static inline __attribute ( ( always_inline ) ) float glm_mat3_rmc ( vec3 r , mat3 m , vec3 c )` |
| [`math\linear\glm_mat3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L318) | scale (multiply with scalar) matrix `static inline __attribute ( ( always_inline ) ) void glm_mat3_scale ( mat3 m , float s )` |
| [`math\linear\glm_mat3_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L377) | swap two matrix columns `static inline __attribute ( ( always_inline ) ) void glm_mat3_swap_col ( mat3 mat , int col1 , int col2 )` |
| [`math\linear\glm_mat3_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L393) | swap two matrix rows `static inline __attribute ( ( always_inline ) ) void glm_mat3_swap_row ( mat3 mat , int row1 , int row2 )` |
| [`math\linear\glm_mat3_textrans`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L464) | Create mat3 matrix from texture transform parameters `static inline __attribute ( ( always_inline ) ) void glm_mat3_textrans ( float sx , float sy , float rot , float tx , float ty , mat3 dest )` |
| [`math\linear\glm_mat3_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L255) | `static inline __attribute ( ( always_inline ) ) float glm_mat3_trace ( mat3 m )` |
| [`math\linear\glm_mat3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L211) | transpose mat3 and store result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_mat3_transpose ( mat3 m )` |
| [`math\linear\glm_mat3_transpose_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L192) | transpose mat3 and store in dest `static inline __attribute ( ( always_inline ) ) void glm_mat3_transpose_to ( mat3 m , mat3 dest )` |
| [`math\linear\glm_mat3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3.h#L135) | make given matrix zero. `static inline __attribute ( ( always_inline ) ) void glm_mat3_zero ( mat3 mat )` |

#### `cglm/mat3x2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat3x2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L41) | Copy mat3x2 (src) to mat3x2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_copy ( mat3x2 src , mat3x2 dest )` |
| [`math\linear\glm_mat3x2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L67) | Create mat3x2 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_make ( const float * __restrict src , mat3x2 dest )` |
| [`math\linear\glm_mat3x2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L91) | Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_mul ( mat3x2 m1 , mat2x3 m2 , mat2 dest )` |
| [`math\linear\glm_mat3x2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L115) | Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_mulv ( mat3x2 m , vec3 v , vec2 dest )` |
| [`math\linear\glm_mat3x2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L143) | Multiply mat3x2 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_scale ( mat3x2 m , float s )` |
| [`math\linear\glm_mat3x2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L130) | Transpose mat3x2 (src) and store in mat2x3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_transpose ( mat3x2 src , mat2x3 dest )` |
| [`math\linear\glm_mat3x2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x2.h#L54) | Zero out the mat3x2 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat3x2_zero ( mat3x2 m )` |

#### `cglm/mat3x4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat3x4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L43) | Copy mat3x4 (src) to mat3x4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_copy ( mat3x4 src , mat3x4 dest )` |
| [`math\linear\glm_mat3x4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L69) | Create mat3x4 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_make ( const float * __restrict src , mat3x4 dest )` |
| [`math\linear\glm_mat3x4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L99) | Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_mul ( mat3x4 m1 , mat4x3 m2 , mat4 dest )` |
| [`math\linear\glm_mat3x4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L139) | Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_mulv ( mat3x4 m , vec3 v , vec4 dest )` |
| [`math\linear\glm_mat3x4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L171) | Multiply mat3x4 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_scale ( mat3x4 m , float s )` |
| [`math\linear\glm_mat3x4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L156) | Transpose mat3x4 (src) and store in mat4x3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_transpose ( mat3x4 src , mat4x3 dest )` |
| [`math\linear\glm_mat3x4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat3x4.h#L56) | Zero out the mat3x4 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat3x4_zero ( mat3x4 m )` |

#### `cglm/mat4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L129) | copy all members of \[mat\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_mat4_copy ( mat4 mat , mat4 dest )` |
| [`math\linear\glm_mat4_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L615) | `static inline __attribute ( ( always_inline ) ) float glm_mat4_det ( mat4 mat )` |
| [`math\linear\glm_mat4_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L169) | `static inline __attribute ( ( always_inline ) ) void glm_mat4_identity ( mat4 mat )` |
| [`math\linear\glm_mat4_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L184) | make given matrix array's each element identity matrix `static inline __attribute ( ( always_inline ) ) void glm_mat4_identity_array ( mat4 * __restrict mat , size_t count )` |
| [`math\linear\glm_mat4_ins3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L287) | copy mat3 to mat4's upper-left `static inline __attribute ( ( always_inline ) ) void glm_mat4_ins3 ( mat3 mat , mat4 dest )` |
| [`math\linear\glm_mat4_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L652) | inverse mat4 and store in dest `static inline __attribute ( ( always_inline ) ) void glm_mat4_inv ( mat4 mat , mat4 dest )` |
| [`math\linear\glm_mat4_inv_fast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L708) | inverse mat4 and store in dest `static inline __attribute ( ( always_inline ) ) void glm_mat4_inv_fast ( mat4 mat , mat4 dest )` |
| [`math\linear\glm_mat4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L791) | Create mat4 matrix from pointer `static inline __attribute ( ( always_inline ) ) void glm_mat4_make ( const float * __restrict src , mat4 dest )` |
| [`math\linear\glm_mat4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L317) | multiply m1 and m2 to dest `static inline __attribute ( ( always_inline ) ) void glm_mat4_mul ( mat4 m1 , mat4 m2 , mat4 dest )` |
| [`math\linear\glm_mat4_mulN`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L377) | mupliply N mat4 matrices and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_mat4_mulN ( mat4 * __restrict matrices [ ] , uint32_t len , mat4 dest )` |
| [`math\linear\glm_mat4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L399) | multiply mat4 with vec4 (column vector) and store in dest vector `static inline __attribute ( ( always_inline ) ) void glm_mat4_mulv ( mat4 m , vec4 v , vec4 dest )` |
| [`math\linear\glm_mat4_mulv3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L504) | multiply vector with mat4 `static inline __attribute ( ( always_inline ) ) void glm_mat4_mulv3 ( mat4 m , vec3 v , float last , vec3 dest )` |
| [`math\linear\glm_mat4_pick3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L241) | copy upper-left of mat4 to mat3 `static inline __attribute ( ( always_inline ) ) void glm_mat4_pick3 ( mat4 mat , mat3 dest )` |
| [`math\linear\glm_mat4_pick3t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L265) | copy upper-left of mat4 to mat3 (transposed) `static inline __attribute ( ( always_inline ) ) void glm_mat4_pick3t ( mat4 mat , mat3 dest )` |
| [`math\linear\glm_mat4_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L450) | convert mat4's rotation part to quaternion `static inline __attribute ( ( always_inline ) ) void glm_mat4_quat ( mat4 m , versor dest )` |
| [`math\linear\glm_mat4_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L777) | helper for R (row vector) \* M (matrix) \* C (column vector) `static inline __attribute ( ( always_inline ) ) float glm_mat4_rmc ( vec4 r , mat4 m , vec4 c )` |
| [`math\linear\glm_mat4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L592) | scale (multiply with scalar) matrix `static inline __attribute ( ( always_inline ) ) void glm_mat4_scale ( mat4 m , float s )` |
| [`math\linear\glm_mat4_scale_p`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L575) | scale (multiply with scalar) matrix without simd optimization `static inline __attribute ( ( always_inline ) ) void glm_mat4_scale_p ( mat4 m , float s )` |
| [`math\linear\glm_mat4_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L727) | swap two matrix columns `static inline __attribute ( ( always_inline ) ) void glm_mat4_swap_col ( mat4 mat , int col1 , int col2 )` |
| [`math\linear\glm_mat4_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L743) | swap two matrix rows `static inline __attribute ( ( always_inline ) ) void glm_mat4_swap_row ( mat4 mat , int row1 , int row2 )` |
| [`math\linear\glm_mat4_textrans`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L815) | Create mat4 matrix from texture transform parameters `static inline __attribute ( ( always_inline ) ) void glm_mat4_textrans ( float sx , float sy , float rot , float tx , float ty , mat4 dest )` |
| [`math\linear\glm_mat4_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L425) | `static inline __attribute ( ( always_inline ) ) float glm_mat4_trace ( mat4 m )` |
| [`math\linear\glm_mat4_trace3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L438) | trace of matrix (rotation part) `static inline __attribute ( ( always_inline ) ) float glm_mat4_trace3 ( mat4 m )` |
| [`math\linear\glm_mat4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L549) | transpose mat4 and store result in same matrix `static inline __attribute ( ( always_inline ) ) void glm_mat4_transpose ( mat4 m )` |
| [`math\linear\glm_mat4_transpose_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L521) | transpose mat4 and store in dest `static inline __attribute ( ( always_inline ) ) void glm_mat4_transpose_to ( mat4 m , mat4 dest )` |
| [`math\linear\glm_mat4_ucopy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L109) | copy all members of \[mat\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_mat4_ucopy ( mat4 mat , mat4 dest )` |
| [`math\linear\glm_mat4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4.h#L200) | make given matrix zero. `static inline __attribute ( ( always_inline ) ) void glm_mat4_zero ( mat4 mat )` |

#### `cglm/mat4x2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat4x2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L41) | Copy mat4x2 (src) to mat4x2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_copy ( mat4x2 src , mat4x2 dest )` |
| [`math\linear\glm_mat4x2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L68) | Create mat4x2 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_make ( const float * __restrict src , mat4x2 dest )` |
| [`math\linear\glm_mat4x2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L95) | Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_mul ( mat4x2 m1 , mat2x4 m2 , mat2 dest )` |
| [`math\linear\glm_mat4x2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L120) | Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_mulv ( mat4x2 m , vec4 v , vec2 dest )` |
| [`math\linear\glm_mat4x2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L148) | Multiply mat4x2 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_scale ( mat4x2 m , float s )` |
| [`math\linear\glm_mat4x2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L135) | Transpose mat4x2 (src) and store in mat2x4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_transpose ( mat4x2 m , mat2x4 dest )` |
| [`math\linear\glm_mat4x2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x2.h#L55) | Zero out the mat4x2 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat4x2_zero ( mat4x2 m )` |

#### `cglm/mat4x3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_mat4x3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L42) | Copy mat4x3 (src) to mat4x3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_copy ( mat4x3 src , mat4x3 dest )` |
| [`math\linear\glm_mat4x3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L69) | Create mat4x3 (dest) from pointer (src). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_make ( const float * __restrict src , mat4x3 dest )` |
| [`math\linear\glm_mat4x3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L100) | Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_mul ( mat4x3 m1 , mat3x4 m2 , mat3 dest )` |
| [`math\linear\glm_mat4x3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L132) | Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_mulv ( mat4x3 m , vec4 v , vec3 dest )` |
| [`math\linear\glm_mat4x3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L162) | Multiply mat4x3 (m) by scalar constant (s). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_scale ( mat4x3 m , float s )` |
| [`math\linear\glm_mat4x3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L148) | Transpose mat4x3 (src) and store in mat3x4 (dest). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_transpose ( mat4x3 src , mat3x4 dest )` |
| [`math\linear\glm_mat4x3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/mat4x3.h#L56) | Zero out the mat4x3 (m). `static inline __attribute ( ( always_inline ) ) void glm_mat4x3_zero ( mat4x3 m )` |

#### `cglm/noise.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_perlin_vec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/noise.h#L635) | `static inline __attribute ( ( always_inline ) ) float glm_perlin_vec2 ( vec2 point )` |
| [`math\linear\glm_perlin_vec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/noise.h#L508) | `static inline __attribute ( ( always_inline ) ) float glm_perlin_vec3 ( vec3 point )` |
| [`math\linear\glm_perlin_vec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/noise.h#L298) | `static inline __attribute ( ( always_inline ) ) float glm_perlin_vec4 ( vec4 point )` |

#### `cglm/plane.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_plane_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/plane.h#L33) | `static inline __attribute ( ( always_inline ) ) void glm_plane_normalize ( vec4 plane )` |

#### `cglm/project.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_pickmatrix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/project.h#L149) | define a picking region `static inline __attribute ( ( always_inline ) ) void glm_pickmatrix ( vec2 center , vec2 size , vec4 vp , mat4 dest )` |
| [`math\linear\glm_project`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/project.h#L109) | map object coordinates to window coordinates `static inline __attribute ( ( always_inline ) ) void glm_project ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glm_project_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/project.h#L131) | map object's z coordinate to window coordinates `static inline __attribute ( ( always_inline ) ) float glm_project_z ( vec3 v , mat4 m )` |
| [`math\linear\glm_unproject`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/project.h#L89) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `static inline __attribute ( ( always_inline ) ) void glm_unproject ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glm_unprojecti`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/project.h#L55) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `static inline __attribute ( ( always_inline ) ) void glm_unprojecti ( vec3 pos , mat4 invMat , vec4 vp , vec3 dest )` |

#### `cglm/quat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L179) | creates NEW quaternion with individual axis components `static inline __attribute ( ( always_inline ) ) void glm_quat ( versor q , float angle , float x , float y , float z )` |
| [`math\linear\glm_quat_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L349) | add (componentwise) two quaternions and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_quat_add ( versor p , versor q , versor dest )` |
| [`math\linear\glm_quat_angle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L420) | returns angle of quaternion `static inline __attribute ( ( always_inline ) ) float glm_quat_angle ( versor q )` |
| [`math\linear\glm_quat_axis`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L437) | `static inline __attribute ( ( always_inline ) ) void glm_quat_axis ( versor q , vec3 dest )` |
| [`math\linear\glm_quat_conjugate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L321) | `static inline __attribute ( ( always_inline ) ) void glm_quat_conjugate ( versor q , versor dest )` |
| [`math\linear\glm_quat_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L192) | copy quaternion to another one `static inline __attribute ( ( always_inline ) ) void glm_quat_copy ( versor q , versor dest )` |
| [`math\linear\glm_quat_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L309) | dot product of two quaternion `static inline __attribute ( ( always_inline ) ) float glm_quat_dot ( versor p , versor q )` |
| [`math\linear\glm_quat_for`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L819) | creates look rotation quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_for ( vec3 dir , vec3 up , versor dest )` |
| [`math\linear\glm_quat_forp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L844) | creates look rotation quaternion using source and destination positions p suffix stands for position `static inline __attribute ( ( always_inline ) ) void glm_quat_forp ( vec3 from , vec3 to , vec3 up , versor dest )` |
| [`math\linear\glm_quat_from_vecs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L205) | compute quaternion rotating vector A to vector B `static inline __attribute ( ( always_inline ) ) void glm_quat_from_vecs ( vec3 a , vec3 b , versor dest )` |
| [`math\linear\glm_quat_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L101) | makes given quat to identity `static inline __attribute ( ( always_inline ) ) void glm_quat_identity ( versor q )` |
| [`math\linear\glm_quat_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L116) | make given quaternion array's each element identity quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_identity_array ( versor * __restrict q , size_t count )` |
| [`math\linear\glm_quat_imag`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L385) | returns imaginary part of quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_imag ( versor q , vec3 dest )` |
| [`math\linear\glm_quat_imaglen`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L409) | returns length of imaginary part of quaternion `static inline __attribute ( ( always_inline ) ) float glm_quat_imaglen ( versor q )` |
| [`math\linear\glm_quat_imagn`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L398) | returns normalized imaginary part of quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_imagn ( versor q , vec3 dest )` |
| [`math\linear\glm_quat_init`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L136) | inits quaternion with raw values `static inline __attribute ( ( always_inline ) ) void glm_quat_init ( versor q , float x , float y , float z , float w )` |
| [`math\linear\glm_quat_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L334) | inverse of non-zero quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_inv ( versor q , versor dest )` |
| [`math\linear\glm_quat_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L659) | interpolates between two quaternions using linear interpolation (LERP) `static inline __attribute ( ( always_inline ) ) void glm_quat_lerp ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glm_quat_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L674) | interpolates between two quaternions using linear interpolation (LERP) `static inline __attribute ( ( always_inline ) ) void glm_quat_lerpc ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glm_quat_look`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L801) | creates view matrix using quaternion as camera orientation `static inline __attribute ( ( always_inline ) ) void glm_quat_look ( vec3 eye , versor ori , mat4 dest )` |
| [`math\linear\glm_quat_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L944) | Create quaternion from pointer `static inline __attribute ( ( always_inline ) ) void glm_quat_make ( const float * __restrict src , versor dest )` |
| [`math\linear\glm_quat_mat3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L578) | convert quaternion to mat3 `static inline __attribute ( ( always_inline ) ) void glm_quat_mat3 ( versor q , mat3 dest )` |
| [`math\linear\glm_quat_mat3t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L617) | convert quaternion to mat3 (transposed) `static inline __attribute ( ( always_inline ) ) void glm_quat_mat3t ( versor q , mat3 dest )` |
| [`math\linear\glm_quat_mat4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L484) | convert quaternion to mat4 `static inline __attribute ( ( always_inline ) ) void glm_quat_mat4 ( versor q , mat4 dest )` |
| [`math\linear\glm_quat_mat4t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L531) | convert quaternion to mat4 (transposed) `static inline __attribute ( ( always_inline ) ) void glm_quat_mat4t ( versor q , mat4 dest )` |
| [`math\linear\glm_quat_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L455) | multiplies two quaternion and stores result in dest this is also called Hamilton Product `static inline __attribute ( ( always_inline ) ) void glm_quat_mul ( versor p , versor q , versor dest )` |
| [`math\linear\glm_quat_nlerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L690) | interpolates between two quaternions taking the shortest rotation path using normalized linear interpolation (NLERP) `static inline __attribute ( ( always_inline ) ) void glm_quat_nlerp ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glm_quat_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L234) | returns norm (magnitude) of quaternion `static inline __attribute ( ( always_inline ) ) float glm_quat_norm ( versor q )` |
| [`math\linear\glm_quat_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L79) | `static inline __attribute ( ( always_inline ) ) void glm_quat_normalize ( versor q )` |
| [`math\linear\glm_quat_normalize_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L246) | normalize quaternion and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_quat_normalize_to ( versor q , versor dest )` |
| [`math\linear\glm_quat_real`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L373) | returns real part of quaternion `static inline __attribute ( ( always_inline ) ) float glm_quat_real ( versor q )` |
| [`math\linear\glm_quat_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L887) | rotate existing transform matrix using quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_rotate ( mat4 m , versor q , mat4 dest )` |
| [`math\linear\glm_quat_rotate_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L902) | rotate existing transform matrix using quaternion at pivot point `static inline __attribute ( ( always_inline ) ) void glm_quat_rotate_at ( mat4 m , versor q , vec3 pivot )` |
| [`math\linear\glm_quat_rotate_atm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L926) | rotate NEW transform matrix using quaternion at pivot point `static inline __attribute ( ( always_inline ) ) void glm_quat_rotate_atm ( mat4 m , versor q , vec3 pivot )` |
| [`math\linear\glm_quat_rotatev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L859) | rotate vector using using quaternion `static inline __attribute ( ( always_inline ) ) void glm_quat_rotatev ( versor q , vec3 v , vec3 dest )` |
| [`math\linear\glm_quat_slerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L712) | interpolates between two quaternions using spherical linear interpolation (SLERP) `static inline __attribute ( ( always_inline ) ) void glm_quat_slerp ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glm_quat_slerp_longest`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L757) | interpolates between two quaternions using spherical linear interpolation (SLERP) and always takes the long path `static inline __attribute ( ( always_inline ) ) void glm_quat_slerp_longest ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glm_quat_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L362) | subtract (componentwise) two quaternions and store result in dest `static inline __attribute ( ( always_inline ) ) void glm_quat_sub ( versor p , versor q , versor dest )` |
| [`math\linear\glm_quatv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/quat.h#L152) | creates NEW quaternion with axis vector `static inline __attribute ( ( always_inline ) ) void glm_quatv ( versor q , float angle , vec3 axis )` |

#### `cglm/ray.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ray_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ray.h#L168) | point using t by 𝐏(𝑡)=𝐀+𝑡𝐛 `static inline __attribute ( ( always_inline ) ) void glm_ray_at ( vec3 orig , vec3 dir , float t , vec3 point )` |
| [`math\linear\glm_ray_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ray.h#L104) | `static inline __attribute ( ( always_inline ) ) _Bool glm_ray_sphere ( vec3 origin , vec3 dir , vec4 s , float * __restrict t1 , float * __restrict t2 )` |
| [`math\linear\glm_ray_triangle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ray.h#L42) | Möller–Trumbore ray-triangle intersection algorithm `static inline __attribute ( ( always_inline ) ) _Bool glm_ray_triangle ( vec3 origin , vec3 direction , vec3 v0 , vec3 v1 , vec3 v2 , float * d )` |

#### `cglm/sphere.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_sphere_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/sphere.h#L60) | merges two spheres and creates a new one `static inline __attribute ( ( always_inline ) ) void glm_sphere_merge ( vec4 s1 , vec4 s2 , vec4 dest )` |
| [`math\linear\glm_sphere_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/sphere.h#L93) | check if sphere intersects with point `static inline __attribute ( ( always_inline ) ) _Bool glm_sphere_point ( vec4 s , vec3 point )` |
| [`math\linear\glm_sphere_radii`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/sphere.h#L30) | helper for getting sphere radius `static inline __attribute ( ( always_inline ) ) float glm_sphere_radii ( vec4 s )` |
| [`math\linear\glm_sphere_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/sphere.h#L81) | check if two sphere intersects `static inline __attribute ( ( always_inline ) ) _Bool glm_sphere_sphere ( vec4 s1 , vec4 s2 )` |
| [`math\linear\glm_sphere_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/sphere.h#L43) | apply transform to sphere, it is just wrapper for glm\_mat4\_mulv3 `static inline __attribute ( ( always_inline ) ) void glm_sphere_transform ( vec4 s , mat4 m , vec4 dest )` |

#### `cglm/struct/aabb2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_aabb2d_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/aabb2d.h#L30) | `CGLM_INLINE void glms_aabb2d_ ( transform ) ( vec2s aabb [ 2 ] , mat3s m , vec2s dest [ 2 ] )` |

#### `cglm/struct/affine-mat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_inv_tr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-mat.h#L86) | inverse orthonormal rotation + translation matrix (ridig-body) `static inline __attribute ( ( always_inline ) ) mat4s glms_inv_tr ( mat4s m )` |
| [`math\linear\glms_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-mat.h#L43) | this is similar to glms\_mat4\_mul but specialized to affine transform `static inline __attribute ( ( always_inline ) ) mat4s glms_mul ( mat4s m1 , mat4s m2 )` |
| [`math\linear\glms_mul_rot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-mat.h#L67) | this is similar to glm\_mat4\_mul but specialized to affine transform `static inline __attribute ( ( always_inline ) ) mat4s glms_mul_rot ( mat4s m1 , mat4s m2 )` |

#### `cglm/struct/affine-post.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_rotated`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L147) | rotate existing transform matrix around given axis by angle `static inline __attribute ( ( always_inline ) ) mat4s glms_rotated ( mat4s m , float angle , vec3s axis )` |
| [`math\linear\glms_rotated_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L164) | rotate existing transform around given axis by angle at given pivot point (rotation center) `static inline __attribute ( ( always_inline ) ) mat4s glms_rotated_at ( mat4s m , vec3s pivot , float angle , vec3s axis )` |
| [`math\linear\glms_rotated_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L99) | rotate existing transform matrix around X axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) mat4s glms_rotated_x ( mat4s m , float angle )` |
| [`math\linear\glms_rotated_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L115) | rotate existing transform matrix around Y axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) mat4s glms_rotated_y ( mat4s m , float angle )` |
| [`math\linear\glms_rotated_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L131) | rotate existing transform matrix around Z axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) mat4s glms_rotated_z ( mat4s m , float angle )` |
| [`math\linear\glms_spinned`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L179) | rotate existing transform matrix around given axis by angle around self (doesn't affected by position) `static inline __attribute ( ( always_inline ) ) mat4s glms_spinned ( mat4s m , float angle , vec3s axis )` |
| [`math\linear\glms_translated`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L42) | translate existing transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_translated ( mat4s m , vec3s v )` |
| [`math\linear\glms_translated_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L56) | translate existing transform matrix by x factor `static inline __attribute ( ( always_inline ) ) mat4s glms_translated_x ( mat4s m , float x )` |
| [`math\linear\glms_translated_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L70) | translate existing transform matrix by y factor `static inline __attribute ( ( always_inline ) ) mat4s glms_translated_y ( mat4s m , float y )` |
| [`math\linear\glms_translated_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-post.h#L84) | translate existing transform matrix by z factor `static inline __attribute ( ( always_inline ) ) mat4s glms_translated_z ( mat4s m , float z )` |

#### `cglm/struct/affine-pre.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L147) | rotate existing transform matrix around given axis by angle `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate ( mat4s m , float angle , vec3s axis )` |
| [`math\linear\glms_rotate_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L164) | rotate existing transform around given axis by angle at given pivot point (rotation center) `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate_at ( mat4s m , vec3s pivot , float angle , vec3s axis )` |
| [`math\linear\glms_rotate_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L99) | rotate existing transform matrix around X axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate_x ( mat4s m , float angle )` |
| [`math\linear\glms_rotate_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L115) | rotate existing transform matrix around Y axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate_y ( mat4s m , float angle )` |
| [`math\linear\glms_rotate_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L131) | rotate existing transform matrix around Z axis by angle and store result in dest `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate_z ( mat4s m , float angle )` |
| [`math\linear\glms_spin`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L179) | rotate existing transform matrix around given axis by angle around self (doesn't affected by position) `static inline __attribute ( ( always_inline ) ) mat4s glms_spin ( mat4s m , float angle , vec3s axis )` |
| [`math\linear\glms_translate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L42) | translate existing transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_translate ( mat4s m , vec3s v )` |
| [`math\linear\glms_translate_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L56) | translate existing transform matrix by x factor `static inline __attribute ( ( always_inline ) ) mat4s glms_translate_x ( mat4s m , float x )` |
| [`math\linear\glms_translate_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L70) | translate existing transform matrix by y factor `static inline __attribute ( ( always_inline ) ) mat4s glms_translate_y ( mat4s m , float y )` |
| [`math\linear\glms_translate_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine-pre.h#L84) | translate existing transform matrix by z factor `static inline __attribute ( ( always_inline ) ) mat4s glms_translate_z ( mat4s m , float z )` |

#### `cglm/struct/affine.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_decompose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L194) | decompose affine transform, TODO: extract shear factors. `static inline __attribute ( ( always_inline ) ) void glms_decompose ( mat4s m , vec4s * __restrict t , mat4s * __restrict r , vec3s * __restrict s )` |
| [`math\linear\glms_decompose_rs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L179) | decompose rotation matrix (mat4) and scale vector \[Sx, Sy, Sz\] DON'T pass projected matrix here `static inline __attribute ( ( always_inline ) ) void glms_decompose_rs ( mat4s m , mat4s * __restrict r , vec3s * __restrict s )` |
| [`math\linear\glms_decompose_scalev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L149) | `static inline __attribute ( ( always_inline ) ) vec3s glms_decompose_scalev ( mat4s m )` |
| [`math\linear\glms_rotate_atm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L135) | creates NEW rotation matrix by angle and axis at given point `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate_atm ( vec3s pivot , float angle , vec3s axis )` |
| [`math\linear\glms_rotate_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L114) | creates NEW rotation matrix by angle and axis `static inline __attribute ( ( always_inline ) ) mat4s glms_rotate_make ( float angle , vec3s axis )` |
| [`math\linear\glms_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L82) | scales existing transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_scale ( mat4s m , vec3s v )` |
| [`math\linear\glms_scale_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L66) | creates NEW scale matrix by v vector `static inline __attribute ( ( always_inline ) ) mat4s glms_scale_make ( vec3s v )` |
| [`math\linear\glms_scale_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L98) | applies uniform scale to existing transform matrix v = \[s, s, s\] and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_scale_uni ( mat4s m , float s )` |
| [`math\linear\glms_translate_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L52) | creates NEW translate transform matrix by v vector `static inline __attribute ( ( always_inline ) ) mat4s glms_translate_make ( vec3s v )` |
| [`math\linear\glms_uniscaled`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine.h#L165) | returns true if matrix is uniform scaled. `static inline __attribute ( ( always_inline ) ) _Bool glms_uniscaled ( mat4s m )` |

#### `cglm/struct/affine2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_rotate2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L158) | rotate existing 2d transform matrix around given axis by angle `static inline __attribute ( ( always_inline ) ) mat3s glms_rotate2d ( mat3s m , float angle )` |
| [`math\linear\glms_rotate2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L143) | creates NEW 2d rotation matrix by angle and axis `static inline __attribute ( ( always_inline ) ) mat3s glms_rotate2d_make ( float angle )` |
| [`math\linear\glms_rotate2d_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L172) | rotate existing 2d transform matrix around given axis by angle `static inline __attribute ( ( always_inline ) ) mat3s glms_rotate2d_to ( mat3s m , float angle )` |
| [`math\linear\glms_scale2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L112) | scales existing 2d transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat3s glms_scale2d ( mat3s m , vec2s v )` |
| [`math\linear\glms_scale2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L96) | creates NEW 2d scale matrix by v vector `static inline __attribute ( ( always_inline ) ) mat3s glms_scale2d_make ( vec2s v )` |
| [`math\linear\glms_scale2d_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L128) | applies uniform scale to existing 2d transform matrix v = \[s, s, s\] and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat3s glms_scale2d_uni ( mat3s m , float s )` |
| [`math\linear\glms_translate2d`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L41) | translate existing 2d transform matrix by v vector and stores result in same matrix `static inline __attribute ( ( always_inline ) ) mat3s glms_translate2d ( mat3s m , vec2s v )` |
| [`math\linear\glms_translate2d_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L82) | creates NEW translate 2d transform matrix by v vector `static inline __attribute ( ( always_inline ) ) mat3s glms_translate2d_make ( vec2s v )` |
| [`math\linear\glms_translate2d_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L55) | translate existing 2d transform matrix by x factor `static inline __attribute ( ( always_inline ) ) mat3s glms_translate2d_x ( mat3s m , float x )` |
| [`math\linear\glms_translate2d_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/affine2d.h#L69) | translate existing 2d transform matrix by y factor `static inline __attribute ( ( always_inline ) ) mat3s glms_translate2d_y ( mat3s m , float y )` |

#### `cglm/struct/box.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_aabb_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L30) | `CGLM_INLINE void glms_aabb_ ( transform ) ( vec3s box [ 2 ] , mat4s m , vec3s dest [ 2 ] )` |
| [`math\linear\glms_aabb_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L200) | `static inline __attribute ( ( always_inline ) ) _Bool glms_aabb_aabb ( vec3s box [ 2 ] , vec3s other [ 2 ] )` |
| [`math\linear\glms_aabb_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L188) | `static inline __attribute ( ( always_inline ) ) vec3s glms_aabb_center ( vec3s box [ 2 ] )` |
| [`math\linear\glms_aabb_contains`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L250) | `static inline __attribute ( ( always_inline ) ) _Bool glms_aabb_contains ( vec3s box [ 2 ] , vec3s other [ 2 ] )` |
| [`math\linear\glms_aabb_crop`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L75) | `static inline __attribute ( ( always_inline ) ) void glms_aabb_crop ( vec3s box [ 2 ] , vec3s cropBox [ 2 ] , vec3s dest [ 2 ] )` |
| [`math\linear\glms_aabb_crop_until`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L100) | `static inline __attribute ( ( always_inline ) ) void glms_aabb_crop_until ( vec3s box [ 2 ] , vec3s cropBox [ 2 ] , vec3s clampBox [ 2 ] , vec3s dest [ 2 ] )` |
| [`math\linear\glms_aabb_frustum`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L124) | `static inline __attribute ( ( always_inline ) ) _Bool glms_aabb_frustum ( vec3s box [ 2 ] , vec4s planes [ 6 ] )` |
| [`math\linear\glms_aabb_invalidate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L140) | `static inline __attribute ( ( always_inline ) ) void glms_aabb_invalidate ( vec3s box [ 2 ] )` |
| [`math\linear\glms_aabb_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L152) | `static inline __attribute ( ( always_inline ) ) _Bool glms_aabb_isvalid ( vec3s box [ 2 ] )` |
| [`math\linear\glms_aabb_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L51) | `static inline __attribute ( ( always_inline ) ) void glms_aabb_merge ( vec3s box1 [ 2 ] , vec3s box2 [ 2 ] , vec3s dest [ 2 ] )` |
| [`math\linear\glms_aabb_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L235) | `static inline __attribute ( ( always_inline ) ) _Bool glms_aabb_point ( vec3s box [ 2 ] , vec3s point )` |
| [`math\linear\glms_aabb_radius`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L176) | `static inline __attribute ( ( always_inline ) ) float glms_aabb_radius ( vec3s box [ 2 ] )` |
| [`math\linear\glms_aabb_size`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L165) | `static inline __attribute ( ( always_inline ) ) float glms_aabb_size ( vec3s box [ 2 ] )` |
| [`math\linear\glms_aabb_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L220) | `static inline __attribute ( ( always_inline ) ) _Bool glms_aabb_sphere ( vec3s box [ 2 ] , vec4s s )` |
| [`math\linear\glms_aabb_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L30) | `static inline __attribute ( ( always_inline ) ) void glms_aabb_transform ( vec3s box [ 2 ] , mat4s m , vec3s dest [ 2 ] )` |

#### `cglm/struct/cam.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_frustum`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L100) | set up perspective peprojection matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_frustum ( float left , float right , float bottom , float top , float nearZ , float farZ )` |
| [`math\linear\glms_look`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L387) | set up view matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_look ( vec3s eye , vec3s dir , vec3s up )` |
| [`math\linear\glms_look_anyup`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L411) | set up view matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_look_anyup ( vec3s eye , vec3s dir )` |
| [`math\linear\glms_lookat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L359) | set up view matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_lookat ( vec3s eye , vec3s center , vec3s up )` |
| [`math\linear\glms_ortho`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L127) | set up orthographic projection matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho ( float left , float right , float bottom , float top , float nearZ , float farZ )` |
| [`math\linear\glms_ortho_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L151) | set up orthographic projection matrix using bounding box `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_aabb ( vec3s box [ 2 ] )` |
| [`math\linear\glms_ortho_aabb_p`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L174) | set up orthographic projection matrix using bounding box `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_aabb_p ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_pz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L197) | set up orthographic projection matrix using bounding box `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_aabb_pz ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_default`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L217) | set up unit orthographic projection matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_default ( float aspect )` |
| [`math\linear\glms_ortho_default_s`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L238) | set up orthographic projection matrix with given CUBE size `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_default_s ( float aspect , float size )` |
| [`math\linear\glms_persp_aspect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L613) | returns aspect ratio of perspective projection `static inline __attribute ( ( always_inline ) ) float glms_persp_aspect ( mat4s proj )` |
| [`math\linear\glms_persp_decomp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L436) | decomposes frustum values of perspective projection. `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp ( mat4s proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_far`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L552) | decomposes far value of perspective projection. `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_far ( mat4s proj , float * __restrict farZ )` |
| [`math\linear\glms_persp_decomp_near`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L572) | decomposes near value of perspective projection. `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_near ( mat4s proj , float * __restrict nearZ )` |
| [`math\linear\glms_persp_decomp_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L482) | decomposes left and right values of perspective projection. x stands for x axis (left / right axis) `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_x ( mat4s proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L506) | decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis) `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_y ( mat4s proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glms_persp_decomp_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L530) | decomposes near and far values of perspective projection. z stands for z axis (near / far axis) `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_z ( mat4s proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glms_persp_decompv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L460) | decomposes frustum values of perspective projection. this makes easy to get all values at once `static inline __attribute ( ( always_inline ) ) void glms_persp_decompv ( mat4s proj , float dest [ 6 ] )` |
| [`math\linear\glms_persp_fovy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L594) | returns field of view angle along the Y-axis (in radians) `static inline __attribute ( ( always_inline ) ) float glms_persp_fovy ( mat4s proj )` |
| [`math\linear\glms_persp_move_far`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L287) | extend perspective projection matrix's far distance `static inline __attribute ( ( always_inline ) ) mat4s glms_persp_move_far ( mat4s proj , float deltaFar )` |
| [`math\linear\glms_persp_sizes`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L634) | returns sizes of near and far planes of perspective projection `static inline __attribute ( ( always_inline ) ) vec4s glms_persp_sizes ( mat4s proj , float fovy )` |
| [`math\linear\glms_perspective`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L261) | set up perspective projection matrix `static inline __attribute ( ( always_inline ) ) mat4s glms_perspective ( float fovy , float aspect , float nearZ , float farZ )` |
| [`math\linear\glms_perspective_default`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L308) | set up perspective projection matrix with default near/far and angle values `static inline __attribute ( ( always_inline ) ) mat4s glms_perspective_default ( float aspect )` |
| [`math\linear\glms_perspective_resize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/cam.h#L334) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized `static inline __attribute ( ( always_inline ) ) mat4s glms_perspective_resize ( mat4s proj , float aspect )` |

#### `cglm/struct/clipspace/ortho_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ortho_aabb_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_no.h#L65) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_lh_no ( vec3s box [ 2 ] )` |
| [`math\linear\glms_ortho_aabb_p_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_no.h#L88) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_p_lh_no ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_pz_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_no.h#L111) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_pz_lh_no ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_default_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_no.h#L131) | set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_ortho_default_lh_no ( float aspect )` |
| [`math\linear\glms_ortho_default_s_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_no.h#L148) | set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_ortho_default_s_lh_no ( float aspect , float size )` |
| [`math\linear\glms_ortho_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_no.h#L45) | set up orthographic projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_ortho_lh_no ( float left , float right , float bottom , float top , float nearZ , float farZ )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
