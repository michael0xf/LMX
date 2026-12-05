# cglm — cglm/struct/ivec4.h … cglm/struct/vec2-ext.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/struct/ivec4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ivec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L75) | init ivec4 using ivec3 `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4 ( ivec3s v3 , int last )` |
| [`math\linear\glms_ivec4_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L90) | `CGLM_INLINE void glms_ivec4_ ( pack ) ( ivec4s dst [ ] , ivec4 src [ ] , size_t len )` |
| [`math\linear\glms_ivec4_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L582) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_abs ( ivec4s v )` |
| [`math\linear\glms_ivec4_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L150) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_add ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L243) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_addadd ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L260) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_addadds ( ivec4s a , int s , ivec4s dest )` |
| [`math\linear\glms_ivec4_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L165) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_adds ( ivec4s v , int s )` |
| [`math\linear\glms_ivec4_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L413) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_addsub ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L430) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_addsubs ( ivec4s a , int s , ivec4s dest )` |
| [`math\linear\glms_ivec4_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L569) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_clamp ( ivec4s v , int minVal , int maxVal )` |
| [`math\linear\glms_ivec4_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L525) | `static inline __attribute ( ( always_inline ) ) float glms_ivec4_distance ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L512) | `static inline __attribute ( ( always_inline ) ) int glms_ivec4_distance2 ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L345) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_maxadd ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L481) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_maxsub ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L538) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_maxv ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L362) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_minadd ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L498) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_minsub ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L553) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_minv ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L210) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_mul ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L311) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_muladd ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L328) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_muladds ( ivec4s a , int s , ivec4s dest )` |
| [`math\linear\glms_ivec4_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L447) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_mulsub ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L464) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_mulsubs ( ivec4s a , int s , ivec4s dest )` |
| [`math\linear\glms_ivec4_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L135) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_one ( void )` |
| [`math\linear\glms_ivec4_pack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L90) | `static inline __attribute ( ( always_inline ) ) void glms_ivec4_pack ( ivec4s dst [ ] , ivec4 src [ ] , size_t len )` |
| [`math\linear\glms_ivec4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L225) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_scale ( ivec4s v , int s )` |
| [`math\linear\glms_ivec4_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L180) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_sub ( ivec4s a , ivec4s b )` |
| [`math\linear\glms_ivec4_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L277) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_subadd ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L294) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_subadds ( ivec4s a , int s , ivec4s dest )` |
| [`math\linear\glms_ivec4_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L195) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_subs ( ivec4s v , int s )` |
| [`math\linear\glms_ivec4_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L379) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_subsub ( ivec4s a , ivec4s b , ivec4s dest )` |
| [`math\linear\glms_ivec4_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L396) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_subsubs ( ivec4s a , int s , ivec4s dest )` |
| [`math\linear\glms_ivec4_unpack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L107) | `static inline __attribute ( ( always_inline ) ) void glms_ivec4_unpack ( ivec4 dst [ ] , ivec4s src [ ] , size_t len )` |
| [`math\linear\glms_ivec4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec4.h#L122) | `static inline __attribute ( ( always_inline ) ) ivec4s glms_ivec4_zero ( void )` |

#### `cglm/struct/mat2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat2_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L57) | `CGLM_INLINE mat2s glms_mat2_ ( make ) ( const float * __restrict src )` |
| [`math\linear\glms_mat2_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L234) | `static inline __attribute ( ( always_inline ) ) float glms_mat2_det ( mat2s m )` |
| [`math\linear\glms_mat2_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L81) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_identity ( void )` |
| [`math\linear\glms_mat2_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L95) | `static inline __attribute ( ( always_inline ) ) void glms_mat2_identity_array ( mat2s * __restrict mats , size_t count )` |
| [`math\linear\glms_mat2_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L189) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_inv ( mat2s m )` |
| [`math\linear\glms_mat2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L57) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_make ( const float * __restrict src )` |
| [`math\linear\glms_mat2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L133) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_mul ( mat2s m1 , mat2s m2 )` |
| [`math\linear\glms_mat2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L148) | `static inline __attribute ( ( always_inline ) ) vec2s glms_mat2_mulv ( mat2s m , vec2s v )` |
| [`math\linear\glms_mat2_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L270) | `static inline __attribute ( ( always_inline ) ) float glms_mat2_rmc ( vec2s r , mat2s m , vec2s c )` |
| [`math\linear\glms_mat2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L176) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_scale ( mat2s m , float s )` |
| [`math\linear\glms_mat2_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L205) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_swap_col ( mat2s mat , int col1 , int col2 )` |
| [`math\linear\glms_mat2_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L220) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_swap_row ( mat2s mat , int row1 , int row2 )` |
| [`math\linear\glms_mat2_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L250) | `static inline __attribute ( ( always_inline ) ) float glms_mat2_trace ( mat2s m )` |
| [`math\linear\glms_mat2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L162) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_transpose ( mat2s m )` |
| [`math\linear\glms_mat2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2.h#L111) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat2_zero ( void )` |

#### `cglm/struct/mat2x3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat2x3_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L44) | `CGLM_INLINE mat2x3s glms_mat2x3_ ( zero ) ( void )` |
| [`math\linear\glms_mat2x3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L58) | `static inline __attribute ( ( always_inline ) ) mat2x3s glms_mat2x3_make ( const float * __restrict src )` |
| [`math\linear\glms_mat2x3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L77) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat2x3_mul ( mat2x3s m1 , mat3x2s m2 )` |
| [`math\linear\glms_mat2x3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L92) | `static inline __attribute ( ( always_inline ) ) vec3s glms_mat2x3_mulv ( mat2x3s m , vec2s v )` |
| [`math\linear\glms_mat2x3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L120) | `static inline __attribute ( ( always_inline ) ) mat2x3s glms_mat2x3_scale ( mat2x3s m , float s )` |
| [`math\linear\glms_mat2x3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L106) | `static inline __attribute ( ( always_inline ) ) mat3x2s glms_mat2x3_transpose ( mat2x3s m )` |
| [`math\linear\glms_mat2x3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x3.h#L44) | `static inline __attribute ( ( always_inline ) ) mat2x3s glms_mat2x3_zero ( void )` |

#### `cglm/struct/mat2x4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat2x4_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L44) | `CGLM_INLINE mat2x4s glms_mat2x4_ ( zero ) ( void )` |
| [`math\linear\glms_mat2x4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L58) | `static inline __attribute ( ( always_inline ) ) mat2x4s glms_mat2x4_make ( const float * __restrict src )` |
| [`math\linear\glms_mat2x4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L77) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat2x4_mul ( mat2x4s m1 , mat4x2s m2 )` |
| [`math\linear\glms_mat2x4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L92) | `static inline __attribute ( ( always_inline ) ) vec4s glms_mat2x4_mulv ( mat2x4s m , vec2s v )` |
| [`math\linear\glms_mat2x4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L120) | `static inline __attribute ( ( always_inline ) ) mat2x4s glms_mat2x4_scale ( mat2x4s m , float s )` |
| [`math\linear\glms_mat2x4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L106) | `static inline __attribute ( ( always_inline ) ) mat4x2s glms_mat2x4_transpose ( mat2x4s m )` |
| [`math\linear\glms_mat2x4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat2x4.h#L44) | `static inline __attribute ( ( always_inline ) ) mat2x4s glms_mat2x4_zero ( void )` |

#### `cglm/struct/mat3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L61) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_copy ( mat3s mat )` |
| [`math\linear\glms_mat3_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L222) | `static inline __attribute ( ( always_inline ) ) float glms_mat3_det ( mat3s mat )` |
| [`math\linear\glms_mat3_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L83) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_identity ( void )` |
| [`math\linear\glms_mat3_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L99) | `static inline __attribute ( ( always_inline ) ) void glms_mat3_identity_array ( mat3s * __restrict mat , size_t count )` |
| [`math\linear\glms_mat3_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L234) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_inv ( mat3s mat )` |
| [`math\linear\glms_mat3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L298) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_make ( const float * __restrict src )` |
| [`math\linear\glms_mat3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L137) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_mul ( mat3s m1 , mat3s m2 )` |
| [`math\linear\glms_mat3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L164) | `static inline __attribute ( ( always_inline ) ) vec3s glms_mat3_mulv ( mat3s m , vec3s v )` |
| [`math\linear\glms_mat3_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L191) | `static inline __attribute ( ( always_inline ) ) versors glms_mat3_quat ( mat3s m )` |
| [`math\linear\glms_mat3_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L286) | `static inline __attribute ( ( always_inline ) ) float glms_mat3_rmc ( vec3s r , mat3s m , vec3s c )` |
| [`math\linear\glms_mat3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L208) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_scale ( mat3s m , float s )` |
| [`math\linear\glms_mat3_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L250) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_swap_col ( mat3s mat , int col1 , int col2 )` |
| [`math\linear\glms_mat3_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L265) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_swap_row ( mat3s mat , int row1 , int row2 )` |
| [`math\linear\glms_mat3_textrans`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L316) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_textrans ( float sx , float sy , float rot , float tx , float ty )` |
| [`math\linear\glms_mat3_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L179) | `static inline __attribute ( ( always_inline ) ) float glms_mat3_trace ( mat3s m )` |
| [`math\linear\glms_mat3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L150) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_transpose ( mat3s m )` |
| [`math\linear\glms_mat3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3.h#L115) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat3_zero ( void )` |

#### `cglm/struct/mat3x2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat3x2_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L44) | `CGLM_INLINE mat3x2s glms_mat3x2_ ( zero ) ( void )` |
| [`math\linear\glms_mat3x2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L58) | `static inline __attribute ( ( always_inline ) ) mat3x2s glms_mat3x2_make ( const float * __restrict src )` |
| [`math\linear\glms_mat3x2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L77) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat3x2_mul ( mat3x2s m1 , mat2x3s m2 )` |
| [`math\linear\glms_mat3x2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L92) | `static inline __attribute ( ( always_inline ) ) vec2s glms_mat3x2_mulv ( mat3x2s m , vec3s v )` |
| [`math\linear\glms_mat3x2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L120) | `static inline __attribute ( ( always_inline ) ) mat3x2s glms_mat3x2_scale ( mat3x2s m , float s )` |
| [`math\linear\glms_mat3x2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L106) | `static inline __attribute ( ( always_inline ) ) mat2x3s glms_mat3x2_transpose ( mat3x2s m )` |
| [`math\linear\glms_mat3x2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x2.h#L44) | `static inline __attribute ( ( always_inline ) ) mat3x2s glms_mat3x2_zero ( void )` |

#### `cglm/struct/mat3x4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat3x4_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L44) | `CGLM_INLINE mat3x4s glms_mat3x4_ ( zero ) ( void )` |
| [`math\linear\glms_mat3x4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L58) | `static inline __attribute ( ( always_inline ) ) mat3x4s glms_mat3x4_make ( const float * __restrict src )` |
| [`math\linear\glms_mat3x4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L77) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat3x4_mul ( mat3x4s m1 , mat4x3s m2 )` |
| [`math\linear\glms_mat3x4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L92) | `static inline __attribute ( ( always_inline ) ) vec4s glms_mat3x4_mulv ( mat3x4s m , vec3s v )` |
| [`math\linear\glms_mat3x4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L120) | `static inline __attribute ( ( always_inline ) ) mat3x4s glms_mat3x4_scale ( mat3x4s m , float s )` |
| [`math\linear\glms_mat3x4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L106) | `static inline __attribute ( ( always_inline ) ) mat4x3s glms_mat3x4_transpose ( mat3x4s m )` |
| [`math\linear\glms_mat3x4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat3x4.h#L44) | `static inline __attribute ( ( always_inline ) ) mat3x4s glms_mat3x4_zero ( void )` |

#### `cglm/struct/mat4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L93) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_copy ( mat4s mat )` |
| [`math\linear\glms_mat4_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L376) | `static inline __attribute ( ( always_inline ) ) float glms_mat4_det ( mat4s mat )` |
| [`math\linear\glms_mat4_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L115) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_identity ( void )` |
| [`math\linear\glms_mat4_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L131) | `static inline __attribute ( ( always_inline ) ) void glms_mat4_identity_array ( mat4s * __restrict mat , size_t count )` |
| [`math\linear\glms_mat4_ins3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L192) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_ins3 ( mat3s mat , mat4s dest )` |
| [`math\linear\glms_mat4_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L388) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_inv ( mat4s mat )` |
| [`math\linear\glms_mat4_inv_fast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L408) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_inv_fast ( mat4s mat )` |
| [`math\linear\glms_mat4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L472) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_make ( const float * __restrict src )` |
| [`math\linear\glms_mat4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L213) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_mul ( mat4s m1 , mat4s m2 )` |
| [`math\linear\glms_mat4_mulN`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L240) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_mulN ( mat4s * __restrict matrices [ ] , uint32_t len )` |
| [`math\linear\glms_mat4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L260) | `static inline __attribute ( ( always_inline ) ) vec4s glms_mat4_mulv ( mat4s m , vec4s v )` |
| [`math\linear\glms_mat4_mulv3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L316) | `static inline __attribute ( ( always_inline ) ) vec3s glms_mat4_mulv3 ( mat4s m , vec3s v , float last )` |
| [`math\linear\glms_mat4_pick3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L161) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat4_pick3 ( mat4s mat )` |
| [`math\linear\glms_mat4_pick3t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L177) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat4_pick3t ( mat4s mat )` |
| [`math\linear\glms_mat4_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L300) | `static inline __attribute ( ( always_inline ) ) versors glms_mat4_quat ( mat4s m )` |
| [`math\linear\glms_mat4_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L460) | `static inline __attribute ( ( always_inline ) ) float glms_mat4_rmc ( vec4s r , mat4s m , vec4s c )` |
| [`math\linear\glms_mat4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L362) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_scale ( mat4s m , float s )` |
| [`math\linear\glms_mat4_scale_p`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L346) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_scale_p ( mat4s m , float s )` |
| [`math\linear\glms_mat4_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L424) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_swap_col ( mat4s mat , int col1 , int col2 )` |
| [`math\linear\glms_mat4_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L439) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_swap_row ( mat4s mat , int row1 , int row2 )` |
| [`math\linear\glms_mat4_textrans`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L490) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_textrans ( float sx , float sy , float rot , float tx , float ty )` |
| [`math\linear\glms_mat4_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L275) | `static inline __attribute ( ( always_inline ) ) float glms_mat4_trace ( mat4s m )` |
| [`math\linear\glms_mat4_trace3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L288) | `static inline __attribute ( ( always_inline ) ) float glms_mat4_trace3 ( mat4s m )` |
| [`math\linear\glms_mat4_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L330) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_transpose ( mat4s m )` |
| [`math\linear\glms_mat4_ucopy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L79) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_ucopy ( mat4s mat )` |
| [`math\linear\glms_mat4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4.h#L147) | `static inline __attribute ( ( always_inline ) ) mat4s glms_mat4_zero ( void )` |

#### `cglm/struct/mat4x2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat4x2_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L45) | `CGLM_INLINE mat4x2s glms_mat4x2_ ( zero ) ( void )` |
| [`math\linear\glms_mat4x2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L59) | `static inline __attribute ( ( always_inline ) ) mat4x2s glms_mat4x2_make ( const float * __restrict src )` |
| [`math\linear\glms_mat4x2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L78) | `static inline __attribute ( ( always_inline ) ) mat2s glms_mat4x2_mul ( mat4x2s m1 , mat2x4s m2 )` |
| [`math\linear\glms_mat4x2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L93) | `static inline __attribute ( ( always_inline ) ) vec2s glms_mat4x2_mulv ( mat4x2s m , vec4s v )` |
| [`math\linear\glms_mat4x2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L121) | `static inline __attribute ( ( always_inline ) ) mat4x2s glms_mat4x2_scale ( mat4x2s m , float s )` |
| [`math\linear\glms_mat4x2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L107) | `static inline __attribute ( ( always_inline ) ) mat2x4s glms_mat4x2_transpose ( mat4x2s m )` |
| [`math\linear\glms_mat4x2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L45) | `static inline __attribute ( ( always_inline ) ) mat4x2s glms_mat4x2_zero ( void )` |

#### `cglm/struct/mat4x3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_mat4x3_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L44) | `CGLM_INLINE mat4x3s glms_mat4x3_ ( zero ) ( void )` |
| [`math\linear\glms_mat4x3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L58) | `static inline __attribute ( ( always_inline ) ) mat4x3s glms_mat4x3_make ( const float * __restrict src )` |
| [`math\linear\glms_mat4x3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L77) | `static inline __attribute ( ( always_inline ) ) mat3s glms_mat4x3_mul ( mat4x3s m1 , mat3x4s m2 )` |
| [`math\linear\glms_mat4x3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L92) | `static inline __attribute ( ( always_inline ) ) vec3s glms_mat4x3_mulv ( mat4x3s m , vec4s v )` |
| [`math\linear\glms_mat4x3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L120) | `static inline __attribute ( ( always_inline ) ) mat4x3s glms_mat4x3_scale ( mat4x3s m , float s )` |
| [`math\linear\glms_mat4x3_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L106) | `static inline __attribute ( ( always_inline ) ) mat3x4s glms_mat4x3_transpose ( mat4x3s m )` |
| [`math\linear\glms_mat4x3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L44) | `static inline __attribute ( ( always_inline ) ) mat4x3s glms_mat4x3_zero ( void )` |

#### `cglm/struct/noise.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_perlin_vec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/noise.h#L53) | `static inline __attribute ( ( always_inline ) ) float glms_perlin_vec2 ( vec2s point )` |
| [`math\linear\glms_perlin_vec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/noise.h#L41) | `static inline __attribute ( ( always_inline ) ) float glms_perlin_vec3 ( vec3s point )` |
| [`math\linear\glms_perlin_vec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/noise.h#L29) | `static inline __attribute ( ( always_inline ) ) float glms_perlin_vec4 ( vec4s point )` |

#### `cglm/struct/plane.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_plane_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/plane.h#L35) | `static inline __attribute ( ( always_inline ) ) vec4s glms_plane_normalize ( vec4s plane )` |

#### `cglm/struct/project.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_pickmatrix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/project.h#L156) | define a picking region `static inline __attribute ( ( always_inline ) ) mat4s glms_pickmatrix ( vec2s center , vec2s size , vec4s vp )` |
| [`math\linear\glms_project`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/project.h#L115) | map object coordinates to window coordinates `static inline __attribute ( ( always_inline ) ) vec3s glms_project ( vec3s pos , mat4s m , vec4s vp )` |
| [`math\linear\glms_project_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/project.h#L138) | map object's z coordinate to window coordinates `static inline __attribute ( ( always_inline ) ) float glms_project_z ( vec3s v , mat4s m )` |
| [`math\linear\glms_unproject`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/project.h#L92) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `static inline __attribute ( ( always_inline ) ) vec3s glms_unproject ( vec3s pos , mat4s m , vec4s vp )` |
| [`math\linear\glms_unprojecti`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/project.h#L57) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `static inline __attribute ( ( always_inline ) ) vec3s glms_unprojecti ( vec3s pos , mat4s invMat , vec4s vp )` |

#### `cglm/struct/quat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L150) | creates NEW quaternion with individual axis components `static inline __attribute ( ( always_inline ) ) versors glms_quat ( float angle , float x , float y , float z )` |
| [`math\linear\glms_quat_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L82) | `CGLM_INLINE versors glms_quat_ ( identity ) ( void )` |
| [`math\linear\glms_quat_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L246) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_add ( versors p , versors q )` |
| [`math\linear\glms_quat_angle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L298) | `static inline __attribute ( ( always_inline ) ) float glms_quat_angle ( versors q )` |
| [`math\linear\glms_quat_axis`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L310) | `static inline __attribute ( ( always_inline ) ) vec3s glms_quat_axis ( versors q )` |
| [`math\linear\glms_quat_conjugate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L217) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_conjugate ( versors q )` |
| [`math\linear\glms_quat_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L205) | `static inline __attribute ( ( always_inline ) ) float glms_quat_dot ( versors p , versors q )` |
| [`math\linear\glms_quat_for`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L502) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_for ( vec3s dir , vec3s up )` |
| [`math\linear\glms_quat_forp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L519) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_forp ( vec3s from , vec3s to , vec3s up )` |
| [`math\linear\glms_quat_from_vecs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L165) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_from_vecs ( vec3s a , vec3s b )` |
| [`math\linear\glms_quat_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L82) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_identity ( void )` |
| [`math\linear\glms_quat_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L98) | `static inline __attribute ( ( always_inline ) ) void glms_quat_identity_array ( versors * __restrict q , size_t count )` |
| [`math\linear\glms_quat_imaglen`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L287) | `static inline __attribute ( ( always_inline ) ) float glms_quat_imaglen ( versors q )` |
| [`math\linear\glms_quat_imagn`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L274) | `static inline __attribute ( ( always_inline ) ) vec3s glms_quat_imagn ( versors q )` |
| [`math\linear\glms_quat_init`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L118) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_init ( float x , float y , float z , float w )` |
| [`math\linear\glms_quat_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L231) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_inv ( versors q )` |
| [`math\linear\glms_quat_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L403) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_lerp ( versors from , versors to , float t )` |
| [`math\linear\glms_quat_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L420) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_lerpc ( versors from , versors to , float t )` |
| [`math\linear\glms_quat_look`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L487) | `static inline __attribute ( ( always_inline ) ) mat4s glms_quat_look ( vec3s eye , versors ori )` |
| [`math\linear\glms_quat_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L595) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_make ( const float * __restrict src )` |
| [`math\linear\glms_quat_mat3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L372) | `static inline __attribute ( ( always_inline ) ) mat3s glms_quat_mat3 ( versors q )` |
| [`math\linear\glms_quat_mat3t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L386) | `static inline __attribute ( ( always_inline ) ) mat3s glms_quat_mat3t ( versors q )` |
| [`math\linear\glms_quat_mat4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L344) | `static inline __attribute ( ( always_inline ) ) mat4s glms_quat_mat4 ( versors q )` |
| [`math\linear\glms_quat_mat4t`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L358) | `static inline __attribute ( ( always_inline ) ) mat4s glms_quat_mat4t ( versors q )` |
| [`math\linear\glms_quat_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L330) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_mul ( versors p , versors q )` |
| [`math\linear\glms_quat_nlerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L438) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_nlerp ( versors from , versors to , float t )` |
| [`math\linear\glms_quat_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L178) | `static inline __attribute ( ( always_inline ) ) float glms_quat_norm ( versors q )` |
| [`math\linear\glms_quat_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L190) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_normalize ( versors q )` |
| [`math\linear\glms_quat_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L549) | `static inline __attribute ( ( always_inline ) ) mat4s glms_quat_rotate ( mat4s m , versors q )` |
| [`math\linear\glms_quat_rotate_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L563) | `static inline __attribute ( ( always_inline ) ) mat4s glms_quat_rotate_at ( mat4s m , versors q , vec3s pivot )` |
| [`math\linear\glms_quat_rotate_atm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L581) | `static inline __attribute ( ( always_inline ) ) mat4s glms_quat_rotate_atm ( versors q , vec3s pivot )` |
| [`math\linear\glms_quat_rotatev`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L534) | `static inline __attribute ( ( always_inline ) ) vec3s glms_quat_rotatev ( versors q , vec3s v )` |
| [`math\linear\glms_quat_slerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L455) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_slerp ( versors from , versors to , float t )` |
| [`math\linear\glms_quat_slerp_longest`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L472) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_slerp_longest ( versors from , versors to , float t )` |
| [`math\linear\glms_quat_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L261) | `static inline __attribute ( ( always_inline ) ) versors glms_quat_sub ( versors p , versors q )` |
| [`math\linear\glms_quatv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/quat.h#L133) | creates NEW quaternion with axis vector `static inline __attribute ( ( always_inline ) ) versors glms_quatv ( float angle , vec3s axis )` |

#### `cglm/struct/ray.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ray_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L31) | `CGLM_INLINE bool glms_ray_ ( triangle ) ( vec3s origin , vec3s direction , vec3s v0 , vec3s v1 , vec3s v2 , float * d )` |
| [`math\linear\glms_ray_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L80) | `static inline __attribute ( ( always_inline ) ) vec3s glms_ray_at ( vec3s orig , vec3s dir , float t )` |
| [`math\linear\glms_ray_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L62) | `static inline __attribute ( ( always_inline ) ) _Bool glms_ray_sphere ( vec3s origin , vec3s dir , vec4s s , float * __restrict t1 , float * __restrict t2 )` |
| [`math\linear\glms_ray_triangle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L31) | `static inline __attribute ( ( always_inline ) ) _Bool glms_ray_triangle ( vec3s origin , vec3s direction , vec3s v0 , vec3s v1 , vec3s v2 , float * d )` |

#### `cglm/struct/sphere.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_sphere_merge`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/sphere.h#L63) | merges two spheres and creates a new one `static inline __attribute ( ( always_inline ) ) vec4s glms_sphere_merge ( vec4s s1 , vec4s s2 )` |
| [`math\linear\glms_sphere_point`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/sphere.h#L89) | check if sphere intersects with point `static inline __attribute ( ( always_inline ) ) _Bool glms_sphere_point ( vec4s s , vec3s point )` |
| [`math\linear\glms_sphere_radii`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/sphere.h#L32) | helper for getting sphere radius `static inline __attribute ( ( always_inline ) ) float glms_sphere_radii ( vec4s s )` |
| [`math\linear\glms_sphere_sphere`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/sphere.h#L77) | check if two sphere intersects `static inline __attribute ( ( always_inline ) ) _Bool glms_sphere_sphere ( vec4s s1 , vec4s s2 )` |
| [`math\linear\glms_sphere_transform`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/sphere.h#L45) | apply transform to sphere, it is just wrapper for glm\_mat4\_mulv3 `static inline __attribute ( ( always_inline ) ) vec4s glms_sphere_transform ( vec4s s , mat4s m )` |

#### `cglm/struct/vec2-ext.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_vec2_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L54) | `CGLM_INLINE vec2s glms_vec2_ ( fill ) ( float val )` |
| [`math\linear\glms_vec2_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L201) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_abs ( vec2s v )` |
| [`math\linear\glms_vec2_complex_conjugate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L332) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_complex_conjugate ( vec2s a , vec2s dest )` |
| [`math\linear\glms_vec2_complex_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L319) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_complex_div ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_complex_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L305) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_complex_mul ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L68) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_eq ( vec2s v , float val )` |
| [`math\linear\glms_vec2_eq_all`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L91) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_eq_all ( vec2s v )` |
| [`math\linear\glms_vec2_eq_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L80) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_eq_eps ( vec2s v , float val )` |
| [`math\linear\glms_vec2_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L103) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_eqv ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_eqv_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L115) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_eqv_eps ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L54) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_fill ( float val )` |
| [`math\linear\glms_vec2_floor`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L229) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_floor ( vec2s v )` |
| [`math\linear\glms_vec2_fract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L215) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_fract ( vec2s v )` |
| [`math\linear\glms_vec2_isinf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L161) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_isinf ( vec2s v )` |
| [`math\linear\glms_vec2_isnan`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L149) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_isnan ( vec2s v )` |
| [`math\linear\glms_vec2_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L173) | check if all items are valid number you should only use this in DEBUG mode or very critical asserts `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_isvalid ( vec2s v )` |
| [`math\linear\glms_vec2_max`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L126) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_max ( vec2s v )` |
| [`math\linear\glms_vec2_min`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L137) | min value of vector `static inline __attribute ( ( always_inline ) ) float glms_vec2_min ( vec2s v )` |
| [`math\linear\glms_vec2_mods`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L244) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_mods ( vec2s v , float s )` |
| [`math\linear\glms_vec2_sign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L187) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_sign ( vec2s v )` |
| [`math\linear\glms_vec2_sqrt`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L290) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_sqrt ( vec2s v )` |
| [`math\linear\glms_vec2_stepr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L276) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_stepr ( vec2s edge , float x )` |
| [`math\linear\glms_vec2_steps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2-ext.h#L260) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_steps ( float edge , vec2s x )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
