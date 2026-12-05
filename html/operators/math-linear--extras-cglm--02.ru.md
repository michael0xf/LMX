# cglm — cglm/call/clipspace/persp_lh_zo.h … cglm/call/mat2.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Пример

Вычисление quadratic ease-in в точках 0, 0.5 и 1.

```lmx
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: C99Direct_capi_849d06d403a165fa\invoke(t := t)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `t` | `0.5` — Interpolation input. |

В проверке примера ожидается: `0.25`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/extras_cglm.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/call/clipspace/persp_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_frustum_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L18) | `CGLM_EXPORT void glmc_frustum_lh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_persp_aspect_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L86) | `CGLM_EXPORT float glmc_persp_aspect_lh_zo ( mat4 proj )` |
| [`math\linear\glmc_persp_decomp_far_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L70) | `CGLM_EXPORT void glmc_persp_decomp_far_lh_zo ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decomp_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L41) | `CGLM_EXPORT void glmc_persp_decomp_lh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_near_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L74) | `CGLM_EXPORT void glmc_persp_decomp_near_lh_zo ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glmc_persp_decomp_x_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L52) | `CGLM_EXPORT void glmc_persp_decomp_x_lh_zo ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_y_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L58) | `CGLM_EXPORT void glmc_persp_decomp_y_lh_zo ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glmc_persp_decomp_z_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L64) | `CGLM_EXPORT void glmc_persp_decomp_z_lh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decompv_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L48) | `CGLM_EXPORT void glmc_persp_decompv_lh_zo ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glmc_persp_fovy_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L82) | `CGLM_EXPORT float glmc_persp_fovy_lh_zo ( mat4 proj )` |
| [`math\linear\glmc_persp_move_far_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L37) | `CGLM_EXPORT void glmc_persp_move_far_lh_zo ( mat4 proj , float deltaFar )` |
| [`math\linear\glmc_persp_sizes_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L78) | `CGLM_EXPORT void glmc_persp_sizes_lh_zo ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glmc_perspective_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L25) | `CGLM_EXPORT void glmc_perspective_lh_zo ( float fovy , float aspect , float nearVal , float farVal , mat4 dest )` |
| [`math\linear\glmc_perspective_resize_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_lh_zo.h#L33) | `CGLM_EXPORT void glmc_perspective_resize_lh_zo ( float aspect , mat4 proj )` |

#### `cglm/call/clipspace/persp_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_frustum_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L18) | `CGLM_EXPORT void glmc_frustum_rh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_persp_aspect_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L86) | `CGLM_EXPORT float glmc_persp_aspect_rh_no ( mat4 proj )` |
| [`math\linear\glmc_persp_decomp_far_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L70) | `CGLM_EXPORT void glmc_persp_decomp_far_rh_no ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decomp_near_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L74) | `CGLM_EXPORT void glmc_persp_decomp_near_rh_no ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glmc_persp_decomp_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L41) | `CGLM_EXPORT void glmc_persp_decomp_rh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_x_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L52) | `CGLM_EXPORT void glmc_persp_decomp_x_rh_no ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_y_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L58) | `CGLM_EXPORT void glmc_persp_decomp_y_rh_no ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glmc_persp_decomp_z_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L64) | `CGLM_EXPORT void glmc_persp_decomp_z_rh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decompv_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L48) | `CGLM_EXPORT void glmc_persp_decompv_rh_no ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glmc_persp_fovy_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L82) | `CGLM_EXPORT float glmc_persp_fovy_rh_no ( mat4 proj )` |
| [`math\linear\glmc_persp_move_far_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L37) | `CGLM_EXPORT void glmc_persp_move_far_rh_no ( mat4 proj , float deltaFar )` |
| [`math\linear\glmc_persp_sizes_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L78) | `CGLM_EXPORT void glmc_persp_sizes_rh_no ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glmc_perspective_resize_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L33) | `CGLM_EXPORT void glmc_perspective_resize_rh_no ( float aspect , mat4 proj )` |
| [`math\linear\glmc_perspective_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_no.h#L25) | `CGLM_EXPORT void glmc_perspective_rh_no ( float fovy , float aspect , float nearVal , float farVal , mat4 dest )` |

#### `cglm/call/clipspace/persp_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_frustum_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L18) | `CGLM_EXPORT void glmc_frustum_rh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glmc_persp_aspect_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L86) | `CGLM_EXPORT float glmc_persp_aspect_rh_zo ( mat4 proj )` |
| [`math\linear\glmc_persp_decomp_far_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L70) | `CGLM_EXPORT void glmc_persp_decomp_far_rh_zo ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decomp_near_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L74) | `CGLM_EXPORT void glmc_persp_decomp_near_rh_zo ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glmc_persp_decomp_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L41) | `CGLM_EXPORT void glmc_persp_decomp_rh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_x_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L52) | `CGLM_EXPORT void glmc_persp_decomp_x_rh_zo ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glmc_persp_decomp_y_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L58) | `CGLM_EXPORT void glmc_persp_decomp_y_rh_zo ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glmc_persp_decomp_z_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L64) | `CGLM_EXPORT void glmc_persp_decomp_z_rh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glmc_persp_decompv_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L48) | `CGLM_EXPORT void glmc_persp_decompv_rh_zo ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glmc_persp_fovy_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L82) | `CGLM_EXPORT float glmc_persp_fovy_rh_zo ( mat4 proj )` |
| [`math\linear\glmc_persp_move_far_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L37) | `CGLM_EXPORT void glmc_persp_move_far_rh_zo ( mat4 proj , float deltaFar )` |
| [`math\linear\glmc_persp_sizes_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L78) | `CGLM_EXPORT void glmc_persp_sizes_rh_zo ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glmc_perspective_resize_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L33) | `CGLM_EXPORT void glmc_perspective_resize_rh_zo ( float aspect , mat4 proj )` |
| [`math\linear\glmc_perspective_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/persp_rh_zo.h#L25) | `CGLM_EXPORT void glmc_perspective_rh_zo ( float fovy , float aspect , float nearVal , float farVal , mat4 dest )` |

#### `cglm/call/clipspace/project_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_project_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/project_no.h#L22) | `CGLM_EXPORT void glmc_project_no ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glmc_project_z_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/project_no.h#L26) | `CGLM_EXPORT float glmc_project_z_no ( vec3 pos , mat4 m )` |
| [`math\linear\glmc_unprojecti_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/project_no.h#L18) | `CGLM_EXPORT void glmc_unprojecti_no ( vec3 pos , mat4 invMat , vec4 vp , vec3 dest )` |

#### `cglm/call/clipspace/project_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_project_z_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/project_zo.h#L26) | `CGLM_EXPORT float glmc_project_z_zo ( vec3 pos , mat4 m )` |
| [`math\linear\glmc_project_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/project_zo.h#L22) | `CGLM_EXPORT void glmc_project_zo ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glmc_unprojecti_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/project_zo.h#L18) | `CGLM_EXPORT void glmc_unprojecti_zo ( vec3 pos , mat4 invMat , vec4 vp , vec3 dest )` |

#### `cglm/call/clipspace/view_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_look_anyup_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_lh_no.h#L26) | `CGLM_EXPORT void glmc_look_anyup_lh_no ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glmc_look_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_lh_no.h#L22) | `CGLM_EXPORT void glmc_look_lh_no ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glmc_lookat_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_lh_no.h#L18) | `CGLM_EXPORT void glmc_lookat_lh_no ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/call/clipspace/view_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_look_anyup_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_lh_zo.h#L26) | `CGLM_EXPORT void glmc_look_anyup_lh_zo ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glmc_look_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_lh_zo.h#L22) | `CGLM_EXPORT void glmc_look_lh_zo ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glmc_lookat_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_lh_zo.h#L18) | `CGLM_EXPORT void glmc_lookat_lh_zo ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/call/clipspace/view_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_look_anyup_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_rh_no.h#L26) | `CGLM_EXPORT void glmc_look_anyup_rh_no ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glmc_look_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_rh_no.h#L22) | `CGLM_EXPORT void glmc_look_rh_no ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glmc_lookat_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_rh_no.h#L18) | `CGLM_EXPORT void glmc_lookat_rh_no ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/call/clipspace/view_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_look_anyup_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_rh_zo.h#L26) | `CGLM_EXPORT void glmc_look_anyup_rh_zo ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glmc_look_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_rh_zo.h#L22) | `CGLM_EXPORT void glmc_look_rh_zo ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glmc_lookat_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/clipspace/view_rh_zo.h#L18) | `CGLM_EXPORT void glmc_lookat_rh_zo ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/call/curve.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_smc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/curve.h#L18) | `CGLM_EXPORT float glmc_smc ( float s , mat4 m , vec4 c )` |

#### `cglm/call/ease.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ease_back_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L106) | `CGLM_EXPORT float glmc_ease_back_in ( float t )` |
| [`math\linear\glmc_ease_back_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L114) | `CGLM_EXPORT float glmc_ease_back_inout ( float t )` |
| [`math\linear\glmc_ease_back_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L110) | `CGLM_EXPORT float glmc_ease_back_out ( float t )` |
| [`math\linear\glmc_ease_bounce_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L134) | `CGLM_EXPORT float glmc_ease_bounce_in ( float t )` |
| [`math\linear\glmc_ease_bounce_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L138) | `CGLM_EXPORT float glmc_ease_bounce_inout ( float t )` |
| [`math\linear\glmc_ease_bounce_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L130) | `CGLM_EXPORT float glmc_ease_bounce_out ( float t )` |
| [`math\linear\glmc_ease_circ_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L94) | `CGLM_EXPORT float glmc_ease_circ_in ( float t )` |
| [`math\linear\glmc_ease_circ_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L102) | `CGLM_EXPORT float glmc_ease_circ_inout ( float t )` |
| [`math\linear\glmc_ease_circ_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L98) | `CGLM_EXPORT float glmc_ease_circ_out ( float t )` |
| [`math\linear\glmc_ease_cubic_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L46) | `CGLM_EXPORT float glmc_ease_cubic_in ( float t )` |
| [`math\linear\glmc_ease_cubic_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L54) | `CGLM_EXPORT float glmc_ease_cubic_inout ( float t )` |
| [`math\linear\glmc_ease_cubic_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L50) | `CGLM_EXPORT float glmc_ease_cubic_out ( float t )` |
| [`math\linear\glmc_ease_elast_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L118) | `CGLM_EXPORT float glmc_ease_elast_in ( float t )` |
| [`math\linear\glmc_ease_elast_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L126) | `CGLM_EXPORT float glmc_ease_elast_inout ( float t )` |
| [`math\linear\glmc_ease_elast_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L122) | `CGLM_EXPORT float glmc_ease_elast_out ( float t )` |
| [`math\linear\glmc_ease_exp_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L82) | `CGLM_EXPORT float glmc_ease_exp_in ( float t )` |
| [`math\linear\glmc_ease_exp_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L90) | `CGLM_EXPORT float glmc_ease_exp_inout ( float t )` |
| [`math\linear\glmc_ease_exp_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L86) | `CGLM_EXPORT float glmc_ease_exp_out ( float t )` |
| [`math\linear\glmc_ease_linear`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L18) | `CGLM_EXPORT float glmc_ease_linear ( float t )` |
| [`math\linear\glmc_ease_quad_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L34) | `CGLM_EXPORT float glmc_ease_quad_in ( float t )` |
| [`math\linear\glmc_ease_quad_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L42) | `CGLM_EXPORT float glmc_ease_quad_inout ( float t )` |
| [`math\linear\glmc_ease_quad_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L38) | `CGLM_EXPORT float glmc_ease_quad_out ( float t )` |
| [`math\linear\glmc_ease_quart_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L58) | `CGLM_EXPORT float glmc_ease_quart_in ( float t )` |
| [`math\linear\glmc_ease_quart_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L66) | `CGLM_EXPORT float glmc_ease_quart_inout ( float t )` |
| [`math\linear\glmc_ease_quart_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L62) | `CGLM_EXPORT float glmc_ease_quart_out ( float t )` |
| [`math\linear\glmc_ease_quint_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L70) | `CGLM_EXPORT float glmc_ease_quint_in ( float t )` |
| [`math\linear\glmc_ease_quint_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L78) | `CGLM_EXPORT float glmc_ease_quint_inout ( float t )` |
| [`math\linear\glmc_ease_quint_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L74) | `CGLM_EXPORT float glmc_ease_quint_out ( float t )` |
| [`math\linear\glmc_ease_sine_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L22) | `CGLM_EXPORT float glmc_ease_sine_in ( float t )` |
| [`math\linear\glmc_ease_sine_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L30) | `CGLM_EXPORT float glmc_ease_sine_inout ( float t )` |
| [`math\linear\glmc_ease_sine_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L26) | `CGLM_EXPORT float glmc_ease_sine_out ( float t )` |

#### `cglm/call/euler.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_euler`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L22) | `CGLM_EXPORT void glmc_euler ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_angles`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L18) | `CGLM_EXPORT void glmc_euler_angles ( mat4 m , vec3 dest )` |
| [`math\linear\glmc_euler_by_order`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L50) | `CGLM_EXPORT void glmc_euler_by_order ( vec3 angles , glm_euler_seq axis , mat4 dest )` |
| [`math\linear\glmc_euler_xyz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L26) | `CGLM_EXPORT void glmc_euler_xyz ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_xyz_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L54) | `CGLM_EXPORT void glmc_euler_xyz_quat ( vec3 angles , versor dest )` |
| [`math\linear\glmc_euler_xzy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L38) | `CGLM_EXPORT void glmc_euler_xzy ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_xzy_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L58) | `CGLM_EXPORT void glmc_euler_xzy_quat ( vec3 angles , versor dest )` |
| [`math\linear\glmc_euler_yxz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L46) | `CGLM_EXPORT void glmc_euler_yxz ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_yxz_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L62) | `CGLM_EXPORT void glmc_euler_yxz_quat ( vec3 angles , versor dest )` |
| [`math\linear\glmc_euler_yzx`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L42) | `CGLM_EXPORT void glmc_euler_yzx ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_yzx_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L66) | `CGLM_EXPORT void glmc_euler_yzx_quat ( vec3 angles , versor dest )` |
| [`math\linear\glmc_euler_zxy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L34) | `CGLM_EXPORT void glmc_euler_zxy ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_zxy_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L70) | `CGLM_EXPORT void glmc_euler_zxy_quat ( vec3 angles , versor dest )` |
| [`math\linear\glmc_euler_zyx`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L30) | `CGLM_EXPORT void glmc_euler_zyx ( vec3 angles , mat4 dest )` |
| [`math\linear\glmc_euler_zyx_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/euler.h#L74) | `CGLM_EXPORT void glmc_euler_zyx_quat ( vec3 angles , versor dest )` |

#### `cglm/call/frustum.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_frustum_box`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/frustum.h#L30) | `CGLM_EXPORT void glmc_frustum_box ( vec4 corners [ 8 ] , mat4 m , vec3 box [ 2 ] )` |
| [`math\linear\glmc_frustum_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/frustum.h#L26) | `CGLM_EXPORT void glmc_frustum_center ( vec4 corners [ 8 ] , vec4 dest )` |
| [`math\linear\glmc_frustum_corners`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/frustum.h#L22) | `CGLM_EXPORT void glmc_frustum_corners ( mat4 invMat , vec4 dest [ 8 ] )` |
| [`math\linear\glmc_frustum_corners_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/frustum.h#L34) | `CGLM_EXPORT void glmc_frustum_corners_at ( vec4 corners [ 8 ] , float splitDist , float farDist , vec4 planeCorners [ 4 ] )` |
| [`math\linear\glmc_frustum_planes`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/frustum.h#L18) | `CGLM_EXPORT void glmc_frustum_planes ( mat4 m , vec4 dest [ 6 ] )` |

#### `cglm/call/io.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L25) | `CGLM_EXPORT void glmc_mat3_print ( mat3 matrix , FILE * __restrict ostream )` |
| [`math\linear\glmc_mat4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L20) | `CGLM_EXPORT void glmc_mat4_print ( mat4 matrix , FILE * __restrict ostream )` |
| [`math\linear\glmc_vec3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L35) | `CGLM_EXPORT void glmc_vec3_print ( vec3 vec , FILE * __restrict ostream )` |
| [`math\linear\glmc_vec4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L30) | `CGLM_EXPORT void glmc_vec4_print ( vec4 vec , FILE * __restrict ostream )` |
| [`math\linear\glmc_versor_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L40) | `CGLM_EXPORT void glmc_versor_print ( versor vec , FILE * __restrict ostream )` |

#### `cglm/call/ivec2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ivec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L18) | `CGLM_EXPORT void glmc_ivec2 ( int * __restrict v , ivec2 dest )` |
| [`math\linear\glmc_ivec2_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L174) | `CGLM_EXPORT void glmc_ivec2_abs ( ivec2 v , ivec2 dest )` |
| [`math\linear\glmc_ivec2_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L42) | `CGLM_EXPORT void glmc_ivec2_add ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L78) | `CGLM_EXPORT void glmc_ivec2_addadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L82) | `CGLM_EXPORT void glmc_ivec2_addadds ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L46) | `CGLM_EXPORT void glmc_ivec2_adds ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L118) | `CGLM_EXPORT void glmc_ivec2_addsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L122) | `CGLM_EXPORT void glmc_ivec2_addsubs ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L170) | `CGLM_EXPORT void glmc_ivec2_clamp ( ivec2 v , int minVal , int maxVal )` |
| [`math\linear\glmc_ivec2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L22) | `CGLM_EXPORT void glmc_ivec2_copy ( ivec2 a , ivec2 dest )` |
| [`math\linear\glmc_ivec2_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L38) | `CGLM_EXPORT int glmc_ivec2_cross ( ivec2 a , ivec2 b )` |
| [`math\linear\glmc_ivec2_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L146) | `CGLM_EXPORT float glmc_ivec2_distance ( ivec2 a , ivec2 b )` |
| [`math\linear\glmc_ivec2_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L142) | `CGLM_EXPORT int glmc_ivec2_distance2 ( ivec2 a , ivec2 b )` |
| [`math\linear\glmc_ivec2_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L66) | `CGLM_EXPORT void glmc_ivec2_div ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L70) | `CGLM_EXPORT void glmc_ivec2_divs ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L34) | `CGLM_EXPORT int glmc_ivec2_dot ( ivec2 a , ivec2 b )` |
| [`math\linear\glmc_ivec2_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L154) | `CGLM_EXPORT bool glmc_ivec2_eq ( ivec2 v , int val )` |
| [`math\linear\glmc_ivec2_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L158) | `CGLM_EXPORT bool glmc_ivec2_eqv ( ivec2 a , ivec2 b )` |
| [`math\linear\glmc_ivec2_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L150) | `CGLM_EXPORT void glmc_ivec2_fill ( ivec2 v , int val )` |
| [`math\linear\glmc_ivec2_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L102) | `CGLM_EXPORT void glmc_ivec2_maxadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L134) | `CGLM_EXPORT void glmc_ivec2_maxsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L162) | `CGLM_EXPORT void glmc_ivec2_maxv ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L106) | `CGLM_EXPORT void glmc_ivec2_minadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L138) | `CGLM_EXPORT void glmc_ivec2_minsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L166) | `CGLM_EXPORT void glmc_ivec2_minv ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_mod`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L74) | `CGLM_EXPORT void glmc_ivec2_mod ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L58) | `CGLM_EXPORT void glmc_ivec2_mul ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L94) | `CGLM_EXPORT void glmc_ivec2_muladd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L98) | `CGLM_EXPORT void glmc_ivec2_muladds ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L126) | `CGLM_EXPORT void glmc_ivec2_mulsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L130) | `CGLM_EXPORT void glmc_ivec2_mulsubs ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L30) | `CGLM_EXPORT void glmc_ivec2_one ( ivec2 v )` |
| [`math\linear\glmc_ivec2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L62) | `CGLM_EXPORT void glmc_ivec2_scale ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L50) | `CGLM_EXPORT void glmc_ivec2_sub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L86) | `CGLM_EXPORT void glmc_ivec2_subadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L90) | `CGLM_EXPORT void glmc_ivec2_subadds ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L54) | `CGLM_EXPORT void glmc_ivec2_subs ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L110) | `CGLM_EXPORT void glmc_ivec2_subsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glmc_ivec2_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L114) | `CGLM_EXPORT void glmc_ivec2_subsubs ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glmc_ivec2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec2.h#L26) | `CGLM_EXPORT void glmc_ivec2_zero ( ivec2 v )` |

#### `cglm/call/ivec3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ivec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L18) | `CGLM_EXPORT void glmc_ivec3 ( ivec4 v4 , ivec3 dest )` |
| [`math\linear\glmc_ivec3_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L178) | `CGLM_EXPORT void glmc_ivec3_abs ( ivec3 v , ivec3 dest )` |
| [`math\linear\glmc_ivec3_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L46) | `CGLM_EXPORT void glmc_ivec3_add ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L82) | `CGLM_EXPORT void glmc_ivec3_addadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L86) | `CGLM_EXPORT void glmc_ivec3_addadds ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L50) | `CGLM_EXPORT void glmc_ivec3_adds ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L122) | `CGLM_EXPORT void glmc_ivec3_addsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L126) | `CGLM_EXPORT void glmc_ivec3_addsubs ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L174) | `CGLM_EXPORT void glmc_ivec3_clamp ( ivec3 v , int minVal , int maxVal )` |
| [`math\linear\glmc_ivec3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L22) | `CGLM_EXPORT void glmc_ivec3_copy ( ivec3 a , ivec3 dest )` |
| [`math\linear\glmc_ivec3_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L150) | `CGLM_EXPORT float glmc_ivec3_distance ( ivec3 a , ivec3 b )` |
| [`math\linear\glmc_ivec3_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L146) | `CGLM_EXPORT int glmc_ivec3_distance2 ( ivec3 a , ivec3 b )` |
| [`math\linear\glmc_ivec3_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L70) | `CGLM_EXPORT void glmc_ivec3_div ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L74) | `CGLM_EXPORT void glmc_ivec3_divs ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L34) | `CGLM_EXPORT int glmc_ivec3_dot ( ivec3 a , ivec3 b )` |
| [`math\linear\glmc_ivec3_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L158) | `CGLM_EXPORT bool glmc_ivec3_eq ( ivec3 v , int val )` |
| [`math\linear\glmc_ivec3_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L162) | `CGLM_EXPORT bool glmc_ivec3_eqv ( ivec3 a , ivec3 b )` |
| [`math\linear\glmc_ivec3_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L154) | `CGLM_EXPORT void glmc_ivec3_fill ( ivec3 v , int val )` |
| [`math\linear\glmc_ivec3_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L106) | `CGLM_EXPORT void glmc_ivec3_maxadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L138) | `CGLM_EXPORT void glmc_ivec3_maxsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L166) | `CGLM_EXPORT void glmc_ivec3_maxv ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L110) | `CGLM_EXPORT void glmc_ivec3_minadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L142) | `CGLM_EXPORT void glmc_ivec3_minsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L170) | `CGLM_EXPORT void glmc_ivec3_minv ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_mod`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L78) | `CGLM_EXPORT void glmc_ivec3_mod ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L62) | `CGLM_EXPORT void glmc_ivec3_mul ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L98) | `CGLM_EXPORT void glmc_ivec3_muladd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L102) | `CGLM_EXPORT void glmc_ivec3_muladds ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L130) | `CGLM_EXPORT void glmc_ivec3_mulsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L134) | `CGLM_EXPORT void glmc_ivec3_mulsubs ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L42) | `CGLM_EXPORT int glmc_ivec3_norm ( ivec3 v )` |
| [`math\linear\glmc_ivec3_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L38) | `CGLM_EXPORT int glmc_ivec3_norm2 ( ivec3 v )` |
| [`math\linear\glmc_ivec3_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L30) | `CGLM_EXPORT void glmc_ivec3_one ( ivec3 v )` |
| [`math\linear\glmc_ivec3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L66) | `CGLM_EXPORT void glmc_ivec3_scale ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L54) | `CGLM_EXPORT void glmc_ivec3_sub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L90) | `CGLM_EXPORT void glmc_ivec3_subadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L94) | `CGLM_EXPORT void glmc_ivec3_subadds ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L58) | `CGLM_EXPORT void glmc_ivec3_subs ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L114) | `CGLM_EXPORT void glmc_ivec3_subsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glmc_ivec3_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L118) | `CGLM_EXPORT void glmc_ivec3_subsubs ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glmc_ivec3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec3.h#L26) | `CGLM_EXPORT void glmc_ivec3_zero ( ivec3 v )` |

#### `cglm/call/ivec4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_ivec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L18) | `CGLM_EXPORT void glmc_ivec4 ( ivec3 v3 , int last , ivec4 dest )` |
| [`math\linear\glmc_ivec4_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L142) | `CGLM_EXPORT void glmc_ivec4_abs ( ivec4 v , ivec4 dest )` |
| [`math\linear\glmc_ivec4_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L34) | `CGLM_EXPORT void glmc_ivec4_add ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L58) | `CGLM_EXPORT void glmc_ivec4_addadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L62) | `CGLM_EXPORT void glmc_ivec4_addadds ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L38) | `CGLM_EXPORT void glmc_ivec4_adds ( ivec4 v , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L98) | `CGLM_EXPORT void glmc_ivec4_addsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L102) | `CGLM_EXPORT void glmc_ivec4_addsubs ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L138) | `CGLM_EXPORT void glmc_ivec4_clamp ( ivec4 v , int minVal , int maxVal )` |
| [`math\linear\glmc_ivec4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L22) | `CGLM_EXPORT void glmc_ivec4_copy ( ivec4 a , ivec4 dest )` |
| [`math\linear\glmc_ivec4_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L126) | `CGLM_EXPORT float glmc_ivec4_distance ( ivec4 a , ivec4 b )` |
| [`math\linear\glmc_ivec4_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L122) | `CGLM_EXPORT int glmc_ivec4_distance2 ( ivec4 a , ivec4 b )` |
| [`math\linear\glmc_ivec4_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L82) | `CGLM_EXPORT void glmc_ivec4_maxadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L114) | `CGLM_EXPORT void glmc_ivec4_maxsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L130) | `CGLM_EXPORT void glmc_ivec4_maxv ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L86) | `CGLM_EXPORT void glmc_ivec4_minadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L118) | `CGLM_EXPORT void glmc_ivec4_minsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L134) | `CGLM_EXPORT void glmc_ivec4_minv ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L50) | `CGLM_EXPORT void glmc_ivec4_mul ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L74) | `CGLM_EXPORT void glmc_ivec4_muladd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L78) | `CGLM_EXPORT void glmc_ivec4_muladds ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L106) | `CGLM_EXPORT void glmc_ivec4_mulsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L110) | `CGLM_EXPORT void glmc_ivec4_mulsubs ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L30) | `CGLM_EXPORT void glmc_ivec4_one ( ivec4 v )` |
| [`math\linear\glmc_ivec4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L54) | `CGLM_EXPORT void glmc_ivec4_scale ( ivec4 v , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L42) | `CGLM_EXPORT void glmc_ivec4_sub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L66) | `CGLM_EXPORT void glmc_ivec4_subadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L70) | `CGLM_EXPORT void glmc_ivec4_subadds ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L46) | `CGLM_EXPORT void glmc_ivec4_subs ( ivec4 v , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L90) | `CGLM_EXPORT void glmc_ivec4_subsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glmc_ivec4_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L94) | `CGLM_EXPORT void glmc_ivec4_subsubs ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glmc_ivec4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ivec4.h#L26) | `CGLM_EXPORT void glmc_ivec4_zero ( ivec4 v )` |

#### `cglm/call/mat2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glmc_mat2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L22) | `CGLM_EXPORT void glmc_mat2_copy ( mat2 mat , mat2 dest )` |
| [`math\linear\glmc_mat2_det`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L74) | `CGLM_EXPORT float glmc_mat2_det ( mat2 m )` |
| [`math\linear\glmc_mat2_identity`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L26) | `CGLM_EXPORT void glmc_mat2_identity ( mat2 m )` |
| [`math\linear\glmc_mat2_identity_array`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L30) | `CGLM_EXPORT void glmc_mat2_identity_array ( mat2 * __restrict mats , size_t count )` |
| [`math\linear\glmc_mat2_inv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L58) | `CGLM_EXPORT void glmc_mat2_inv ( mat2 mat , mat2 dest )` |
| [`math\linear\glmc_mat2_make`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L18) | `CGLM_EXPORT void glmc_mat2_make ( const float * __restrict src , mat2 dest )` |
| [`math\linear\glmc_mat2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L38) | `CGLM_EXPORT void glmc_mat2_mul ( mat2 m1 , mat2 m2 , mat2 dest )` |
| [`math\linear\glmc_mat2_mulv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L42) | `CGLM_EXPORT void glmc_mat2_mulv ( mat2 m , vec2 v , vec2 dest )` |
| [`math\linear\glmc_mat2_rmc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L78) | `CGLM_EXPORT float glmc_mat2_rmc ( vec2 r , mat2 m , vec2 c )` |
| [`math\linear\glmc_mat2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L54) | `CGLM_EXPORT void glmc_mat2_scale ( mat2 m , float s )` |
| [`math\linear\glmc_mat2_swap_col`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L62) | `CGLM_EXPORT void glmc_mat2_swap_col ( mat2 mat , int col1 , int col2 )` |
| [`math\linear\glmc_mat2_swap_row`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L66) | `CGLM_EXPORT void glmc_mat2_swap_row ( mat2 mat , int row1 , int row2 )` |
| [`math\linear\glmc_mat2_trace`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L70) | `CGLM_EXPORT float glmc_mat2_trace ( mat2 m )` |
| [`math\linear\glmc_mat2_transpose`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L50) | `CGLM_EXPORT void glmc_mat2_transpose ( mat2 m )` |
| [`math\linear\glmc_mat2_transpose_to`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L46) | `CGLM_EXPORT void glmc_mat2_transpose_to ( mat2 mat , mat2 dest )` |
| [`math\linear\glmc_mat2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/mat2.h#L34) | `CGLM_EXPORT void glmc_mat2_zero ( mat2 m )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
