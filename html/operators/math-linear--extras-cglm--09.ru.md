# cglm — cglm/struct/vec2.h … cglm/util.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/struct/vec2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_vec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L85) | init vec2 using vec2 `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2 ( vec3s v3 )` |
| [`math\linear\glms_vec2_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L220) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_add ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L357) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_addadd ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L235) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_adds ( vec2s a , float s )` |
| [`math\linear\glms_vec2_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L469) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_addsub ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L588) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_center ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L660) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_clamp ( vec2s v , float minVal , float maxVal )` |
| [`math\linear\glms_vec2_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L177) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_cross ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L603) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_distance ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L616) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_distance2 ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L325) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_div ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L340) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_divs ( vec2s a , float s )` |
| [`math\linear\glms_vec2_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L161) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_dot ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L677) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_lerp ( vec2s from , vec2s to , float t )` |
| [`math\linear\glms_vec2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L706) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_make ( const float * __restrict src )` |
| [`math\linear\glms_vec2_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L421) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_maxadd ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L517) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_maxsub ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L629) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_maxv ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L437) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_minadd ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L533) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_minsub ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L644) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_minv ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L280) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_mul ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L389) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_muladd ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L405) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_muladds ( vec2s a , float s , vec2s dest )` |
| [`math\linear\glms_vec2_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L485) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_mulsub ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L501) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_mulsubs ( vec2s a , float s , vec2s dest )` |
| [`math\linear\glms_vec2_negate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L546) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_negate ( vec2s v )` |
| [`math\linear\glms_vec2_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L207) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_norm ( vec2s v )` |
| [`math\linear\glms_vec2_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L194) | `static inline __attribute ( ( always_inline ) ) float glms_vec2_norm2 ( vec2s v )` |
| [`math\linear\glms_vec2_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L559) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_normalize ( vec2s v )` |
| [`math\linear\glms_vec2_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L145) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_one ( void )` |
| [`math\linear\glms_vec2_pack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L100) | `static inline __attribute ( ( always_inline ) ) void glms_vec2_pack ( vec2s dst [ ] , vec2 src [ ] , size_t len )` |
| [`math\linear\glms_vec2_reflect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L721) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_reflect ( vec2s v , vec2s n )` |
| [`math\linear\glms_vec2_refract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L743) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec2_refract ( vec2s v , vec2s n , float eta , vec2s * __restrict dest )` |
| [`math\linear\glms_vec2_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L573) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_rotate ( vec2s v , float angle )` |
| [`math\linear\glms_vec2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L295) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_scale ( vec2s v , float s )` |
| [`math\linear\glms_vec2_scale_as`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L310) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_scale_as ( vec2s v , float s )` |
| [`math\linear\glms_vec2_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L692) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_step ( vec2s edge , vec2s x )` |
| [`math\linear\glms_vec2_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L250) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_sub ( vec2s a , vec2s b )` |
| [`math\linear\glms_vec2_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L373) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_subadd ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L265) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_subs ( vec2s a , float s )` |
| [`math\linear\glms_vec2_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L453) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_subsub ( vec2s a , vec2s b , vec2s dest )` |
| [`math\linear\glms_vec2_unpack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L117) | `static inline __attribute ( ( always_inline ) ) void glms_vec2_unpack ( vec2 dst [ ] , vec2s src [ ] , size_t len )` |
| [`math\linear\glms_vec2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec2.h#L132) | `static inline __attribute ( ( always_inline ) ) vec2s glms_vec2_zero ( void )` |

#### `cglm/struct/vec3-ext.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_vec3_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L217) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_abs ( vec3s v )` |
| [`math\linear\glms_vec3_broadcast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L56) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_broadcast ( float val )` |
| [`math\linear\glms_vec3_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L84) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_eq ( vec3s v , float val )` |
| [`math\linear\glms_vec3_eq_all`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L107) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_eq_all ( vec3s v )` |
| [`math\linear\glms_vec3_eq_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L96) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_eq_eps ( vec3s v , float val )` |
| [`math\linear\glms_vec3_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L119) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_eqv ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_eqv_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L131) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_eqv_eps ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L70) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_fill ( float val )` |
| [`math\linear\glms_vec3_floor`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L245) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_floor ( vec3s v )` |
| [`math\linear\glms_vec3_fract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L231) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_fract ( vec3s v )` |
| [`math\linear\glms_vec3_hadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L307) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_hadd ( vec3s v )` |
| [`math\linear\glms_vec3_isinf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L177) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_isinf ( vec3s v )` |
| [`math\linear\glms_vec3_isnan`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L165) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_isnan ( vec3s v )` |
| [`math\linear\glms_vec3_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L189) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_isvalid ( vec3s v )` |
| [`math\linear\glms_vec3_max`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L142) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_max ( vec3s v )` |
| [`math\linear\glms_vec3_min`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L153) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_min ( vec3s v )` |
| [`math\linear\glms_vec3_mods`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L260) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_mods ( vec3s v , float s )` |
| [`math\linear\glms_vec3_sign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L203) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_sign ( vec3s v )` |
| [`math\linear\glms_vec3_sqrt`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L319) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_sqrt ( vec3s v )` |
| [`math\linear\glms_vec3_stepr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L292) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_stepr ( vec3s edge , float x )` |
| [`math\linear\glms_vec3_steps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L276) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_steps ( float edge , vec3s x )` |

#### `cglm/struct/vec3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1012) | `static inline __attribute ( ( always_inline ) ) vec3s glms_cross ( vec3s a , vec3s b )` |
| [`math\linear\glms_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1029) | `static inline __attribute ( ( always_inline ) ) float glms_dot ( vec3s a , vec3s b )` |
| [`math\linear\glms_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1043) | normalize vec3 and store result in same vec `static inline __attribute ( ( always_inline ) ) vec3s glms_normalize ( vec3s v )` |
| [`math\linear\glms_vec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L121) | init vec3 using vec4 `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3 ( vec4s v4 )` |
| [`math\linear\glms_vec3_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L279) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_add ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L416) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_addadd ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L294) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_adds ( vec3s a , float s )` |
| [`math\linear\glms_vec3_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L528) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_addsub ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_angle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L676) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_angle ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L755) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_center ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L841) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_clamp ( vec3s v , float minVal , float maxVal )` |
| [`math\linear\glms_vec3_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L645) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_cross ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_crossn`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L660) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_crossn ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L770) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_distance ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L783) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_distance2 ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L384) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_div ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L399) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_divs ( vec3s a , float s )` |
| [`math\linear\glms_vec3_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L197) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_dot ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_faceforward`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1091) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_faceforward ( vec3s n , vec3s v , vec3s nref )` |
| [`math\linear\glms_vec3_flipsign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L605) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_flipsign ( vec3s v )` |
| [`math\linear\glms_vec3_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L858) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_lerp ( vec3s from , vec3s to , float t )` |
| [`math\linear\glms_vec3_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L876) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_lerpc ( vec3s from , vec3s to , float t )` |
| [`math\linear\glms_vec3_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1073) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_make ( const float * __restrict src )` |
| [`math\linear\glms_vec3_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L480) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_maxadd ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L576) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_maxsub ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L796) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_maxv ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L496) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_minadd ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L592) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_minsub ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L811) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_minv ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_mix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L894) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_mix ( vec3s from , vec3s to , float t )` |
| [`math\linear\glms_vec3_mixc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L912) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_mixc ( vec3s from , vec3s to , float t )` |
| [`math\linear\glms_vec3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L339) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_mul ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L448) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_muladd ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L464) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_muladds ( vec3s a , float s , vec3s dest )` |
| [`math\linear\glms_vec3_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L544) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_mulsub ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L560) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_mulsubs ( vec3s a , float s , vec3s dest )` |
| [`math\linear\glms_vec3_negate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L618) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_negate ( vec3s v )` |
| [`math\linear\glms_vec3_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L227) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_norm ( vec3s v )` |
| [`math\linear\glms_vec3_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L214) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_norm2 ( vec3s v )` |
| [`math\linear\glms_vec3_norm_inf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L266) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_norm_inf ( vec3s v )` |
| [`math\linear\glms_vec3_norm_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L247) | `static inline __attribute ( ( always_inline ) ) float glms_vec3_norm_one ( vec3s v )` |
| [`math\linear\glms_vec3_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L631) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_normalize ( vec3s v )` |
| [`math\linear\glms_vec3_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L181) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_one ( void )` |
| [`math\linear\glms_vec3_ortho`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L825) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_ortho ( vec3s v )` |
| [`math\linear\glms_vec3_pack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L136) | `static inline __attribute ( ( always_inline ) ) void glms_vec3_pack ( vec3s dst [ ] , vec3 src [ ] , size_t len )` |
| [`math\linear\glms_vec3_proj`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L740) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_proj ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_reflect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1106) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_reflect ( vec3s v , vec3s n )` |
| [`math\linear\glms_vec3_refract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1128) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec3_refract ( vec3s v , vec3s n , float eta , vec3s * __restrict dest )` |
| [`math\linear\glms_vec3_rotate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L690) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_rotate ( vec3s v , float angle , vec3s axis )` |
| [`math\linear\glms_vec3_rotate_m3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L725) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_rotate_m3 ( mat3s m , vec3s v )` |
| [`math\linear\glms_vec3_rotate_m4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L710) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_rotate_m4 ( mat4s m , vec3s v )` |
| [`math\linear\glms_vec3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L354) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_scale ( vec3s v , float s )` |
| [`math\linear\glms_vec3_scale_as`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L369) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_scale_as ( vec3s v , float s )` |
| [`math\linear\glms_vec3_smoothinterp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L977) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_smoothinterp ( vec3s from , vec3s to , float t )` |
| [`math\linear\glms_vec3_smoothinterpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L995) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_smoothinterpc ( vec3s from , vec3s to , float t )` |
| [`math\linear\glms_vec3_smoothstep`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L959) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_smoothstep ( vec3s edge0 , vec3s edge1 , vec3s x )` |
| [`math\linear\glms_vec3_smoothstep_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L943) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_smoothstep_uni ( float edge0 , float edge1 , vec3s x )` |
| [`math\linear\glms_vec3_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L927) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_step ( vec3s edge , vec3s x )` |
| [`math\linear\glms_vec3_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L309) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_sub ( vec3s a , vec3s b )` |
| [`math\linear\glms_vec3_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L432) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_subadd ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L324) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_subs ( vec3s a , float s )` |
| [`math\linear\glms_vec3_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L512) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_subsub ( vec3s a , vec3s b , vec3s dest )` |
| [`math\linear\glms_vec3_swizzle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1059) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_swizzle ( vec3s v , int mask )` |
| [`math\linear\glms_vec3_unpack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L153) | `static inline __attribute ( ( always_inline ) ) void glms_vec3_unpack ( vec3 dst [ ] , vec3s src [ ] , size_t len )` |
| [`math\linear\glms_vec3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L168) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec3_zero ( void )` |

#### `cglm/struct/vec4-ext.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_vec4_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L217) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_abs ( vec4s v )` |
| [`math\linear\glms_vec4_broadcast`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L56) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_broadcast ( float val )` |
| [`math\linear\glms_vec4_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L84) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_eq ( vec4s v , float val )` |
| [`math\linear\glms_vec4_eq_all`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L107) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_eq_all ( vec4s v )` |
| [`math\linear\glms_vec4_eq_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L96) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_eq_eps ( vec4s v , float val )` |
| [`math\linear\glms_vec4_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L119) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_eqv ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_eqv_eps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L131) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_eqv_eps ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L70) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_fill ( float val )` |
| [`math\linear\glms_vec4_floor`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L245) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_floor ( vec4s v )` |
| [`math\linear\glms_vec4_fract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L231) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_fract ( vec4s v )` |
| [`math\linear\glms_vec4_hadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L307) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_hadd ( vec4s v )` |
| [`math\linear\glms_vec4_isinf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L177) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_isinf ( vec4s v )` |
| [`math\linear\glms_vec4_isnan`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L165) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_isnan ( vec4s v )` |
| [`math\linear\glms_vec4_isvalid`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L189) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_isvalid ( vec4s v )` |
| [`math\linear\glms_vec4_max`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L142) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_max ( vec4s v )` |
| [`math\linear\glms_vec4_min`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L153) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_min ( vec4s v )` |
| [`math\linear\glms_vec4_mods`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L260) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_mods ( vec4s v , float s )` |
| [`math\linear\glms_vec4_sign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L203) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_sign ( vec4s v )` |
| [`math\linear\glms_vec4_sqrt`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L319) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_sqrt ( vec4s v )` |
| [`math\linear\glms_vec4_stepr`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L292) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_stepr ( vec4s edge , float x )` |
| [`math\linear\glms_vec4_steps`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L276) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_steps ( float edge , vec4s x )` |

#### `cglm/struct/vec4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_vec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L105) | init vec4 using vec3 `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4 ( vec3s v3 , float last )` |
| [`math\linear\glms_vec4_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L307) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_add ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L444) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_addadd ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L322) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_adds ( vec4s v , float s )` |
| [`math\linear\glms_vec4_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L556) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_addsub ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L717) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_clamp ( vec4s v , float minVal , float maxVal )` |
| [`math\linear\glms_vec4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L133) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_copy ( vec4s v )` |
| [`math\linear\glms_vec4_copy3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L119) | `static inline __attribute ( ( always_inline ) ) vec3s glms_vec4_copy3 ( vec4s v )` |
| [`math\linear\glms_vec4_cubic`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L885) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_cubic ( float s )` |
| [`math\linear\glms_vec4_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L660) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_distance ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L673) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_distance2 ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L412) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_div ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L427) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_divs ( vec4s v , float s )` |
| [`math\linear\glms_vec4_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L225) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_dot ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L734) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_lerp ( vec4s from , vec4s to , float t )` |
| [`math\linear\glms_vec4_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L752) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_lerpc ( vec4s from , vec4s to , float t )` |
| [`math\linear\glms_vec4_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L916) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_make ( const float * __restrict src )` |
| [`math\linear\glms_vec4_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L508) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_maxadd ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L604) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_maxsub ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L686) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_maxv ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L524) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_minadd ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L620) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_minsub ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L701) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_minv ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_mix`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L770) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_mix ( vec4s from , vec4s to , float t )` |
| [`math\linear\glms_vec4_mixc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L788) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_mixc ( vec4s from , vec4s to , float t )` |
| [`math\linear\glms_vec4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L367) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_mul ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L476) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_muladd ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L492) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_muladds ( vec4s a , float s , vec4s dest )` |
| [`math\linear\glms_vec4_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L572) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_mulsub ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L588) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_mulsubs ( vec4s a , float s , vec4s dest )` |
| [`math\linear\glms_vec4_negate`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L633) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_negate ( vec4s v )` |
| [`math\linear\glms_vec4_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L255) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_norm ( vec4s v )` |
| [`math\linear\glms_vec4_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L242) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_norm2 ( vec4s v )` |
| [`math\linear\glms_vec4_norm_inf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L294) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_norm_inf ( vec4s v )` |
| [`math\linear\glms_vec4_norm_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L275) | `static inline __attribute ( ( always_inline ) ) float glms_vec4_norm_one ( vec4s v )` |
| [`math\linear\glms_vec4_normalize`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L646) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_normalize ( vec4s v )` |
| [`math\linear\glms_vec4_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L209) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_one ( void )` |
| [`math\linear\glms_vec4_pack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L164) | `static inline __attribute ( ( always_inline ) ) void glms_vec4_pack ( vec4s dst [ ] , vec4 src [ ] , size_t len )` |
| [`math\linear\glms_vec4_reflect`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L931) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_reflect ( vec4s v , vec4s n )` |
| [`math\linear\glms_vec4_refract`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L957) | `static inline __attribute ( ( always_inline ) ) _Bool glms_vec4_refract ( vec4s v , vec4s n , float eta , vec4s * __restrict dest )` |
| [`math\linear\glms_vec4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L382) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_scale ( vec4s v , float s )` |
| [`math\linear\glms_vec4_scale_as`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L397) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_scale_as ( vec4s v , float s )` |
| [`math\linear\glms_vec4_smoothinterp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L853) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_smoothinterp ( vec4s from , vec4s to , float t )` |
| [`math\linear\glms_vec4_smoothinterpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L871) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_smoothinterpc ( vec4s from , vec4s to , float t )` |
| [`math\linear\glms_vec4_smoothstep`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L835) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_smoothstep ( vec4s edge0 , vec4s edge1 , vec4s x )` |
| [`math\linear\glms_vec4_smoothstep_uni`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L819) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_smoothstep_uni ( float edge0 , float edge1 , vec4s x )` |
| [`math\linear\glms_vec4_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L803) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_step ( vec4s edge , vec4s x )` |
| [`math\linear\glms_vec4_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L337) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_sub ( vec4s a , vec4s b )` |
| [`math\linear\glms_vec4_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L460) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_subadd ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L352) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_subs ( vec4s v , float s )` |
| [`math\linear\glms_vec4_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L540) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_subsub ( vec4s a , vec4s b , vec4s dest )` |
| [`math\linear\glms_vec4_swizzle`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L902) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_swizzle ( vec4s v , int mask )` |
| [`math\linear\glms_vec4_ucopy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L149) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_ucopy ( vec4s v )` |
| [`math\linear\glms_vec4_unpack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L181) | `static inline __attribute ( ( always_inline ) ) void glms_vec4_unpack ( vec4 dst [ ] , vec4s src [ ] , size_t len )` |
| [`math\linear\glms_vec4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L196) | `static inline __attribute ( ( always_inline ) ) vec4s glms_vec4_zero ( void )` |

#### `cglm/util.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L191) | clamp a number between min and max `static inline __attribute ( ( always_inline ) ) float glm_clamp ( float val , float minVal , float maxVal )` |
| [`math\linear\glm_clamp_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L202) | clamp a number to zero and one `static inline __attribute ( ( always_inline ) ) float glm_clamp_zo ( float val )` |
| [`math\linear\glm_deg`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L85) | convert radians to degree `static inline __attribute ( ( always_inline ) ) float glm_deg ( float rad )` |
| [`math\linear\glm_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L323) | check if two float equal with using EPSILON `static inline __attribute ( ( always_inline ) ) _Bool glm_eq ( float a , float b )` |
| [`math\linear\glm_imax`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L176) | find maximum of given two values `static inline __attribute ( ( always_inline ) ) int glm_imax ( int a , int b )` |
| [`math\linear\glm_imin`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L160) | find minimum of given two values `static inline __attribute ( ( always_inline ) ) int glm_imin ( int a , int b )` |
| [`math\linear\glm_lerp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L217) | linear interpolation between two numbers `static inline __attribute ( ( always_inline ) ) float glm_lerp ( float from , float to , float t )` |
| [`math\linear\glm_lerpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L232) | clamped linear interpolation between two numbers `static inline __attribute ( ( always_inline ) ) float glm_lerpc ( float from , float to , float t )` |
| [`math\linear\glm_make_deg`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L107) | convert existing radians to degree. this will override radians value `static inline __attribute ( ( always_inline ) ) void glm_make_deg ( float * rad )` |
| [`math\linear\glm_make_rad`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L96) | convert existing degree to radians. this will override degrees value `static inline __attribute ( ( always_inline ) ) void glm_make_rad ( float * deg )` |
| [`math\linear\glm_max`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L144) | find maximum of given two values `static inline __attribute ( ( always_inline ) ) float glm_max ( float a , float b )` |
| [`math\linear\glm_min`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L130) | find minimum of given two values `static inline __attribute ( ( always_inline ) ) float glm_min ( float a , float b )` |
| [`math\linear\glm_percent`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L338) | percentage of current value between start and end value `static inline __attribute ( ( always_inline ) ) float glm_percent ( float from , float to , float current )` |
| [`math\linear\glm_percentc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L356) | clamped percentage of current value between start and end value `static inline __attribute ( ( always_inline ) ) float glm_percentc ( float from , float to , float current )` |
| [`math\linear\glm_pow2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L118) | multiplies given parameter with itself = x \* x or powf(x, 2) `static inline __attribute ( ( always_inline ) ) float glm_pow2 ( float x )` |
| [`math\linear\glm_rad`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L74) | convert degree to radians `static inline __attribute ( ( always_inline ) ) float glm_rad ( float deg )` |
| [`math\linear\glm_sign`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L50) | get sign of 32 bit integer as +1, -1, 0 `static inline __attribute ( ( always_inline ) ) int glm_sign ( int val )` |
| [`math\linear\glm_signf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L63) | get sign of 32 bit float as +1, -1, 0 `static inline __attribute ( ( always_inline ) ) float glm_signf ( float val )` |
| [`math\linear\glm_smooth`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L264) | `static inline __attribute ( ( always_inline ) ) float glm_smooth ( float t )` |
| [`math\linear\glm_smoothinterp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L296) | smoothstep interpolation between two numbers `static inline __attribute ( ( always_inline ) ) float glm_smoothinterp ( float from , float to , float t )` |
| [`math\linear\glm_smoothinterpc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L311) | clamped smoothstep interpolation between two numbers `static inline __attribute ( ( always_inline ) ) float glm_smoothinterpc ( float from , float to , float t )` |
| [`math\linear\glm_smoothstep`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L279) | threshold function with a smooth transition (according to OpenCL specs) `static inline __attribute ( ( always_inline ) ) float glm_smoothstep ( float edge0 , float edge1 , float x )` |
| [`math\linear\glm_step`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L245) | `static inline __attribute ( ( always_inline ) ) float glm_step ( float edge , float x )` |
| [`math\linear\glm_swapf`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/util.h#L368) | swap two float values `static inline __attribute ( ( always_inline ) ) void glm_swapf ( float * __restrict a , float * __restrict b )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
