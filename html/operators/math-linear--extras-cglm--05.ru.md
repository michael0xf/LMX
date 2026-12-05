# cglm — cglm/clipspace/persp_rh_no.h … cglm/ivec4.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/clipspace/persp_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_frustum_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L72) | set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_frustum_rh_no ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_persp_aspect_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L438) | returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) float glm_persp_aspect_rh_no ( mat4 proj )` |
| [`math\linear\glm_persp_decomp_far_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L372) | decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_far_rh_no ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glm_persp_decomp_near_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L386) | decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_near_rh_no ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glm_persp_decomp_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L242) | decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_rh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_x_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L298) | decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. x stands for x axis (left / right axis) `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_x_rh_no ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_y_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L324) | decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. y stands for y axis (top / bottom axis) `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_y_rh_no ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glm_persp_decomp_z_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L350) | decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. z stands for z axis (near / far axis) `static inline __attribute ( ( always_inline ) ) void glm_persp_decomp_z_rh_no ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glm_persp_decompv_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L281) | decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. this makes easy to get all values at once `static inline __attribute ( ( always_inline ) ) void glm_persp_decompv_rh_no ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glm_persp_fovy_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L426) | returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) float glm_persp_fovy_rh_no ( mat4 proj )` |
| [`math\linear\glm_persp_move_far_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L213) | extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_persp_move_far_rh_no ( mat4 proj , float deltaFar )` |
| [`math\linear\glm_persp_sizes_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L401) | returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_persp_sizes_rh_no ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glm_perspective_default_infinite_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L179) | set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_perspective_default_infinite_rh_no ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_default_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L165) | set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_perspective_default_rh_no ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_infinite_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L138) | set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_perspective_infinite_rh_no ( float fovy , float aspect , float nearZ , mat4 dest )` |
| [`math\linear\glm_perspective_resize_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L194) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_perspective_resize_rh_no ( float aspect , mat4 proj )` |
| [`math\linear\glm_perspective_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_no.h#L107) | set up perspective projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glm_perspective_rh_no ( float fovy , float aspect , float nearZ , float farZ , mat4 dest )` |

#### `cglm/clipspace/persp_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_frustum_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L71) | set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_frustum_rh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ , mat4 dest )` |
| [`math\linear\glm_persp_aspect_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L433) | returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glm_persp_aspect_rh_zo ( mat4 proj )` |
| [`math\linear\glm_persp_decomp_far_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L367) | decomposes far value of perspective projection with angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_decomp_far_rh_zo ( mat4 proj , float * __restrict farZ )` |
| [`math\linear\glm_persp_decomp_near_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L381) | decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_decomp_near_rh_zo ( mat4 proj , float * __restrict nearZ )` |
| [`math\linear\glm_persp_decomp_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L239) | decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_decomp_rh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_x_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L293) | decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis) `CGLM_INLINE void glm_persp_decomp_x_rh_zo ( mat4 proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glm_persp_decomp_y_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L319) | decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. y stands for y axis (top / bottom axis) `CGLM_INLINE void glm_persp_decomp_y_rh_zo ( mat4 proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glm_persp_decomp_z_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L345) | decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. z stands for z axis (near / far axis) `CGLM_INLINE void glm_persp_decomp_z_rh_zo ( mat4 proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glm_persp_decompv_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L278) | decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. this makes easy to get all values at once `CGLM_INLINE void glm_persp_decompv_rh_zo ( mat4 proj , float dest [ 6 ] )` |
| [`math\linear\glm_persp_fovy_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L421) | returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glm_persp_fovy_rh_zo ( mat4 proj )` |
| [`math\linear\glm_persp_move_far_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L210) | extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_move_far_rh_zo ( mat4 proj , float deltaFar )` |
| [`math\linear\glm_persp_sizes_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L396) | returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_persp_sizes_rh_zo ( mat4 proj , float fovy , vec4 dest )` |
| [`math\linear\glm_perspective_default_infinite_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L177) | set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_default_infinite_rh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_default_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L163) | set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_default_rh_zo ( float aspect , mat4 dest )` |
| [`math\linear\glm_perspective_infinite_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L136) | set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_infinite_rh_zo ( float fovy , float aspect , float nearZ , mat4 dest )` |
| [`math\linear\glm_perspective_resize_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L192) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_resize_rh_zo ( float aspect , mat4 proj )` |
| [`math\linear\glm_perspective_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/persp_rh_zo.h#L105) | set up perspective projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glm_perspective_rh_zo ( float fovy , float aspect , float nearZ , float farZ , mat4 dest )` |

#### `cglm/clipspace/project_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_project_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/project_no.h#L71) | map object coordinates to window coordinates `static inline __attribute ( ( always_inline ) ) void glm_project_no ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glm_project_z_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/project_no.h#L100) | map object's z coordinate to window coordinates `static inline __attribute ( ( always_inline ) ) float glm_project_z_no ( vec3 v , mat4 m )` |
| [`math\linear\glm_unprojecti_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/project_no.h#L44) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `static inline __attribute ( ( always_inline ) ) void glm_unprojecti_no ( vec3 pos , mat4 invMat , vec4 vp , vec3 dest )` |

#### `cglm/clipspace/project_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_project_z_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/project_zo.h#L102) | map object's z coordinate to window coordinates `CGLM_INLINE float glm_project_z_zo ( vec3 v , mat4 m )` |
| [`math\linear\glm_project_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/project_zo.h#L71) | map object coordinates to window coordinates `CGLM_INLINE void glm_project_zo ( vec3 pos , mat4 m , vec4 vp , vec3 dest )` |
| [`math\linear\glm_unprojecti_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/project_zo.h#L44) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `CGLM_INLINE void glm_unprojecti_zo ( vec3 pos , mat4 invMat , vec4 vp , vec3 dest )` |

#### `cglm/clipspace/view_lh.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_look_anyup_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh.h#L93) | set up view matrix with left handed coordinate system `CGLM_INLINE void glm_look_anyup_lh ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_look_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh.h#L75) | set up view matrix with left handed coordinate system `CGLM_INLINE void glm_look_lh ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_lookat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh.h#L34) | set up view matrix (LH) `CGLM_INLINE void glm_lookat_lh ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/clipspace/view_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_look_anyup_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh_no.h#L70) | set up view matrix with left handed coordinate system. `CGLM_INLINE void glm_look_anyup_lh_no ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_look_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh_no.h#L54) | set up view matrix with left handed coordinate system. `CGLM_INLINE void glm_look_lh_no ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_lookat_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh_no.h#L34) | set up view matrix with left handed coordinate system. `CGLM_INLINE void glm_lookat_lh_no ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/clipspace/view_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_look_anyup_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh_zo.h#L70) | set up view matrix with left handed coordinate system. `CGLM_INLINE void glm_look_anyup_lh_zo ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_look_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh_zo.h#L54) | set up view matrix with left handed coordinate system. `CGLM_INLINE void glm_look_lh_zo ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_lookat_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_lh_zo.h#L34) | set up view matrix with left handed coordinate system. `CGLM_INLINE void glm_lookat_lh_zo ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/clipspace/view_rh.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_look_anyup_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh.h#L93) | set up view matrix with right handed coordinate system. `static inline __attribute ( ( always_inline ) ) void glm_look_anyup_rh ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_look_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh.h#L75) | set up view matrix with right handed coordinate system. `static inline __attribute ( ( always_inline ) ) void glm_look_rh ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_lookat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh.h#L34) | set up view matrix with right handed coordinate system. `static inline __attribute ( ( always_inline ) ) void glm_lookat_rh ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/clipspace/view_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_look_anyup_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh_no.h#L70) | set up view matrix with right handed coordinate system. `static inline __attribute ( ( always_inline ) ) void glm_look_anyup_rh_no ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_look_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh_no.h#L54) | set up view matrix with right handed coordinate system. `static inline __attribute ( ( always_inline ) ) void glm_look_rh_no ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_lookat_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh_no.h#L34) | set up view matrix with right handed coordinate system. `static inline __attribute ( ( always_inline ) ) void glm_lookat_rh_no ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/clipspace/view_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_look_anyup_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh_zo.h#L70) | set up view matrix with right handed coordinate system. `CGLM_INLINE void glm_look_anyup_rh_zo ( vec3 eye , vec3 dir , mat4 dest )` |
| [`math\linear\glm_look_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh_zo.h#L54) | set up view matrix with right handed coordinate system. `CGLM_INLINE void glm_look_rh_zo ( vec3 eye , vec3 dir , vec3 up , mat4 dest )` |
| [`math\linear\glm_lookat_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/clipspace/view_rh_zo.h#L34) | set up view matrix with right handed coordinate system. `CGLM_INLINE void glm_lookat_rh_zo ( vec3 eye , vec3 center , vec3 up , mat4 dest )` |

#### `cglm/color.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_luminance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/color.h#L21) | averages the color channels into one value `static inline __attribute ( ( always_inline ) ) float glm_luminance ( vec3 rgb )` |

#### `cglm/curve.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_smc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/curve.h#L34) | helper function to calculate S\*M\*C multiplication for curves `static inline __attribute ( ( always_inline ) ) float glm_smc ( float s , mat4 m , vec4 c )` |

#### `cglm/ease.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ease_back_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L210) | `static inline __attribute ( ( always_inline ) ) float glm_ease_back_in ( float t )` |
| [`math\linear\glm_ease_back_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L233) | `static inline __attribute ( ( always_inline ) ) float glm_ease_back_inout ( float t )` |
| [`math\linear\glm_ease_back_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L221) | `static inline __attribute ( ( always_inline ) ) float glm_ease_back_out ( float t )` |
| [`math\linear\glm_ease_bounce_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L304) | `static inline __attribute ( ( always_inline ) ) float glm_ease_bounce_in ( float t )` |
| [`math\linear\glm_ease_bounce_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L310) | `static inline __attribute ( ( always_inline ) ) float glm_ease_bounce_inout ( float t )` |
| [`math\linear\glm_ease_bounce_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L283) | `static inline __attribute ( ( always_inline ) ) float glm_ease_bounce_out ( float t )` |
| [`math\linear\glm_ease_circ_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L189) | `static inline __attribute ( ( always_inline ) ) float glm_ease_circ_in ( float t )` |
| [`math\linear\glm_ease_circ_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L201) | `static inline __attribute ( ( always_inline ) ) float glm_ease_circ_inout ( float t )` |
| [`math\linear\glm_ease_circ_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L195) | `static inline __attribute ( ( always_inline ) ) float glm_ease_circ_out ( float t )` |
| [`math\linear\glm_ease_cubic_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L63) | `static inline __attribute ( ( always_inline ) ) float glm_ease_cubic_in ( float t )` |
| [`math\linear\glm_ease_cubic_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L77) | `static inline __attribute ( ( always_inline ) ) float glm_ease_cubic_inout ( float t )` |
| [`math\linear\glm_ease_cubic_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L69) | `static inline __attribute ( ( always_inline ) ) float glm_ease_cubic_out ( float t )` |
| [`math\linear\glm_ease_elast_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L256) | `static inline __attribute ( ( always_inline ) ) float glm_ease_elast_in ( float t )` |
| [`math\linear\glm_ease_elast_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L268) | `static inline __attribute ( ( always_inline ) ) float glm_ease_elast_inout ( float t )` |
| [`math\linear\glm_ease_elast_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L262) | `static inline __attribute ( ( always_inline ) ) float glm_ease_elast_out ( float t )` |
| [`math\linear\glm_ease_exp_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L159) | `static inline __attribute ( ( always_inline ) ) float glm_ease_exp_in ( float t )` |
| [`math\linear\glm_ease_exp_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L177) | `static inline __attribute ( ( always_inline ) ) float glm_ease_exp_inout ( float t )` |
| [`math\linear\glm_ease_exp_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L168) | `static inline __attribute ( ( always_inline ) ) float glm_ease_exp_out ( float t )` |
| [`math\linear\glm_ease_linear`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L15) | `static inline __attribute ( ( always_inline ) ) float glm_ease_linear ( float t )` |
| [`math\linear\glm_ease_quad_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L39) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quad_in ( float t )` |
| [`math\linear\glm_ease_quad_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L51) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quad_inout ( float t )` |
| [`math\linear\glm_ease_quad_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L45) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quad_out ( float t )` |
| [`math\linear\glm_ease_quart_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L90) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quart_in ( float t )` |
| [`math\linear\glm_ease_quart_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L108) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quart_inout ( float t )` |
| [`math\linear\glm_ease_quart_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L98) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quart_out ( float t )` |
| [`math\linear\glm_ease_quint_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L124) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quint_in ( float t )` |
| [`math\linear\glm_ease_quint_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L143) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quint_inout ( float t )` |
| [`math\linear\glm_ease_quint_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L132) | `static inline __attribute ( ( always_inline ) ) float glm_ease_quint_out ( float t )` |
| [`math\linear\glm_ease_sine_in`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L21) | `static inline __attribute ( ( always_inline ) ) float glm_ease_sine_in ( float t )` |
| [`math\linear\glm_ease_sine_inout`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L33) | `static inline __attribute ( ( always_inline ) ) float glm_ease_sine_inout ( float t )` |
| [`math\linear\glm_ease_sine_out`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L27) | `static inline __attribute ( ( always_inline ) ) float glm_ease_sine_out ( float t )` |

#### `cglm/euler.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_euler`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L176) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_angles`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L100) | extract euler angles (in radians) using xyz order `static inline __attribute ( ( always_inline ) ) void glm_euler_angles ( mat4 m , vec3 dest )` |
| [`math\linear\glm_euler_by_order`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L382) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_by_order ( vec3 angles , glm_euler_seq ord , mat4 dest )` |
| [`math\linear\glm_euler_order`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L88) | `static inline __attribute ( ( always_inline ) ) glm_euler_seq glm_euler_order ( int ord [ 3 ] )` |
| [`math\linear\glm_euler_xyz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L138) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_xyz ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_xyz_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L488) | creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw) `static inline __attribute ( ( always_inline ) ) void glm_euler_xyz_quat ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_xzy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L188) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_xzy ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_xzy_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L505) | creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch) `static inline __attribute ( ( always_inline ) ) void glm_euler_xzy_quat ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_yxz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L227) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_yxz ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_yxz_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L522) | creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw) `static inline __attribute ( ( always_inline ) ) void glm_euler_yxz_quat ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_yzx`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L266) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_yzx ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_yzx_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L539) | creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll) `static inline __attribute ( ( always_inline ) ) void glm_euler_yzx_quat ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_zxy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L305) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_zxy ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_zxy_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L556) | creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch) `static inline __attribute ( ( always_inline ) ) void glm_euler_zxy_quat ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_zyx`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L343) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) void glm_euler_zyx ( vec3 angles , mat4 dest )` |
| [`math\linear\glm_euler_zyx_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/euler.h#L573) | creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll) `static inline __attribute ( ( always_inline ) ) void glm_euler_zyx_quat ( vec3 angles , versor dest )` |

#### `cglm/frustum.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_frustum_box`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/frustum.h#L185) | finds bounding box of frustum relative to given matrix e.g. view mat `static inline __attribute ( ( always_inline ) ) void glm_frustum_box ( vec4 corners [ 8 ] , mat4 m , vec3 box [ 2 ] )` |
| [`math\linear\glm_frustum_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/frustum.h#L160) | finds center of view frustum `static inline __attribute ( ( always_inline ) ) void glm_frustum_center ( vec4 corners [ 8 ] , vec4 dest )` |
| [`math\linear\glm_frustum_corners`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/frustum.h#L117) | extracts view frustum corners using clip-space coordinates `static inline __attribute ( ( always_inline ) ) void glm_frustum_corners ( mat4 invMat , vec4 dest [ 8 ] )` |
| [`math\linear\glm_frustum_corners_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/frustum.h#L223) | finds planes corners which is between near and far planes (parallel) `static inline __attribute ( ( always_inline ) ) void glm_frustum_corners_at ( vec4 corners [ 8 ] , float splitDist , float farDist , vec4 planeCorners [ 4 ] )` |
| [`math\linear\glm_frustum_planes`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/frustum.h#L72) | extracts view frustum planes `static inline __attribute ( ( always_inline ) ) void glm_frustum_planes ( mat4 m , vec4 dest [ 6 ] )` |

#### `cglm/handed/euler_to_quat_lh.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_euler_xyz_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_lh.h#L38) | creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw) `CGLM_INLINE void glm_euler_xyz_quat_lh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_xzy_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_lh.h#L61) | creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch) `CGLM_INLINE void glm_euler_xzy_quat_lh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_yxz_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_lh.h#L84) | creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw) `CGLM_INLINE void glm_euler_yxz_quat_lh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_yzx_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_lh.h#L107) | creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll) `CGLM_INLINE void glm_euler_yzx_quat_lh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_zxy_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_lh.h#L130) | creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch) `CGLM_INLINE void glm_euler_zxy_quat_lh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_zyx_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_lh.h#L153) | creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll) `CGLM_INLINE void glm_euler_zyx_quat_lh ( vec3 angles , versor dest )` |

#### `cglm/handed/euler_to_quat_rh.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_euler_xyz_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_rh.h#L37) | creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw) `static inline __attribute ( ( always_inline ) ) void glm_euler_xyz_quat_rh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_xzy_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_rh.h#L61) | creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch) `static inline __attribute ( ( always_inline ) ) void glm_euler_xzy_quat_rh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_yxz_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_rh.h#L85) | creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw) `static inline __attribute ( ( always_inline ) ) void glm_euler_yxz_quat_rh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_yzx_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_rh.h#L108) | creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll) `static inline __attribute ( ( always_inline ) ) void glm_euler_yzx_quat_rh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_zxy_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_rh.h#L132) | creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch) `static inline __attribute ( ( always_inline ) ) void glm_euler_zxy_quat_rh ( vec3 angles , versor dest )` |
| [`math\linear\glm_euler_zyx_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/handed/euler_to_quat_rh.h#L155) | creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll) `static inline __attribute ( ( always_inline ) ) void glm_euler_zyx_quat_rh ( vec3 angles , versor dest )` |

#### `cglm/io.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_aabb_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L390) | `static inline __attribute ( ( always_inline ) ) void glm_aabb_print ( vec3 bbox [ 2 ] , const char * __restrict tag , FILE * __restrict ostream )` |
| [`math\linear\glm_arch_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L82) | prints current SIMD path in general `static inline __attribute ( ( always_inline ) ) void glm_arch_print ( FILE * __restrict ostream )` |
| [`math\linear\glm_arch_print_name`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L112) | prints current SIMD path in general `static inline __attribute ( ( always_inline ) ) void glm_arch_print_name ( FILE * __restrict ostream )` |
| [`math\linear\glm_ivec2_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L349) | `static inline __attribute ( ( always_inline ) ) void glm_ivec2_print ( ivec2 vec , FILE * __restrict ostream )` |
| [`math\linear\glm_ivec3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L309) | `static inline __attribute ( ( always_inline ) ) void glm_ivec3_print ( ivec3 vec , FILE * __restrict ostream )` |
| [`math\linear\glm_ivec4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L269) | `static inline __attribute ( ( always_inline ) ) void glm_ivec4_print ( ivec4 vec , FILE * __restrict ostream )` |
| [`math\linear\glm_mat2_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L205) | `static inline __attribute ( ( always_inline ) ) void glm_mat2_print ( mat2 matrix , FILE * __restrict ostream )` |
| [`math\linear\glm_mat3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L163) | `static inline __attribute ( ( always_inline ) ) void glm_mat3_print ( mat3 matrix , FILE * __restrict ostream )` |
| [`math\linear\glm_mat4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L120) | `static inline __attribute ( ( always_inline ) ) void glm_mat4_print ( mat4 matrix , FILE * __restrict ostream )` |
| [`math\linear\glm_vec2_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L327) | `static inline __attribute ( ( always_inline ) ) void glm_vec2_print ( vec2 vec , FILE * __restrict ostream )` |
| [`math\linear\glm_vec3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L287) | `static inline __attribute ( ( always_inline ) ) void glm_vec3_print ( vec3 vec , FILE * __restrict ostream )` |
| [`math\linear\glm_vec4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L247) | `static inline __attribute ( ( always_inline ) ) void glm_vec4_print ( vec4 vec , FILE * __restrict ostream )` |
| [`math\linear\glm_versor_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L367) | `static inline __attribute ( ( always_inline ) ) void glm_versor_print ( versor vec , FILE * __restrict ostream )` |

#### `cglm/ivec2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ivec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L78) | init ivec2 using vec3 or vec4 `static inline __attribute ( ( always_inline ) ) void glm_ivec2 ( int * __restrict v , ivec2 dest )` |
| [`math\linear\glm_ivec2_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L654) | absolute value of v `static inline __attribute ( ( always_inline ) ) void glm_ivec2_abs ( ivec2 v , ivec2 dest )` |
| [`math\linear\glm_ivec2_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L157) | add vector \[a\] to vector \[b\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_add ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L285) | add vector \[a\] with vector \[b\] and add result to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_addadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L301) | add scalar \[s\] onto vector \[a\] and add result to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_addadds ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L171) | add scalar s to vector \[v\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_adds ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L445) | add vector \[a\] to vector \[b\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_addsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L461) | add scalar \[s\] to vector \[a\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_addsubs ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L634) | clamp each member of \[v\] between minVal and maxVal (inclusive) `static inline __attribute ( ( always_inline ) ) void glm_ivec2_clamp ( ivec2 v , int minVal , int maxVal )` |
| [`math\linear\glm_ivec2_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L91) | copy all members of \[a\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_copy ( ivec2 a , ivec2 dest )` |
| [`math\linear\glm_ivec2_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L144) | `static inline __attribute ( ( always_inline ) ) int glm_ivec2_cross ( ivec2 a , ivec2 b )` |
| [`math\linear\glm_ivec2_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L555) | distance between two vectors `static inline __attribute ( ( always_inline ) ) float glm_ivec2_distance ( ivec2 a , ivec2 b )` |
| [`math\linear\glm_ivec2_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L539) | squared distance between two vectors `static inline __attribute ( ( always_inline ) ) int glm_ivec2_distance2 ( ivec2 a , ivec2 b )` |
| [`math\linear\glm_ivec2_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L241) | div vector with another component-wise division: d = a / b `static inline __attribute ( ( always_inline ) ) void glm_ivec2_div ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L255) | div vector with scalar: d = v / s `static inline __attribute ( ( always_inline ) ) void glm_ivec2_divs ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L128) | `static inline __attribute ( ( always_inline ) ) int glm_ivec2_dot ( ivec2 a , ivec2 b )` |
| [`math\linear\glm_ivec2_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L580) | check if vector is equal to value `static inline __attribute ( ( always_inline ) ) _Bool glm_ivec2_eq ( ivec2 v , int val )` |
| [`math\linear\glm_ivec2_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L592) | check if vector is equal to another `static inline __attribute ( ( always_inline ) ) _Bool glm_ivec2_eqv ( ivec2 a , ivec2 b )` |
| [`math\linear\glm_ivec2_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L568) | fill a vector with specified value `static inline __attribute ( ( always_inline ) ) void glm_ivec2_fill ( ivec2 v , int val )` |
| [`math\linear\glm_ivec2_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L381) | add maximum of vector \[a\] and vector \[b\] to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_maxadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L509) | subtract maximum of vector \[a\] and vector \[b\] from vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_maxsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L606) | set each member of dest to greater of vector a and b `static inline __attribute ( ( always_inline ) ) void glm_ivec2_maxv ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L397) | add minimum of vector \[a\] and vector \[b\] to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_minadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L525) | subtract minimum of vector \[a\] and vector \[b\] from vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_minsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L620) | set each member of dest to lesser of vector a and b `static inline __attribute ( ( always_inline ) ) void glm_ivec2_minv ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_mod`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L269) | mod vector with another component-wise modulo: d = a % b `static inline __attribute ( ( always_inline ) ) void glm_ivec2_mod ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L213) | multiply vector \[a\] with vector \[b\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_mul ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L349) | multiply vector \[a\] with vector \[b\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_muladd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L365) | multiply vector \[a\] with scalar \[s\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_muladds ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L477) | multiply vector \[a\] and vector \[b\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_mulsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L493) | multiply vector \[a\] with scalar \[s\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_mulsubs ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L114) | set all members of \[v\] to one `static inline __attribute ( ( always_inline ) ) void glm_ivec2_one ( ivec2 v )` |
| [`math\linear\glm_ivec2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L227) | multiply vector \[a\] with scalar s and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_scale ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L185) | subtract vector \[b\] from vector \[a\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_sub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L317) | subtract vector \[a\] from vector \[b\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_subadd ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L333) | subtract scalar \[s\] from vector \[a\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_subadds ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L199) | subtract scalar s from vector \[v\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_subs ( ivec2 v , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L413) | subtract vector \[a\] from vector \[b\] and subtract result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_subsub ( ivec2 a , ivec2 b , ivec2 dest )` |
| [`math\linear\glm_ivec2_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L429) | subtract scalar \[s\] from vector \[a\] and subtract result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec2_subsubs ( ivec2 a , int s , ivec2 dest )` |
| [`math\linear\glm_ivec2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec2.h#L103) | set all members of \[v\] to zero `static inline __attribute ( ( always_inline ) ) void glm_ivec2_zero ( ivec2 v )` |

#### `cglm/ivec3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ivec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L79) | init ivec3 using ivec4 `static inline __attribute ( ( always_inline ) ) void glm_ivec3 ( ivec4 v4 , ivec3 dest )` |
| [`math\linear\glm_ivec3_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L707) | absolute value of v `static inline __attribute ( ( always_inline ) ) void glm_ivec3_abs ( ivec3 v , ivec3 dest )` |
| [`math\linear\glm_ivec3_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L175) | add vector \[a\] to vector \[b\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_add ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L314) | add vector \[a\] with vector \[b\] and add result to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_addadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L331) | add scalar \[s\] onto vector \[a\] and add result to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_addadds ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L190) | add scalar s to vector \[v\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_adds ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L484) | add vector \[a\] to vector \[b\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_addsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L501) | add scalar \[s\] to vector \[a\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_addsubs ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L682) | clamp each member of \[v\] between minVal and maxVal (inclusive) `static inline __attribute ( ( always_inline ) ) void glm_ivec3_clamp ( ivec3 v , int minVal , int maxVal )` |
| [`math\linear\glm_ivec3_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L93) | copy all members of \[a\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_copy ( ivec3 a , ivec3 dest )` |
| [`math\linear\glm_ivec3_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L601) | distance between two vectors `static inline __attribute ( ( always_inline ) ) float glm_ivec3_distance ( ivec3 a , ivec3 b )` |
| [`math\linear\glm_ivec3_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L584) | squared distance between two vectors `static inline __attribute ( ( always_inline ) ) int glm_ivec3_distance2 ( ivec3 a , ivec3 b )` |
| [`math\linear\glm_ivec3_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L265) | div vector with another component-wise division: d = a / b `static inline __attribute ( ( always_inline ) ) void glm_ivec3_div ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L280) | div vector with scalar: d = v / s `static inline __attribute ( ( always_inline ) ) void glm_ivec3_divs ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L131) | `static inline __attribute ( ( always_inline ) ) int glm_ivec3_dot ( ivec3 a , ivec3 b )` |
| [`math\linear\glm_ivec3_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L625) | check if vector is equal to value `static inline __attribute ( ( always_inline ) ) _Bool glm_ivec3_eq ( ivec3 v , int val )` |
| [`math\linear\glm_ivec3_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L637) | check if vector is equal to another `static inline __attribute ( ( always_inline ) ) _Bool glm_ivec3_eqv ( ivec3 a , ivec3 b )` |
| [`math\linear\glm_ivec3_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L613) | fill a vector with specified value `static inline __attribute ( ( always_inline ) ) void glm_ivec3_fill ( ivec3 v , int val )` |
| [`math\linear\glm_ivec3_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L416) | add maximum of vector \[a\] and vector \[b\] to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_maxadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L552) | subtract maximum of vector \[a\] and vector \[b\] from vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_maxsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L652) | set each member of dest to greater of vector a and b `static inline __attribute ( ( always_inline ) ) void glm_ivec3_maxv ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L433) | add minimum of vector \[a\] and vector \[b\] to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_minadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L569) | subtract minimum of vector \[a\] and vector \[b\] from vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_minsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L667) | set each member of dest to lesser of vector a and b `static inline __attribute ( ( always_inline ) ) void glm_ivec3_minv ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_mod`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L297) | Element-wise modulo operation on ivec3 vectors: dest = a % b `static inline __attribute ( ( always_inline ) ) void glm_ivec3_mod ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L235) | multiply vector \[a\] with vector \[b\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_mul ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L382) | multiply vector \[a\] with vector \[b\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_muladd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L399) | multiply vector \[a\] with scalar \[s\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_muladds ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L518) | multiply vector \[a\] and vector \[b\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_mulsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L535) | multiply vector \[a\] with scalar \[s\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_mulsubs ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L162) | euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space `static inline __attribute ( ( always_inline ) ) int glm_ivec3_norm ( ivec3 v )` |
| [`math\linear\glm_ivec3_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L148) | norm \* norm (magnitude) of vec `static inline __attribute ( ( always_inline ) ) int glm_ivec3_norm2 ( ivec3 v )` |
| [`math\linear\glm_ivec3_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L117) | set all members of \[v\] to one `static inline __attribute ( ( always_inline ) ) void glm_ivec3_one ( ivec3 v )` |
| [`math\linear\glm_ivec3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L250) | multiply vector \[a\] with scalar s and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_scale ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L205) | subtract vector \[b\] from vector \[a\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_sub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L348) | subtract vector \[a\] from vector \[b\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_subadd ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L365) | subtract scalar \[s\] from vector \[a\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_subadds ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L220) | subtract scalar s from vector \[v\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_subs ( ivec3 v , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L450) | subtract vector \[a\] from vector \[b\] and subtract result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_subsub ( ivec3 a , ivec3 b , ivec3 dest )` |
| [`math\linear\glm_ivec3_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L467) | subtract scalar \[s\] from vector \[a\] and subtract result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec3_subsubs ( ivec3 a , int s , ivec3 dest )` |
| [`math\linear\glm_ivec3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec3.h#L106) | set all members of \[v\] to zero `static inline __attribute ( ( always_inline ) ) void glm_ivec3_zero ( ivec3 v )` |

#### `cglm/ivec4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glm_ivec4`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L71) | init ivec4 using ivec3 `static inline __attribute ( ( always_inline ) ) void glm_ivec4 ( ivec3 v3 , int last , ivec4 dest )` |
| [`math\linear\glm_ivec4_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L601) | absolute value of v `static inline __attribute ( ( always_inline ) ) void glm_ivec4_abs ( ivec4 v , ivec4 dest )` |
| [`math\linear\glm_ivec4_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L124) | add vector \[a\] to vector \[b\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_add ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L222) | add vector \[a\] with vector \[b\] and add result to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_addadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L240) | add scalar \[s\] onto vector \[a\] and add result to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_addadds ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L140) | add scalar s to vector \[v\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_adds ( ivec4 v , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L402) | add vector \[a\] to vector \[b\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_addsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L420) | add scalar \[s\] to vector \[a\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_addsubs ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L571) | clamp each member of \[v\] between minVal and maxVal (inclusive) `static inline __attribute ( ( always_inline ) ) void glm_ivec4_clamp ( ivec4 v , int minVal , int maxVal )` |
| [`math\linear\glm_ivec4_copy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L86) | copy all members of \[a\] to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_copy ( ivec4 a , ivec4 dest )` |
| [`math\linear\glm_ivec4_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L526) | distance between two vectors `static inline __attribute ( ( always_inline ) ) float glm_ivec4_distance ( ivec4 a , ivec4 b )` |
| [`math\linear\glm_ivec4_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L508) | squared distance between two vectors `static inline __attribute ( ( always_inline ) ) int glm_ivec4_distance2 ( ivec4 a , ivec4 b )` |
| [`math\linear\glm_ivec4_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L330) | add maximum of vector \[a\] and vector \[b\] to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_maxadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L474) | subtract maximum of vector \[a\] and vector \[b\] from vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_maxsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L539) | set each member of dest to greater of vector a and b `static inline __attribute ( ( always_inline ) ) void glm_ivec4_maxv ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L348) | add minimum of vector \[a\] and vector \[b\] to vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_minadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L492) | subtract minimum of vector \[a\] and vector \[b\] from vector \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_minsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L555) | set each member of dest to lesser of vector a and b `static inline __attribute ( ( always_inline ) ) void glm_ivec4_minv ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L188) | multiply vector \[a\] with vector \[b\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_mul ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L294) | multiply vector \[a\] with vector \[b\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_muladd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L312) | multiply vector \[a\] with scalar \[s\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_muladds ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L438) | multiply vector \[a\] and vector \[b\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_mulsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L456) | multiply vector \[a\] with scalar \[s\] and subtract the result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_mulsubs ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L111) | set all members of \[v\] to one `static inline __attribute ( ( always_inline ) ) void glm_ivec4_one ( ivec4 v )` |
| [`math\linear\glm_ivec4_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L204) | multiply vector \[a\] with scalar s and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_scale ( ivec4 v , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L156) | subtract vector \[b\] from vector \[a\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_sub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L258) | subtract vector \[a\] from vector \[b\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_subadd ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L276) | subtract scalar \[s\] from vector \[a\] and add result to \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_subadds ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L172) | subtract scalar s from vector \[v\] and store result in \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_subs ( ivec4 v , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L366) | subtract vector \[a\] from vector \[b\] and subtract result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_subsub ( ivec4 a , ivec4 b , ivec4 dest )` |
| [`math\linear\glm_ivec4_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L384) | subtract scalar \[s\] from vector \[a\] and subtract result from \[dest\] `static inline __attribute ( ( always_inline ) ) void glm_ivec4_subsubs ( ivec4 a , int s , ivec4 dest )` |
| [`math\linear\glm_ivec4_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/ivec4.h#L100) | set all members of \[v\] to zero `static inline __attribute ( ( always_inline ) ) void glm_ivec4_zero ( ivec4 v )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
