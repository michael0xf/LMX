# cglm — cglm/call/mat2x3.h … cglm/call/vec2.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/call/mat2x3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat2x3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L18) | `CGLM_EXPORT void glmc_mat2x3_copy ( mat2x3 src , mat2x3 dest )` |
| [`math\linear\glmc_mat2x3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L26) | `CGLM_EXPORT void glmc_mat2x3_make ( const float * __restrict src , mat2x3 dest )` |
| [`math\linear\glmc_mat2x3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L30) | `CGLM_EXPORT void glmc_mat2x3_mul ( mat2x3 m1 , mat3x2 m2 , mat3 dest )` |
| [`math\linear\glmc_mat2x3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L34) | `CGLM_EXPORT void glmc_mat2x3_mulv ( mat2x3 m , vec2 v , vec3 dest )` |
| [`math\linear\glmc_mat2x3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L42) | `CGLM_EXPORT void glmc_mat2x3_scale ( mat2x3 m , float s )` |
| [`math\linear\glmc_mat2x3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L38) | `CGLM_EXPORT void glmc_mat2x3_transpose ( mat2x3 src , mat3x2 dest )` |
| [`math\linear\glmc_mat2x3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x3.h#L22) | `CGLM_EXPORT void glmc_mat2x3_zero ( mat2x3 m )` |

#### `cglm/call/mat2x4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat2x4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L18) | `CGLM_EXPORT void glmc_mat2x4_copy ( mat2x4 src , mat2x4 dest )` |
| [`math\linear\glmc_mat2x4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L26) | `CGLM_EXPORT void glmc_mat2x4_make ( const float * __restrict src , mat2x4 dest )` |
| [`math\linear\glmc_mat2x4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L30) | `CGLM_EXPORT void glmc_mat2x4_mul ( mat2x4 m1 , mat4x2 m2 , mat4 dest )` |
| [`math\linear\glmc_mat2x4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L34) | `CGLM_EXPORT void glmc_mat2x4_mulv ( mat2x4 m , vec2 v , vec4 dest )` |
| [`math\linear\glmc_mat2x4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L42) | `CGLM_EXPORT void glmc_mat2x4_scale ( mat2x4 m , float s )` |
| [`math\linear\glmc_mat2x4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L38) | `CGLM_EXPORT void glmc_mat2x4_transpose ( mat2x4 src , mat4x2 dest )` |
| [`math\linear\glmc_mat2x4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2x4.h#L22) | `CGLM_EXPORT void glmc_mat2x4_zero ( mat2x4 m )` |

#### `cglm/call/mat3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L21) | `CGLM_EXPORT void glmc_mat3_copy ( mat3 mat , mat3 dest )` |
| [`math\linear\glmc_mat3_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L65) | `CGLM_EXPORT float glmc_mat3_det ( mat3 mat )` |
| [`math\linear\glmc_mat3_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L25) | `CGLM_EXPORT void glmc_mat3_identity ( mat3 mat )` |
| [`math\linear\glmc_mat3_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L33) | `CGLM_EXPORT void glmc_mat3_identity_array ( mat3 * __restrict mat , size_t count )` |
| [`math\linear\glmc_mat3_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L69) | `CGLM_EXPORT void glmc_mat3_inv ( mat3 mat , mat3 dest )` |
| [`math\linear\glmc_mat3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L85) | `CGLM_EXPORT void glmc_mat3_make ( const float * __restrict src , mat3 dest )` |
| [`math\linear\glmc_mat3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L37) | `CGLM_EXPORT void glmc_mat3_mul ( mat3 m1 , mat3 m2 , mat3 dest )` |
| [`math\linear\glmc_mat3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L49) | `CGLM_EXPORT void glmc_mat3_mulv ( mat3 m , vec3 v , vec3 dest )` |
| [`math\linear\glmc_mat3_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L57) | `CGLM_EXPORT void glmc_mat3_quat ( mat3 m , versor dest )` |
| [`math\linear\glmc_mat3_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L81) | `CGLM_EXPORT float glmc_mat3_rmc ( vec3 r , mat3 m , vec3 c )` |
| [`math\linear\glmc_mat3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L61) | `CGLM_EXPORT void glmc_mat3_scale ( mat3 m , float s )` |
| [`math\linear\glmc_mat3_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L73) | `CGLM_EXPORT void glmc_mat3_swap_col ( mat3 mat , int col1 , int col2 )` |
| [`math\linear\glmc_mat3_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L77) | `CGLM_EXPORT void glmc_mat3_swap_row ( mat3 mat , int row1 , int row2 )` |
| [`math\linear\glmc_mat3_textrans`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L89) | `CGLM_EXPORT void glmc_mat3_textrans ( float sx , float sy , float rot , float tx , float ty , mat3 dest )` |
| [`math\linear\glmc_mat3_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L53) | `CGLM_EXPORT float glmc_mat3_trace ( mat3 m )` |
| [`math\linear\glmc_mat3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L45) | `CGLM_EXPORT void glmc_mat3_transpose ( mat3 m )` |
| [`math\linear\glmc_mat3_transpose_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L41) | `CGLM_EXPORT void glmc_mat3_transpose_to ( mat3 m , mat3 dest )` |
| [`math\linear\glmc_mat3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3.h#L29) | `CGLM_EXPORT void glmc_mat3_zero ( mat3 mat )` |

#### `cglm/call/mat3x2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat3x2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L18) | `CGLM_EXPORT void glmc_mat3x2_copy ( mat3x2 src , mat3x2 dest )` |
| [`math\linear\glmc_mat3x2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L26) | `CGLM_EXPORT void glmc_mat3x2_make ( const float * __restrict src , mat3x2 dest )` |
| [`math\linear\glmc_mat3x2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L30) | `CGLM_EXPORT void glmc_mat3x2_mul ( mat3x2 m1 , mat2x3 m2 , mat2 dest )` |
| [`math\linear\glmc_mat3x2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L34) | `CGLM_EXPORT void glmc_mat3x2_mulv ( mat3x2 m , vec3 v , vec2 dest )` |
| [`math\linear\glmc_mat3x2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L42) | `CGLM_EXPORT void glmc_mat3x2_scale ( mat3x2 m , float s )` |
| [`math\linear\glmc_mat3x2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L38) | `CGLM_EXPORT void glmc_mat3x2_transpose ( mat3x2 src , mat2x3 dest )` |
| [`math\linear\glmc_mat3x2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x2.h#L22) | `CGLM_EXPORT void glmc_mat3x2_zero ( mat3x2 m )` |

#### `cglm/call/mat3x4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat3x4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L18) | `CGLM_EXPORT void glmc_mat3x4_copy ( mat3x4 src , mat3x4 dest )` |
| [`math\linear\glmc_mat3x4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L26) | `CGLM_EXPORT void glmc_mat3x4_make ( const float * __restrict src , mat3x4 dest )` |
| [`math\linear\glmc_mat3x4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L30) | `CGLM_EXPORT void glmc_mat3x4_mul ( mat3x4 m1 , mat4x3 m2 , mat4 dest )` |
| [`math\linear\glmc_mat3x4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L34) | `CGLM_EXPORT void glmc_mat3x4_mulv ( mat3x4 m , vec3 v , vec4 dest )` |
| [`math\linear\glmc_mat3x4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L42) | `CGLM_EXPORT void glmc_mat3x4_scale ( mat3x4 m , float s )` |
| [`math\linear\glmc_mat3x4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L38) | `CGLM_EXPORT void glmc_mat3x4_transpose ( mat3x4 src , mat4x3 dest )` |
| [`math\linear\glmc_mat3x4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat3x4.h#L22) | `CGLM_EXPORT void glmc_mat3x4_zero ( mat3x4 m )` |

#### `cglm/call/mat4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L26) | `CGLM_EXPORT void glmc_mat4_copy ( mat4 mat , mat4 dest )` |
| [`math\linear\glmc_mat4_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L98) | `CGLM_EXPORT float glmc_mat4_det ( mat4 mat )` |
| [`math\linear\glmc_mat4_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L30) | `CGLM_EXPORT void glmc_mat4_identity ( mat4 mat )` |
| [`math\linear\glmc_mat4_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L34) | `CGLM_EXPORT void glmc_mat4_identity_array ( mat4 * __restrict mat , size_t count )` |
| [`math\linear\glmc_mat4_ins3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L50) | `CGLM_EXPORT void glmc_mat4_ins3 ( mat3 mat , mat4 dest )` |
| [`math\linear\glmc_mat4_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L102) | `CGLM_EXPORT void glmc_mat4_inv ( mat4 mat , mat4 dest )` |
| [`math\linear\glmc_mat4_inv_fast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L110) | `CGLM_EXPORT void glmc_mat4_inv_fast ( mat4 mat , mat4 dest )` |
| [`math\linear\glmc_mat4_inv_precise`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L106) | `CGLM_EXPORT void glmc_mat4_inv_precise ( mat4 mat , mat4 dest )` |
| [`math\linear\glmc_mat4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L126) | `CGLM_EXPORT void glmc_mat4_make ( const float * __restrict src , mat4 dest )` |
| [`math\linear\glmc_mat4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L54) | `CGLM_EXPORT void glmc_mat4_mul ( mat4 m1 , mat4 m2 , mat4 dest )` |
| [`math\linear\glmc_mat4_mulN`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L58) | `CGLM_EXPORT void glmc_mat4_mulN ( mat4 * __restrict matrices [ ] , uint32_t len , mat4 dest )` |
| [`math\linear\glmc_mat4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L62) | `CGLM_EXPORT void glmc_mat4_mulv ( mat4 m , vec4 v , vec4 dest )` |
| [`math\linear\glmc_mat4_mulv3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L66) | `CGLM_EXPORT void glmc_mat4_mulv3 ( mat4 m , vec3 v , float last , vec3 dest )` |
| [`math\linear\glmc_mat4_pick3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L42) | `CGLM_EXPORT void glmc_mat4_pick3 ( mat4 mat , mat3 dest )` |
| [`math\linear\glmc_mat4_pick3t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L46) | `CGLM_EXPORT void glmc_mat4_pick3t ( mat4 mat , mat3 dest )` |
| [`math\linear\glmc_mat4_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L78) | `CGLM_EXPORT void glmc_mat4_quat ( mat4 m , versor dest )` |
| [`math\linear\glmc_mat4_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L122) | `CGLM_EXPORT float glmc_mat4_rmc ( vec4 r , mat4 m , vec4 c )` |
| [`math\linear\glmc_mat4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L94) | `CGLM_EXPORT void glmc_mat4_scale ( mat4 m , float s )` |
| [`math\linear\glmc_mat4_scale_p`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L90) | `CGLM_EXPORT void glmc_mat4_scale_p ( mat4 m , float s )` |
| [`math\linear\glmc_mat4_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L114) | `CGLM_EXPORT void glmc_mat4_swap_col ( mat4 mat , int col1 , int col2 )` |
| [`math\linear\glmc_mat4_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L118) | `CGLM_EXPORT void glmc_mat4_swap_row ( mat4 mat , int row1 , int row2 )` |
| [`math\linear\glmc_mat4_textrans`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L130) | `CGLM_EXPORT void glmc_mat4_textrans ( float sx , float sy , float rot , float tx , float ty , mat4 dest )` |
| [`math\linear\glmc_mat4_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L70) | `CGLM_EXPORT float glmc_mat4_trace ( mat4 m )` |
| [`math\linear\glmc_mat4_trace3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L74) | `CGLM_EXPORT float glmc_mat4_trace3 ( mat4 m )` |
| [`math\linear\glmc_mat4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L86) | `CGLM_EXPORT void glmc_mat4_transpose ( mat4 m )` |
| [`math\linear\glmc_mat4_transpose_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L82) | `CGLM_EXPORT void glmc_mat4_transpose_to ( mat4 m , mat4 dest )` |
| [`math\linear\glmc_mat4_ucopy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L22) | `CGLM_EXPORT void glmc_mat4_ucopy ( mat4 mat , mat4 dest )` |
| [`math\linear\glmc_mat4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4.h#L38) | `CGLM_EXPORT void glmc_mat4_zero ( mat4 mat )` |

#### `cglm/call/mat4x2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat4x2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L18) | `CGLM_EXPORT void glmc_mat4x2_copy ( mat4x2 src , mat4x2 dest )` |
| [`math\linear\glmc_mat4x2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L26) | `CGLM_EXPORT void glmc_mat4x2_make ( const float * __restrict src , mat4x2 dest )` |
| [`math\linear\glmc_mat4x2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L30) | `CGLM_EXPORT void glmc_mat4x2_mul ( mat4x2 m1 , mat2x4 m2 , mat2 dest )` |
| [`math\linear\glmc_mat4x2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L34) | `CGLM_EXPORT void glmc_mat4x2_mulv ( mat4x2 m , vec4 v , vec2 dest )` |
| [`math\linear\glmc_mat4x2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L42) | `CGLM_EXPORT void glmc_mat4x2_scale ( mat4x2 m , float s )` |
| [`math\linear\glmc_mat4x2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L38) | `CGLM_EXPORT void glmc_mat4x2_transpose ( mat4x2 src , mat2x4 dest )` |
| [`math\linear\glmc_mat4x2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x2.h#L22) | `CGLM_EXPORT void glmc_mat4x2_zero ( mat4x2 m )` |

#### `cglm/call/mat4x3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat4x3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L18) | `CGLM_EXPORT void glmc_mat4x3_copy ( mat4x3 src , mat4x3 dest )` |
| [`math\linear\glmc_mat4x3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L26) | `CGLM_EXPORT void glmc_mat4x3_make ( const float * __restrict src , mat4x3 dest )` |
| [`math\linear\glmc_mat4x3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L30) | `CGLM_EXPORT void glmc_mat4x3_mul ( mat4x3 m1 , mat3x4 m2 , mat3 dest )` |
| [`math\linear\glmc_mat4x3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L34) | `CGLM_EXPORT void glmc_mat4x3_mulv ( mat4x3 m , vec4 v , vec3 dest )` |
| [`math\linear\glmc_mat4x3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L42) | `CGLM_EXPORT void glmc_mat4x3_scale ( mat4x3 m , float s )` |
| [`math\linear\glmc_mat4x3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L38) | `CGLM_EXPORT void glmc_mat4x3_transpose ( mat4x3 src , mat3x4 dest )` |
| [`math\linear\glmc_mat4x3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat4x3.h#L22) | `CGLM_EXPORT void glmc_mat4x3_zero ( mat4x3 m )` |

#### `cglm/call/noise.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_perlin_vec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/noise.h#L26) | `CGLM_EXPORT float glmc_perlin_vec2 ( vec2 point )` |
| [`math\linear\glmc_perlin_vec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/noise.h#L22) | `CGLM_EXPORT float glmc_perlin_vec3 ( vec3 point )` |
| [`math\linear\glmc_perlin_vec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/noise.h#L18) | `CGLM_EXPORT float glmc_perlin_vec4 ( vec4 point )` |

#### `cglm/call/plane.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_plane_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/plane.h#L18) | `CGLM_EXPORT void glmc_plane_normalize ( vec4 plane )` |

#### `cglm/call/project.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_pickmatrix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/project.h#L34) | `CGLM_EXPORT void glmc_pickmatrix ( vec2 center , vec2 size , vec4 vp , mat4 dest )` |
| [`math\linear\glmc_project`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/project.h#L26) | `CGLM_EXPORT void glmc_project ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glmc_project_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/project.h#L30) | `CGLM_EXPORT float glmc_project_z ( vec3 pos , mat4 m )` |
| [`math\linear\glmc_unproject`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/project.h#L22) | `CGLM_EXPORT void glmc_unproject ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glmc_unprojecti`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/project.h#L18) | `CGLM_EXPORT void glmc_unprojecti ( vec3 pos , mat4 invMat , vec4 vp , vec3 dest )` |

#### `cglm/call/quat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L30) | `CGLM_EXPORT void glmc_quat ( versor q , float angle , float x , float y , float z )` |
| [`math\linear\glmc_quat_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L70) | `CGLM_EXPORT void glmc_quat_add ( versor p , versor q , versor dest )` |
| [`math\linear\glmc_quat_angle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L94) | `CGLM_EXPORT float glmc_quat_angle ( versor q )` |
| [`math\linear\glmc_quat_axis`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L98) | `CGLM_EXPORT void glmc_quat_axis ( versor q , vec3 dest )` |
| [`math\linear\glmc_quat_conjugate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L62) | `CGLM_EXPORT void glmc_quat_conjugate ( versor q , versor dest )` |
| [`math\linear\glmc_quat_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L38) | `CGLM_EXPORT void glmc_quat_copy ( versor q , versor dest )` |
| [`math\linear\glmc_quat_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L58) | `CGLM_EXPORT float glmc_quat_dot ( versor p , versor q )` |
| [`math\linear\glmc_quat_for`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L146) | `CGLM_EXPORT void glmc_quat_for ( vec3 dir , vec3 up , versor dest )` |
| [`math\linear\glmc_quat_forp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L150) | `CGLM_EXPORT void glmc_quat_forp ( vec3 from , vec3 to , vec3 up , versor dest )` |
| [`math\linear\glmc_quat_from_vecs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L42) | `CGLM_EXPORT void glmc_quat_from_vecs ( vec3 a , vec3 b , versor dest )` |
| [`math\linear\glmc_quat_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L18) | `CGLM_EXPORT void glmc_quat_identity ( versor q )` |
| [`math\linear\glmc_quat_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L22) | `CGLM_EXPORT void glmc_quat_identity_array ( versor * __restrict q , size_t count )` |
| [`math\linear\glmc_quat_imag`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L82) | `CGLM_EXPORT void glmc_quat_imag ( versor q , vec3 dest )` |
| [`math\linear\glmc_quat_imaglen`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L90) | `CGLM_EXPORT float glmc_quat_imaglen ( versor q )` |
| [`math\linear\glmc_quat_imagn`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L86) | `CGLM_EXPORT void glmc_quat_imagn ( versor q , vec3 dest )` |
| [`math\linear\glmc_quat_init`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L26) | `CGLM_EXPORT void glmc_quat_init ( versor q , float x , float y , float z , float w )` |
| [`math\linear\glmc_quat_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L66) | `CGLM_EXPORT void glmc_quat_inv ( versor q , versor dest )` |
| [`math\linear\glmc_quat_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L122) | `CGLM_EXPORT void glmc_quat_lerp ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glmc_quat_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L126) | `CGLM_EXPORT void glmc_quat_lerpc ( versor from , versor to , float t , versor dest )` |
| [`math\linear\glmc_quat_look`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L142) | `CGLM_EXPORT void glmc_quat_look ( vec3 eye , versor ori , mat4 dest )` |
| [`math\linear\glmc_quat_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L170) | `CGLM_EXPORT void glmc_quat_make ( const float * __restrict src , versor dest )` |
| [`math\linear\glmc_quat_mat3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L114) | `CGLM_EXPORT void glmc_quat_mat3 ( versor q , mat3 dest )` |
| [`math\linear\glmc_quat_mat3t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L118) | `CGLM_EXPORT void glmc_quat_mat3t ( versor q , mat3 dest )` |
| [`math\linear\glmc_quat_mat4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L106) | `CGLM_EXPORT void glmc_quat_mat4 ( versor q , mat4 dest )` |
| [`math\linear\glmc_quat_mat4t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L110) | `CGLM_EXPORT void glmc_quat_mat4t ( versor q , mat4 dest )` |
| [`math\linear\glmc_quat_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L102) | `CGLM_EXPORT void glmc_quat_mul ( versor p , versor q , versor dest )` |
| [`math\linear\glmc_quat_nlerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L130) | `CGLM_EXPORT void glmc_quat_nlerp ( versor q , versor r , float t , versor dest )` |
| [`math\linear\glmc_quat_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L46) | `CGLM_EXPORT float glmc_quat_norm ( versor q )` |
| [`math\linear\glmc_quat_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L54) | `CGLM_EXPORT void glmc_quat_normalize ( versor q )` |
| [`math\linear\glmc_quat_normalize_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L50) | `CGLM_EXPORT void glmc_quat_normalize_to ( versor q , versor dest )` |
| [`math\linear\glmc_quat_real`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L78) | `CGLM_EXPORT float glmc_quat_real ( versor q )` |
| [`math\linear\glmc_quat_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L158) | `CGLM_EXPORT void glmc_quat_rotate ( mat4 m , versor q , mat4 dest )` |
| [`math\linear\glmc_quat_rotate_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L162) | `CGLM_EXPORT void glmc_quat_rotate_at ( mat4 model , versor q , vec3 pivot )` |
| [`math\linear\glmc_quat_rotate_atm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L166) | `CGLM_EXPORT void glmc_quat_rotate_atm ( mat4 m , versor q , vec3 pivot )` |
| [`math\linear\glmc_quat_rotatev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L154) | `CGLM_EXPORT void glmc_quat_rotatev ( versor from , vec3 to , vec3 dest )` |
| [`math\linear\glmc_quat_slerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L134) | `CGLM_EXPORT void glmc_quat_slerp ( versor q , versor r , float t , versor dest )` |
| [`math\linear\glmc_quat_slerp_longest`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L138) | `CGLM_EXPORT void glmc_quat_slerp_longest ( versor q , versor r , float t , versor dest )` |
| [`math\linear\glmc_quat_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L74) | `CGLM_EXPORT void glmc_quat_sub ( versor p , versor q , versor dest )` |
| [`math\linear\glmc_quatv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/quat.h#L34) | `CGLM_EXPORT void glmc_quatv ( versor q , float angle , vec3 axis )` |

#### `cglm/call/ray.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ray_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ray.h#L35) | `CGLM_EXPORT void glmc_ray_at ( vec3 orig , vec3 dir , float t , vec3 point )` |
| [`math\linear\glmc_ray_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ray.h#L27) | `CGLM_EXPORT bool glmc_ray_sphere ( vec3 origin , vec3 dir , vec4 s , float * __restrict t1 , float * __restrict t2 )` |
| [`math\linear\glmc_ray_triangle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ray.h#L18) | `CGLM_EXPORT bool glmc_ray_triangle ( vec3 origin , vec3 direction , vec3 v0 , vec3 v1 , vec3 v2 , float * d )` |

#### `cglm/call/sphere.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_sphere_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/sphere.h#L26) | `CGLM_EXPORT void glmc_sphere_merge ( vec4 s1 , vec4 s2 , vec4 dest )` |
| [`math\linear\glmc_sphere_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/sphere.h#L34) | `CGLM_EXPORT bool glmc_sphere_point ( vec4 s , vec3 point )` |
| [`math\linear\glmc_sphere_radii`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/sphere.h#L18) | `CGLM_EXPORT float glmc_sphere_radii ( vec4 s )` |
| [`math\linear\glmc_sphere_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/sphere.h#L30) | `CGLM_EXPORT bool glmc_sphere_sphere ( vec4 s1 , vec4 s2 )` |
| [`math\linear\glmc_sphere_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/sphere.h#L22) | `CGLM_EXPORT void glmc_sphere_transform ( vec4 s , mat4 m , vec4 dest )` |

#### `cglm/call/vec2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_vec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L18) | `CGLM_EXPORT void glmc_vec2 ( float * __restrict v , vec2 dest )` |
| [`math\linear\glmc_vec2_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L190) | `CGLM_EXPORT void glmc_vec2_abs ( vec2 v , vec2 dest )` |
| [`math\linear\glmc_vec2_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L62) | `CGLM_EXPORT void glmc_vec2_add ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L98) | `CGLM_EXPORT void glmc_vec2_addadd ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L66) | `CGLM_EXPORT void glmc_vec2_adds ( vec2 v , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L126) | `CGLM_EXPORT void glmc_vec2_addsub ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L166) | `CGLM_EXPORT void glmc_vec2_center ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L186) | `CGLM_EXPORT void glmc_vec2_clamp ( vec2 v , float minval , float maxval )` |
| [`math\linear\glmc_vec2_complex_conjugate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L234) | `CGLM_EXPORT void glmc_vec2_complex_conjugate ( vec2 a , vec2 dest )` |
| [`math\linear\glmc_vec2_complex_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L230) | `CGLM_EXPORT void glmc_vec2_complex_div ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_complex_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L226) | `CGLM_EXPORT void glmc_vec2_complex_mul ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L34) | `CGLM_EXPORT void glmc_vec2_copy ( vec2 a , vec2 dest )` |
| [`math\linear\glmc_vec2_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L50) | `CGLM_EXPORT float glmc_vec2_cross ( vec2 a , vec2 b )` |
| [`math\linear\glmc_vec2_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L174) | `CGLM_EXPORT float glmc_vec2_distance ( vec2 a , vec2 b )` |
| [`math\linear\glmc_vec2_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L170) | `CGLM_EXPORT float glmc_vec2_distance2 ( vec2 a , vec2 b )` |
| [`math\linear\glmc_vec2_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L90) | `CGLM_EXPORT void glmc_vec2_div ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L94) | `CGLM_EXPORT void glmc_vec2_divs ( vec2 v , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L46) | `CGLM_EXPORT float glmc_vec2_dot ( vec2 a , vec2 b )` |
| [`math\linear\glmc_vec2_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L26) | `CGLM_EXPORT bool glmc_vec2_eq ( vec2 v , float val )` |
| [`math\linear\glmc_vec2_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L30) | `CGLM_EXPORT bool glmc_vec2_eqv ( vec2 a , vec2 b )` |
| [`math\linear\glmc_vec2_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L22) | `CGLM_EXPORT void glmc_vec2_fill ( vec2 v , float val )` |
| [`math\linear\glmc_vec2_floor`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L198) | `CGLM_EXPORT void glmc_vec2_floor ( vec2 v , vec2 dest )` |
| [`math\linear\glmc_vec2_fract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L194) | `CGLM_EXPORT void glmc_vec2_fract ( vec2 v , vec2 dest )` |
| [`math\linear\glmc_vec2_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L210) | `CGLM_EXPORT void glmc_vec2_lerp ( vec2 from , vec2 to , float t , vec2 dest )` |
| [`math\linear\glmc_vec2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L238) | `CGLM_EXPORT void glmc_vec2_make ( const float * __restrict src , vec2 dest )` |
| [`math\linear\glmc_vec2_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L114) | `CGLM_EXPORT void glmc_vec2_maxadd ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L138) | `CGLM_EXPORT void glmc_vec2_maxsub ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L178) | `CGLM_EXPORT void glmc_vec2_maxv ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L118) | `CGLM_EXPORT void glmc_vec2_minadd ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L142) | `CGLM_EXPORT void glmc_vec2_minsub ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L182) | `CGLM_EXPORT void glmc_vec2_minv ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_mods`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L202) | `CGLM_EXPORT void glmc_vec2_mods ( vec2 v , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L78) | `CGLM_EXPORT void glmc_vec2_mul ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L106) | `CGLM_EXPORT void glmc_vec2_muladd ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L110) | `CGLM_EXPORT void glmc_vec2_muladds ( vec2 a , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L130) | `CGLM_EXPORT void glmc_vec2_mulsub ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L134) | `CGLM_EXPORT void glmc_vec2_mulsubs ( vec2 a , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_negate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L150) | `CGLM_EXPORT void glmc_vec2_negate ( vec2 v )` |
| [`math\linear\glmc_vec2_negate_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L146) | `CGLM_EXPORT void glmc_vec2_negate_to ( vec2 v , vec2 dest )` |
| [`math\linear\glmc_vec2_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L58) | `CGLM_EXPORT float glmc_vec2_norm ( vec2 v )` |
| [`math\linear\glmc_vec2_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L54) | `CGLM_EXPORT float glmc_vec2_norm2 ( vec2 v )` |
| [`math\linear\glmc_vec2_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L154) | `CGLM_EXPORT void glmc_vec2_normalize ( vec2 v )` |
| [`math\linear\glmc_vec2_normalize_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L158) | `CGLM_EXPORT void glmc_vec2_normalize_to ( vec2 v , vec2 dest )` |
| [`math\linear\glmc_vec2_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L42) | `CGLM_EXPORT void glmc_vec2_one ( vec2 v )` |
| [`math\linear\glmc_vec2_reflect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L242) | `CGLM_EXPORT void glmc_vec2_reflect ( vec2 v , vec2 n , vec2 dest )` |
| [`math\linear\glmc_vec2_refract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L246) | `CGLM_EXPORT bool glmc_vec2_refract ( vec2 v , vec2 n , float eta , vec2 dest )` |
| [`math\linear\glmc_vec2_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L162) | `CGLM_EXPORT void glmc_vec2_rotate ( vec2 v , float angle , vec2 dest )` |
| [`math\linear\glmc_vec2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L82) | `CGLM_EXPORT void glmc_vec2_scale ( vec2 v , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_scale_as`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L86) | `CGLM_EXPORT void glmc_vec2_scale_as ( vec2 v , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L214) | `CGLM_EXPORT void glmc_vec2_step ( vec2 edge , vec2 x , vec2 dest )` |
| [`math\linear\glmc_vec2_stepr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L222) | `CGLM_EXPORT void glmc_vec2_stepr ( vec2 edge , float x , vec2 dest )` |
| [`math\linear\glmc_vec2_steps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L218) | `CGLM_EXPORT void glmc_vec2_steps ( float edge , vec2 x , vec2 dest )` |
| [`math\linear\glmc_vec2_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L70) | `CGLM_EXPORT void glmc_vec2_sub ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L102) | `CGLM_EXPORT void glmc_vec2_subadd ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L74) | `CGLM_EXPORT void glmc_vec2_subs ( vec2 v , float s , vec2 dest )` |
| [`math\linear\glmc_vec2_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L122) | `CGLM_EXPORT void glmc_vec2_subsub ( vec2 a , vec2 b , vec2 dest )` |
| [`math\linear\glmc_vec2_swap`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L250) | `CGLM_EXPORT void glmc_vec2_swap ( vec2 a , vec2 b )` |
| [`math\linear\glmc_vec2_swizzle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L206) | `CGLM_EXPORT void glmc_vec2_swizzle ( vec2 v , int mask , vec2 dest )` |
| [`math\linear\glmc_vec2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec2.h#L38) | `CGLM_EXPORT void glmc_vec2_zero ( vec2 v )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
