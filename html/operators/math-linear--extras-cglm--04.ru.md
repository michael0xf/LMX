# cglm — cglm/call/vec3.h … cglm/clipspace/persp_lh_zo.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/call/vec3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_vec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L26) | `CGLM_EXPORT void glmc_vec3 ( vec4 v4 , vec3 dest )` |
| [`math\linear\glmc_vec3_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L320) | `CGLM_EXPORT void glmc_vec3_abs ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L78) | `CGLM_EXPORT void glmc_vec3_add ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L114) | `CGLM_EXPORT void glmc_vec3_addadd ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L82) | `CGLM_EXPORT void glmc_vec3_adds ( vec3 v , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L142) | `CGLM_EXPORT void glmc_vec3_addsub ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_angle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L170) | `CGLM_EXPORT float glmc_vec3_angle ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_broadcast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L268) | `CGLM_EXPORT void glmc_vec3_broadcast ( float val , vec3 d )` |
| [`math\linear\glmc_vec3_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L190) | `CGLM_EXPORT void glmc_vec3_center ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L210) | `CGLM_EXPORT void glmc_vec3_clamp ( vec3 v , float minVal , float maxVal )` |
| [`math\linear\glmc_vec3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L30) | `CGLM_EXPORT void glmc_vec3_copy ( vec3 a , vec3 dest )` |
| [`math\linear\glmc_vec3_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L46) | `CGLM_EXPORT void glmc_vec3_cross ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_crossn`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L50) | `CGLM_EXPORT void glmc_vec3_crossn ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L198) | `CGLM_EXPORT float glmc_vec3_distance ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L194) | `CGLM_EXPORT float glmc_vec3_distance2 ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L106) | `CGLM_EXPORT void glmc_vec3_div ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L110) | `CGLM_EXPORT void glmc_vec3_divs ( vec3 a , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L42) | `CGLM_EXPORT float glmc_vec3_dot ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L276) | `CGLM_EXPORT bool glmc_vec3_eq ( vec3 v , float val )` |
| [`math\linear\glmc_vec3_eq_all`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L284) | `CGLM_EXPORT bool glmc_vec3_eq_all ( vec3 v )` |
| [`math\linear\glmc_vec3_eq_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L280) | `CGLM_EXPORT bool glmc_vec3_eq_eps ( vec3 v , float val )` |
| [`math\linear\glmc_vec3_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L288) | `CGLM_EXPORT bool glmc_vec3_eqv ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_eqv_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L292) | `CGLM_EXPORT bool glmc_vec3_eqv_eps ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_faceforward`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L356) | `CGLM_EXPORT void glmc_vec3_faceforward ( vec3 n , vec3 v , vec3 nref , vec3 dest )` |
| [`math\linear\glmc_vec3_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L272) | `CGLM_EXPORT void glmc_vec3_fill ( vec3 v , float val )` |
| [`math\linear\glmc_vec3_floor`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L328) | `CGLM_EXPORT void glmc_vec3_floor ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_fract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L324) | `CGLM_EXPORT void glmc_vec3_fract ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_hadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L344) | `CGLM_EXPORT float glmc_vec3_hadd ( vec3 v )` |
| [`math\linear\glmc_vec3_isinf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L308) | `CGLM_EXPORT bool glmc_vec3_isinf ( vec3 v )` |
| [`math\linear\glmc_vec3_isnan`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L304) | `CGLM_EXPORT bool glmc_vec3_isnan ( vec3 v )` |
| [`math\linear\glmc_vec3_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L312) | `CGLM_EXPORT bool glmc_vec3_isvalid ( vec3 v )` |
| [`math\linear\glmc_vec3_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L218) | `CGLM_EXPORT void glmc_vec3_lerp ( vec3 from , vec3 to , float t , vec3 dest )` |
| [`math\linear\glmc_vec3_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L222) | `CGLM_EXPORT void glmc_vec3_lerpc ( vec3 from , vec3 to , float t , vec3 dest )` |
| [`math\linear\glmc_vec3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L352) | `CGLM_EXPORT void glmc_vec3_make ( const float * __restrict src , vec3 dest )` |
| [`math\linear\glmc_vec3_max`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L296) | `CGLM_EXPORT float glmc_vec3_max ( vec3 v )` |
| [`math\linear\glmc_vec3_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L130) | `CGLM_EXPORT void glmc_vec3_maxadd ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L154) | `CGLM_EXPORT void glmc_vec3_maxsub ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L202) | `CGLM_EXPORT void glmc_vec3_maxv ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_min`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L300) | `CGLM_EXPORT float glmc_vec3_min ( vec3 v )` |
| [`math\linear\glmc_vec3_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L134) | `CGLM_EXPORT void glmc_vec3_minadd ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L158) | `CGLM_EXPORT void glmc_vec3_minsub ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L206) | `CGLM_EXPORT void glmc_vec3_minv ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_mix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L226) | `CGLM_INLINE void glmc_vec3_mix ( vec3 from , vec3 to , float t , vec3 dest )` |
| [`math\linear\glmc_vec3_mixc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L232) | `CGLM_INLINE void glmc_vec3_mixc ( vec3 from , vec3 to , float t , vec3 dest )` |
| [`math\linear\glmc_vec3_mods`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L332) | `CGLM_EXPORT void glmc_vec3_mods ( vec3 v , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L94) | `CGLM_EXPORT void glmc_vec3_mul ( vec3 a , vec3 b , vec3 d )` |
| [`math\linear\glmc_vec3_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L122) | `CGLM_EXPORT void glmc_vec3_muladd ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L126) | `CGLM_EXPORT void glmc_vec3_muladds ( vec3 a , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L146) | `CGLM_EXPORT void glmc_vec3_mulsub ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L150) | `CGLM_EXPORT void glmc_vec3_mulsubs ( vec3 a , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L264) | `CGLM_EXPORT void glmc_vec3_mulv ( vec3 a , vec3 b , vec3 d )` |
| [`math\linear\glmc_vec3_negate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L162) | `CGLM_EXPORT void glmc_vec3_negate ( vec3 v )` |
| [`math\linear\glmc_vec3_negate_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L166) | `CGLM_EXPORT void glmc_vec3_negate_to ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L54) | `CGLM_EXPORT float glmc_vec3_norm ( vec3 v )` |
| [`math\linear\glmc_vec3_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L58) | `CGLM_EXPORT float glmc_vec3_norm2 ( vec3 v )` |
| [`math\linear\glmc_vec3_norm_inf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L66) | `CGLM_EXPORT float glmc_vec3_norm_inf ( vec3 v )` |
| [`math\linear\glmc_vec3_norm_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L62) | `CGLM_EXPORT float glmc_vec3_norm_one ( vec3 v )` |
| [`math\linear\glmc_vec3_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L74) | `CGLM_EXPORT void glmc_vec3_normalize ( vec3 v )` |
| [`math\linear\glmc_vec3_normalize_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L70) | `CGLM_EXPORT void glmc_vec3_normalize_to ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L38) | `CGLM_EXPORT void glmc_vec3_one ( vec3 v )` |
| [`math\linear\glmc_vec3_ortho`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L214) | `CGLM_EXPORT void glmc_vec3_ortho ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_proj`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L186) | `CGLM_EXPORT void glmc_vec3_proj ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_reflect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L360) | `CGLM_EXPORT void glmc_vec3_reflect ( vec3 v , vec3 n , vec3 dest )` |
| [`math\linear\glmc_vec3_refract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L364) | `CGLM_EXPORT bool glmc_vec3_refract ( vec3 v , vec3 n , float eta , vec3 dest )` |
| [`math\linear\glmc_vec3_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L174) | `CGLM_EXPORT void glmc_vec3_rotate ( vec3 v , float angle , vec3 axis )` |
| [`math\linear\glmc_vec3_rotate_m3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L182) | `CGLM_EXPORT void glmc_vec3_rotate_m3 ( mat3 m , vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_rotate_m4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L178) | `CGLM_EXPORT void glmc_vec3_rotate_m4 ( mat4 m , vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L98) | `CGLM_EXPORT void glmc_vec3_scale ( vec3 v , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_scale_as`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L102) | `CGLM_EXPORT void glmc_vec3_scale_as ( vec3 v , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_sign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L316) | `CGLM_EXPORT void glmc_vec3_sign ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_smoothinterp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L250) | `CGLM_EXPORT void glmc_vec3_smoothinterp ( vec3 from , vec3 to , float t , vec3 dest )` |
| [`math\linear\glmc_vec3_smoothinterpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L254) | `CGLM_EXPORT void glmc_vec3_smoothinterpc ( vec3 from , vec3 to , float t , vec3 dest )` |
| [`math\linear\glmc_vec3_smoothstep`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L246) | `CGLM_EXPORT void glmc_vec3_smoothstep ( vec3 edge0 , vec3 edge1 , vec3 x , vec3 dest )` |
| [`math\linear\glmc_vec3_smoothstep_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L242) | `CGLM_EXPORT void glmc_vec3_smoothstep_uni ( float edge0 , float edge1 , vec3 x , vec3 dest )` |
| [`math\linear\glmc_vec3_sqrt`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L348) | `CGLM_EXPORT void glmc_vec3_sqrt ( vec3 v , vec3 dest )` |
| [`math\linear\glmc_vec3_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L238) | `CGLM_EXPORT void glmc_vec3_step ( vec3 edge , vec3 x , vec3 dest )` |
| [`math\linear\glmc_vec3_stepr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L340) | `CGLM_EXPORT void glmc_vec3_stepr ( vec3 edge , float x , vec3 dest )` |
| [`math\linear\glmc_vec3_steps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L336) | `CGLM_EXPORT void glmc_vec3_steps ( float edge , vec3 x , vec3 dest )` |
| [`math\linear\glmc_vec3_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L86) | `CGLM_EXPORT void glmc_vec3_sub ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L118) | `CGLM_EXPORT void glmc_vec3_subadd ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L90) | `CGLM_EXPORT void glmc_vec3_subs ( vec3 v , float s , vec3 dest )` |
| [`math\linear\glmc_vec3_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L138) | `CGLM_EXPORT void glmc_vec3_subsub ( vec3 a , vec3 b , vec3 dest )` |
| [`math\linear\glmc_vec3_swap`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L368) | `CGLM_EXPORT void glmc_vec3_swap ( vec3 a , vec3 b )` |
| [`math\linear\glmc_vec3_swizzle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L258) | `CGLM_EXPORT void glmc_vec3_swizzle ( vec3 v , int mask , vec3 dest )` |
| [`math\linear\glmc_vec3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L34) | `CGLM_EXPORT void glmc_vec3_zero ( vec3 v )` |

#### `cglm/call/vec4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_vec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L27) | `CGLM_EXPORT void glmc_vec4 ( vec3 v3 , float last , vec4 dest )` |
| [`math\linear\glmc_vec4_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L297) | `CGLM_EXPORT void glmc_vec4_abs ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L79) | `CGLM_EXPORT void glmc_vec4_add ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L115) | `CGLM_EXPORT void glmc_vec4_addadd ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L83) | `CGLM_EXPORT void glmc_vec4_adds ( vec4 v , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L143) | `CGLM_EXPORT void glmc_vec4_addsub ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_broadcast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L245) | `CGLM_EXPORT void glmc_vec4_broadcast ( float val , vec4 d )` |
| [`math\linear\glmc_vec4_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L187) | `CGLM_EXPORT void glmc_vec4_clamp ( vec4 v , float minVal , float maxVal )` |
| [`math\linear\glmc_vec4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L43) | `CGLM_EXPORT void glmc_vec4_copy ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_copy3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L39) | `CGLM_EXPORT void glmc_vec4_copy3 ( vec4 v , vec3 dest )` |
| [`math\linear\glmc_vec4_cubic`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L231) | `CGLM_EXPORT void glmc_vec4_cubic ( float s , vec4 dest )` |
| [`math\linear\glmc_vec4_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L171) | `CGLM_EXPORT float glmc_vec4_distance ( vec4 a , vec4 b )` |
| [`math\linear\glmc_vec4_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L175) | `CGLM_EXPORT float glmc_vec4_distance2 ( vec4 a , vec4 b )` |
| [`math\linear\glmc_vec4_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L107) | `CGLM_EXPORT void glmc_vec4_div ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L111) | `CGLM_EXPORT void glmc_vec4_divs ( vec4 v , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L51) | `CGLM_EXPORT float glmc_vec4_dot ( vec4 a , vec4 b )` |
| [`math\linear\glmc_vec4_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L253) | `CGLM_EXPORT bool glmc_vec4_eq ( vec4 v , float val )` |
| [`math\linear\glmc_vec4_eq_all`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L261) | `CGLM_EXPORT bool glmc_vec4_eq_all ( vec4 v )` |
| [`math\linear\glmc_vec4_eq_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L257) | `CGLM_EXPORT bool glmc_vec4_eq_eps ( vec4 v , float val )` |
| [`math\linear\glmc_vec4_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L265) | `CGLM_EXPORT bool glmc_vec4_eqv ( vec4 a , vec4 b )` |
| [`math\linear\glmc_vec4_eqv_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L269) | `CGLM_EXPORT bool glmc_vec4_eqv_eps ( vec4 a , vec4 b )` |
| [`math\linear\glmc_vec4_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L249) | `CGLM_EXPORT void glmc_vec4_fill ( vec4 v , float val )` |
| [`math\linear\glmc_vec4_floor`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L305) | `CGLM_EXPORT void glmc_vec4_floor ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_fract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L301) | `CGLM_EXPORT void glmc_vec4_fract ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_hadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L321) | `CGLM_EXPORT float glmc_vec4_hadd ( vec4 v )` |
| [`math\linear\glmc_vec4_isinf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L285) | `CGLM_EXPORT bool glmc_vec4_isinf ( vec4 v )` |
| [`math\linear\glmc_vec4_isnan`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L281) | `CGLM_EXPORT bool glmc_vec4_isnan ( vec4 v )` |
| [`math\linear\glmc_vec4_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L289) | `CGLM_EXPORT bool glmc_vec4_isvalid ( vec4 v )` |
| [`math\linear\glmc_vec4_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L191) | `CGLM_EXPORT void glmc_vec4_lerp ( vec4 from , vec4 to , float t , vec4 dest )` |
| [`math\linear\glmc_vec4_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L195) | `CGLM_EXPORT void glmc_vec4_lerpc ( vec4 from , vec4 to , float t , vec4 dest )` |
| [`math\linear\glmc_vec4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L329) | `CGLM_EXPORT void glmc_vec4_make ( const float * __restrict src , vec4 dest )` |
| [`math\linear\glmc_vec4_max`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L273) | `CGLM_EXPORT float glmc_vec4_max ( vec4 v )` |
| [`math\linear\glmc_vec4_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L131) | `CGLM_EXPORT void glmc_vec4_maxadd ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L155) | `CGLM_EXPORT void glmc_vec4_maxsub ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L179) | `CGLM_EXPORT void glmc_vec4_maxv ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_min`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L277) | `CGLM_EXPORT float glmc_vec4_min ( vec4 v )` |
| [`math\linear\glmc_vec4_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L135) | `CGLM_EXPORT void glmc_vec4_minadd ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L159) | `CGLM_EXPORT void glmc_vec4_minsub ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L183) | `CGLM_EXPORT void glmc_vec4_minv ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_mix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L199) | `CGLM_INLINE void glmc_vec4_mix ( vec4 from , vec4 to , float t , vec4 dest )` |
| [`math\linear\glmc_vec4_mixc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L205) | `CGLM_INLINE void glmc_vec4_mixc ( vec4 from , vec4 to , float t , vec4 dest )` |
| [`math\linear\glmc_vec4_mods`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L309) | `CGLM_EXPORT void glmc_vec4_mods ( vec4 v , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L95) | `CGLM_EXPORT void glmc_vec4_mul ( vec4 a , vec4 b , vec4 d )` |
| [`math\linear\glmc_vec4_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L123) | `CGLM_EXPORT void glmc_vec4_muladd ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L127) | `CGLM_EXPORT void glmc_vec4_muladds ( vec4 a , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L147) | `CGLM_EXPORT void glmc_vec4_mulsub ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L151) | `CGLM_EXPORT void glmc_vec4_mulsubs ( vec4 a , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L241) | `CGLM_EXPORT void glmc_vec4_mulv ( vec4 a , vec4 b , vec4 d )` |
| [`math\linear\glmc_vec4_negate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L163) | `CGLM_EXPORT void glmc_vec4_negate ( vec4 v )` |
| [`math\linear\glmc_vec4_negate_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L167) | `CGLM_EXPORT void glmc_vec4_negate_to ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L55) | `CGLM_EXPORT float glmc_vec4_norm ( vec4 v )` |
| [`math\linear\glmc_vec4_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L59) | `CGLM_EXPORT float glmc_vec4_norm2 ( vec4 v )` |
| [`math\linear\glmc_vec4_norm_inf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L67) | `CGLM_EXPORT float glmc_vec4_norm_inf ( vec4 v )` |
| [`math\linear\glmc_vec4_norm_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L63) | `CGLM_EXPORT float glmc_vec4_norm_one ( vec4 v )` |
| [`math\linear\glmc_vec4_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L75) | `CGLM_EXPORT void glmc_vec4_normalize ( vec4 v )` |
| [`math\linear\glmc_vec4_normalize_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L71) | `CGLM_EXPORT void glmc_vec4_normalize_to ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L35) | `CGLM_EXPORT void glmc_vec4_one ( vec4 v )` |
| [`math\linear\glmc_vec4_reflect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L333) | `CGLM_EXPORT void glmc_vec4_reflect ( vec4 v , vec4 n , vec4 dest )` |
| [`math\linear\glmc_vec4_refract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L337) | `CGLM_EXPORT bool glmc_vec4_refract ( vec4 v , vec4 n , float eta , vec4 dest )` |
| [`math\linear\glmc_vec4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L99) | `CGLM_EXPORT void glmc_vec4_scale ( vec4 v , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_scale_as`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L103) | `CGLM_EXPORT void glmc_vec4_scale_as ( vec4 v , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_sign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L293) | `CGLM_EXPORT void glmc_vec4_sign ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_smoothinterp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L223) | `CGLM_EXPORT void glmc_vec4_smoothinterp ( vec4 from , vec4 to , float t , vec4 dest )` |
| [`math\linear\glmc_vec4_smoothinterpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L227) | `CGLM_EXPORT void glmc_vec4_smoothinterpc ( vec4 from , vec4 to , float t , vec4 dest )` |
| [`math\linear\glmc_vec4_smoothstep`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L219) | `CGLM_EXPORT void glmc_vec4_smoothstep ( vec4 edge0 , vec4 edge1 , vec4 x , vec4 dest )` |
| [`math\linear\glmc_vec4_smoothstep_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L215) | `CGLM_EXPORT void glmc_vec4_smoothstep_uni ( float edge0 , float edge1 , vec4 x , vec4 dest )` |
| [`math\linear\glmc_vec4_sqrt`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L325) | `CGLM_EXPORT void glmc_vec4_sqrt ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L211) | `CGLM_EXPORT void glmc_vec4_step ( vec4 edge , vec4 x , vec4 dest )` |
| [`math\linear\glmc_vec4_stepr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L317) | `CGLM_EXPORT void glmc_vec4_stepr ( vec4 edge , float x , vec4 dest )` |
| [`math\linear\glmc_vec4_steps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L313) | `CGLM_EXPORT void glmc_vec4_steps ( float edge , vec4 x , vec4 dest )` |
| [`math\linear\glmc_vec4_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L87) | `CGLM_EXPORT void glmc_vec4_sub ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L119) | `CGLM_EXPORT void glmc_vec4_subadd ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L91) | `CGLM_EXPORT void glmc_vec4_subs ( vec4 v , float s , vec4 dest )` |
| [`math\linear\glmc_vec4_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L139) | `CGLM_EXPORT void glmc_vec4_subsub ( vec4 a , vec4 b , vec4 dest )` |
| [`math\linear\glmc_vec4_swap`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L341) | `CGLM_EXPORT void glmc_vec4_swap ( vec4 a , vec4 b )` |
| [`math\linear\glmc_vec4_swizzle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L235) | `CGLM_EXPORT void glmc_vec4_swizzle ( vec4 v , int mask , vec4 dest )` |
| [`math\linear\glmc_vec4_ucopy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L47) | `CGLM_EXPORT void glmc_vec4_ucopy ( vec4 v , vec4 dest )` |
| [`math\linear\glmc_vec4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L31) | `CGLM_EXPORT void glmc_vec4_zero ( vec4 v )` |

#### `cglm/cam.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_frustum`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L107) | set up perspective projection matrix `static inline __attribute ( ( always_inline ) ) void glm_frustum ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_look`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L422) | set up view matrix `static inline __attribute ( ( always_inline ) ) void glm_look ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_look_anyup`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L442) | set up view matrix `static inline __attribute ( ( always_inline ) ) void glm_look_anyup ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_lookat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L398) | set up view matrix `static inline __attribute ( ( always_inline ) ) void glm_lookat ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |
| [`math\linear\glm_ortho`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L135) | set up orthographic projection matrix `static inline __attribute ( ( always_inline ) ) void glm_ortho ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_ortho_aabb`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L160) | set up orthographic projection matrix using bounding box `static inline __attribute ( ( always_inline ) ) void glm_ortho_aabb ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_p`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L183) | set up orthographic projection matrix using bounding box `static inline __attribute ( ( always_inline ) ) void glm_ortho_aabb_p ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_pz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L206) | set up orthographic projection matrix using bounding box `static inline __attribute ( ( always_inline ) ) void glm_ortho_aabb_pz ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_default`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L226) | set up unit orthographic projection matrix `static inline __attribute ( ( always_inline ) ) void glm_ortho_default ( float aspect , mat4 dest )` |
| [`math\linear\glm_ortho_default_s`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L247) | set up orthographic projection matrix with given CUBE size `static inline __attribute ( ( always_inline ) ) void glm_ortho_default_s ( float aspect , float size , mat4 dest )` |
| [`math\linear\glm_persp_decomp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L463) | decomposes frustum values of perspective projection. `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_far`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L577) | decomposes far value of perspective projection. `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_far ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glm_persp_decomp_near`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L597) | decomposes near value of perspective projection. `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_near ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glm_persp_decomp_x`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L509) | decomposes left and right values of perspective projection. x stands for x axis (left / right axis) `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_x ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_y`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L533) | decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis) `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_y ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glm_persp_decomp_z`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L557) | decomposes near and far values of perspective projection. z stands for z axis (near / far axis) `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_z ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glm_persp_decompv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L487) | decomposes frustum values of perspective projection. this makes easy to get all values at once `static inline __attribute ( ( always_inline ) ) void glm_persp_decompv ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glm_persp_move_far`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L314) | extend perspective projection matrix's far distance `static inline __attribute ( ( always_inline ) ) void glm_persp_move_far ( mat4 proj , float deltaFar )` |
| [`math\linear\glm_persp_sizes`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L618) | returns sizes of near and far planes of perspective projection `static inline __attribute ( ( always_inline ) ) void glm_persp_sizes ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glm_perspective`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L270) | set up perspective projection matrix `static inline __attribute ( ( always_inline ) ) void glm_perspective ( float fovy , float aspect , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_perspective_default`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L335) | set up perspective projection matrix with default near/far and angle values `static inline __attribute ( ( always_inline ) ) void glm_perspective_default ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_default_infinite`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L356) | set up infinite perspective projection matrix with default near and angle values `static inline __attribute ( ( always_inline ) ) void glm_perspective_default_infinite ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_infinite`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L292) | set up perspective projection matrix with infinite far plane `static inline __attribute ( ( always_inline ) ) void glm_perspective_infinite ( float fovy , float aspect , float nearZ , mat4 dest )` |
| [`math\linear\glm_perspective_resize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/cam.h#L378) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized `static inline __attribute ( ( always_inline ) ) void glm_perspective_resize ( float aspect , mat4 proj )` |

#### `cglm/clipspace/ortho_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ortho_aabb_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_no.h#L83) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_ortho_aabb_lh_no ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_p_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_no.h#L103) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_ortho_aabb_p_lh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_pz_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_no.h#L123) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_ortho_aabb_pz_lh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_default_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_no.h#L140) | set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_ortho_default_lh_no ( float aspect , mat4 dest )` |
| [`math\linear\glm_ortho_default_s_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_no.h#L162) | set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_ortho_default_s_lh_no ( float aspect , float size , mat4 dest )` |
| [`math\linear\glm_ortho_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_no.h#L50) | set up orthographic projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_ortho_lh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/clipspace/ortho_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ortho_aabb_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_zo.h#L81) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_aabb_lh_zo ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_p_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_zo.h#L100) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_aabb_p_lh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_pz_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_zo.h#L119) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_aabb_pz_lh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_default_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_zo.h#L135) | set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_default_lh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glm_ortho_default_s_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_zo.h#L156) | set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_default_s_lh_zo ( float aspect , float size , mat4 dest )` |
| [`math\linear\glm_ortho_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_lh_zo.h#L49) | set up orthographic projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_lh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/clipspace/ortho_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ortho_aabb_p_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_no.h#L103) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_ortho_aabb_p_rh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_pz_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_no.h#L123) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_ortho_aabb_pz_rh_no ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_no.h#L83) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_ortho_aabb_rh_no ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glm_ortho_default_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_no.h#L140) | set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_ortho_default_rh_no ( float aspect , mat4 dest )` |
| [`math\linear\glm_ortho_default_s_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_no.h#L162) | set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_ortho_default_s_rh_no ( float aspect , float size , mat4 dest )` |
| [`math\linear\glm_ortho_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_no.h#L50) | set up orthographic projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_ortho_rh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/clipspace/ortho_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ortho_aabb_p_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_zo.h#L102) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one. `CGLM_INLINE void glm_ortho_aabb_p_rh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_pz_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_zo.h#L122) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one. `CGLM_INLINE void glm_ortho_aabb_pz_rh_zo ( vec3 box [ 2 ] , float padding , mat4 dest )` |
| [`math\linear\glm_ortho_aabb_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_zo.h#L82) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one. `CGLM_INLINE void glm_ortho_aabb_rh_zo ( vec3 box [ 2 ] , mat4 dest )` |
| [`math\linear\glm_ortho_default_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_zo.h#L138) | set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_default_rh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glm_ortho_default_s_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_zo.h#L160) | set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one. `CGLM_INLINE void glm_ortho_default_s_rh_zo ( float aspect , float size , mat4 dest )` |
| [`math\linear\glm_ortho_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/ortho_rh_zo.h#L49) | set up orthographic projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_ortho_rh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |

#### `cglm/clipspace/persp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_persp_aspect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp.h#L44) | returns aspect ratio of perspective projection `static inline __attribute ( ( always_inline ) ) float glm_persp_aspect ( mat4 proj )` |
| [`math\linear\glm_persp_fovy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp.h#L33) | returns field of view angle along the Y-axis (in radians) `static inline __attribute ( ( always_inline ) ) float glm_persp_fovy ( mat4 proj )` |

#### `cglm/clipspace/persp_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_frustum_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L72) | set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_frustum_lh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_persp_aspect_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L438) | returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE float glm_persp_aspect_lh_no ( mat4 proj )` |
| [`math\linear\glm_persp_decomp_far_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L372) | decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_persp_decomp_far_lh_no ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glm_persp_decomp_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L242) | decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_persp_decomp_lh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_near_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L386) | decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_persp_decomp_near_lh_no ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glm_persp_decomp_x_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L298) | decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. x stands for x axis (left / right axis) `CGLM_INLINE void glm_persp_decomp_x_lh_no ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_y_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L324) | decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. y stands for y axis (top / bottom axis) `CGLM_INLINE void glm_persp_decomp_y_lh_no ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glm_persp_decomp_z_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L350) | decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. z stands for z axis (near / far axis) `CGLM_INLINE void glm_persp_decomp_z_lh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glm_persp_decompv_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L281) | decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. this makes easy to get all values at once `CGLM_INLINE void glm_persp_decompv_lh_no ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glm_persp_fovy_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L426) | returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE float glm_persp_fovy_lh_no ( mat4 proj )` |
| [`math\linear\glm_persp_move_far_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L213) | extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_persp_move_far_lh_no ( mat4 proj , float deltaFar )` |
| [`math\linear\glm_persp_sizes_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L401) | returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_persp_sizes_lh_no ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glm_perspective_default_infinite_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L179) | set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_perspective_default_infinite_lh_no ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_default_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L165) | set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_perspective_default_lh_no ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_infinite_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L138) | set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_perspective_infinite_lh_no ( float fovy , float aspect , float nearZ , mat4 dest )` |
| [`math\linear\glm_perspective_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L107) | set up perspective projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_perspective_lh_no ( float fovy , float aspect , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_perspective_resize_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_no.h#L194) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glm_perspective_resize_lh_no ( float aspect , mat4 proj )` |

#### `cglm/clipspace/persp_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_frustum_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L71) | set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_frustum_lh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_persp_aspect_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L431) | returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glm_persp_aspect_lh_zo ( mat4 proj )` |
| [`math\linear\glm_persp_decomp_far_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L365) | decomposes far value of perspective projection with angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_decomp_far_lh_zo ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glm_persp_decomp_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L239) | decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_decomp_lh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_near_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L379) | decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_decomp_near_lh_zo ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glm_persp_decomp_x_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L293) | decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis) `CGLM_INLINE void glm_persp_decomp_x_lh_zo ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_y_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L318) | decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. y stands for y axis (top / bottom axis) `CGLM_INLINE void glm_persp_decomp_y_lh_zo ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glm_persp_decomp_z_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L343) | decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. z stands for z axis (near / far axis) `CGLM_INLINE void glm_persp_decomp_z_lh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glm_persp_decompv_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L278) | decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. this makes easy to get all values at once `CGLM_INLINE void glm_persp_decompv_lh_zo ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glm_persp_fovy_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L419) | returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glm_persp_fovy_lh_zo ( mat4 proj )` |
| [`math\linear\glm_persp_move_far_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L165) | extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one. `CGLM_INLINE void glm_persp_move_far_lh_zo ( mat4 proj , float deltaFar )` |
| [`math\linear\glm_persp_sizes_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L394) | returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_sizes_lh_zo ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glm_perspective_default_infinite_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L203) | set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_default_infinite_lh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_default_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L189) | set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_default_lh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_infinite_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L136) | set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_infinite_lh_zo ( float fovy , float aspect , float nearZ , mat4 dest )` |
| [`math\linear\glm_perspective_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L105) | set up perspective projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_lh_zo ( float fovy , float aspect , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_perspective_resize_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_lh_zo.h#L217) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized `CGLM_INLINE void glm_perspective_resize_lh_zo ( float aspect , mat4 proj )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
