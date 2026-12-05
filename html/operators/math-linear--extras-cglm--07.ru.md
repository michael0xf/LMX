# cglm — cglm/struct/clipspace/ortho_lh_zo.h … cglm/struct/ivec3.h

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-extras-cglm"></a>
## cglm

cglm содержит C-операции векторов, матриц, кватернионов и интерполяции. В примере используется чистая скалярная функция сглаживания.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_cglm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_cglm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_cglm.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cglm/struct/clipspace/ortho_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ortho_aabb_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_zo.h#L65) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_lh_zo ( vec3s box [ 2 ] )` |
| [`math\linear\glms_ortho_aabb_p_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_zo.h#L88) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_p_lh_zo ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_zo.h#L111) | set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_pz_lh_zo ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_default_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_zo.h#L131) | set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_default_lh_zo ( float aspect )` |
| [`math\linear\glms_ortho_default_s_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_zo.h#L148) | set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_default_s_lh_zo ( float aspect , float size )` |
| [`math\linear\glms_ortho_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_lh_zo.h#L45) | set up orthographic projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_lh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ )` |

#### `cglm/struct/clipspace/ortho_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ortho_aabb_p_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_no.h#L88) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_aabb_p_rh_no ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_pz_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_no.h#L111) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_aabb_pz_rh_no ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_no.h#L65) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_aabb_rh_no ( vec3s box [ 2 ] )` |
| [`math\linear\glms_ortho_default_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_no.h#L131) | set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_default_rh_no ( float aspect )` |
| [`math\linear\glms_ortho_default_s_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_no.h#L148) | set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_default_s_rh_no ( float aspect , float size )` |
| [`math\linear\glms_ortho_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_no.h#L45) | set up orthographic projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_ortho_rh_no ( float left , float right , float bottom , float top , float nearZ , float farZ )` |

#### `cglm/struct/clipspace/ortho_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ortho_aabb_p_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_zo.h#L88) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_p_rh_zo ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_zo.h#L111) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_pz_rh_zo ( vec3s box [ 2 ] , float padding )` |
| [`math\linear\glms_ortho_aabb_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_zo.h#L65) | set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_aabb_rh_zo ( vec3s box [ 2 ] )` |
| [`math\linear\glms_ortho_default_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_zo.h#L131) | set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_default_rh_zo ( float aspect )` |
| [`math\linear\glms_ortho_default_s_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_zo.h#L148) | set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_default_s_rh_zo ( float aspect , float size )` |
| [`math\linear\glms_ortho_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/ortho_rh_zo.h#L45) | set up orthographic projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_ortho_rh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ )` |

#### `cglm/struct/clipspace/persp_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_frustum_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L59) | set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_frustum_lh_no ( float left , float right , float bottom , float top , float nearZ , float farZ )` |
| [`math\linear\glms_persp_aspect_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L291) | returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE float glms_persp_aspect_lh_no ( mat4s proj )` |
| [`math\linear\glms_persp_decomp_far_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L248) | decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glms_persp_decomp_far_lh_no ( mat4s proj , float * __restrict farZ )` |
| [`math\linear\glms_persp_decomp_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L162) | decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glms_persp_decomp_lh_no ( mat4s proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_near_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L262) | decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glms_persp_decomp_near_lh_no ( mat4s proj , float * __restrict nearZ )` |
| [`math\linear\glms_persp_decomp_x_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L196) | decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. x stands for x axis (left / right axis) `CGLM_INLINE void glms_persp_decomp_x_lh_no ( mat4s proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_y_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L214) | decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. y stands for y axis (top / bottom axis) `CGLM_INLINE void glms_persp_decomp_y_lh_no ( mat4s proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glms_persp_decomp_z_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L232) | decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. z stands for z axis (near / far axis) `CGLM_INLINE void glms_persp_decomp_z_lh_no ( mat4s proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glms_persp_decompv_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L180) | decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE void glms_persp_decompv_lh_no ( mat4s proj , float dest [ 6 ] )` |
| [`math\linear\glms_persp_fovy_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L278) | returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE float glms_persp_fovy_lh_no ( mat4s proj )` |
| [`math\linear\glms_persp_move_far_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L102) | extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_persp_move_far_lh_no ( mat4s proj , float deltaFar )` |
| [`math\linear\glms_persp_sizes_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L306) | returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE vec4s glms_persp_sizes_lh_no ( mat4s proj , float fovy )` |
| [`math\linear\glms_perspective_default_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L119) | set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_perspective_default_lh_no ( float aspect )` |
| [`math\linear\glms_perspective_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L80) | set up perspective projection matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_perspective_lh_no ( float fovy , float aspect , float nearZ , float farZ )` |
| [`math\linear\glms_perspective_resize_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_no.h#L140) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_perspective_resize_lh_no ( mat4s proj , float aspect )` |

#### `cglm/struct/clipspace/persp_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_frustum_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L59) | set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_frustum_lh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ )` |
| [`math\linear\glms_persp_aspect_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L291) | returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glms_persp_aspect_lh_zo ( mat4s proj )` |
| [`math\linear\glms_persp_decomp_far_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L248) | decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decomp_far_lh_zo ( mat4s proj , float * __restrict farZ )` |
| [`math\linear\glms_persp_decomp_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L162) | decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decomp_lh_zo ( mat4s proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_near_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L262) | decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decomp_near_lh_zo ( mat4s proj , float * __restrict nearZ )` |
| [`math\linear\glms_persp_decomp_x_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L196) | decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. x stands for x axis (left / right axis) `CGLM_INLINE void glms_persp_decomp_x_lh_zo ( mat4s proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_y_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L214) | decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. y stands for y axis (top / bottom axis) `CGLM_INLINE void glms_persp_decomp_y_lh_zo ( mat4s proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glms_persp_decomp_z_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L232) | decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. z stands for z axis (near / far axis) `CGLM_INLINE void glms_persp_decomp_z_lh_zo ( mat4s proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glms_persp_decompv_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L180) | decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decompv_lh_zo ( mat4s proj , float dest [ 6 ] )` |
| [`math\linear\glms_persp_fovy_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L278) | returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glms_persp_fovy_lh_zo ( mat4s proj )` |
| [`math\linear\glms_persp_move_far_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L102) | extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_persp_move_far_lh_zo ( mat4s proj , float deltaFar )` |
| [`math\linear\glms_persp_sizes_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L306) | returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE vec4s glms_persp_sizes_lh_zo ( mat4s proj , float fovy )` |
| [`math\linear\glms_perspective_default_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L119) | set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_perspective_default_lh_zo ( float aspect )` |
| [`math\linear\glms_perspective_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L80) | set up perspective projection matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_perspective_lh_zo ( float fovy , float aspect , float nearZ , float farZ )` |
| [`math\linear\glms_perspective_resize_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_lh_zo.h#L140) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_perspective_resize_lh_zo ( mat4s proj , float aspect )` |

#### `cglm/struct/clipspace/persp_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_frustum_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L59) | set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_frustum_rh_no ( float left , float right , float bottom , float top , float nearZ , float farZ )` |
| [`math\linear\glms_persp_aspect_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L291) | returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) float glms_persp_aspect_rh_no ( mat4s proj )` |
| [`math\linear\glms_persp_decomp_far_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L248) | decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_far_rh_no ( mat4s proj , float * __restrict farZ )` |
| [`math\linear\glms_persp_decomp_near_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L262) | decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_near_rh_no ( mat4s proj , float * __restrict nearZ )` |
| [`math\linear\glms_persp_decomp_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L162) | decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_rh_no ( mat4s proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_x_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L196) | decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. x stands for x axis (left / right axis) `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_x_rh_no ( mat4s proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_y_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L214) | decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. y stands for y axis (top / bottom axis) `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_y_rh_no ( mat4s proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glms_persp_decomp_z_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L232) | decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. z stands for z axis (near / far axis) `static inline __attribute ( ( always_inline ) ) void glms_persp_decomp_z_rh_no ( mat4s proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glms_persp_decompv_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L180) | decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) void glms_persp_decompv_rh_no ( mat4s proj , float dest [ 6 ] )` |
| [`math\linear\glms_persp_fovy_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L278) | returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) float glms_persp_fovy_rh_no ( mat4s proj )` |
| [`math\linear\glms_persp_move_far_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L102) | extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_persp_move_far_rh_no ( mat4s proj , float deltaFar )` |
| [`math\linear\glms_persp_sizes_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L306) | returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) vec4s glms_persp_sizes_rh_no ( mat4s proj , float fovy )` |
| [`math\linear\glms_perspective_default_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L119) | set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_perspective_default_rh_no ( float aspect )` |
| [`math\linear\glms_perspective_resize_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L140) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_perspective_resize_rh_no ( mat4s proj , float aspect )` |
| [`math\linear\glms_perspective_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_no.h#L80) | set up perspective projection matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_perspective_rh_no ( float fovy , float aspect , float nearZ , float farZ )` |

#### `cglm/struct/clipspace/persp_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_frustum_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L59) | set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_frustum_rh_zo ( float left , float right , float bottom , float top , float nearZ , float farZ )` |
| [`math\linear\glms_persp_aspect_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L291) | returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glms_persp_aspect_rh_zo ( mat4s proj )` |
| [`math\linear\glms_persp_decomp_far_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L248) | decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decomp_far_rh_zo ( mat4s proj , float * __restrict farZ )` |
| [`math\linear\glms_persp_decomp_near_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L262) | decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decomp_near_rh_zo ( mat4s proj , float * __restrict nearZ )` |
| [`math\linear\glms_persp_decomp_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L162) | decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decomp_rh_zo ( mat4s proj , float * __restrict nearZ , float * __restrict farZ , float * __restrict top , float * __restrict bottom , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_x_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L196) | decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. x stands for x axis (left / right axis) `CGLM_INLINE void glms_persp_decomp_x_rh_zo ( mat4s proj , float * __restrict left , float * __restrict right )` |
| [`math\linear\glms_persp_decomp_y_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L214) | decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. y stands for y axis (top / bottom axis) `CGLM_INLINE void glms_persp_decomp_y_rh_zo ( mat4s proj , float * __restrict top , float * __restrict bottom )` |
| [`math\linear\glms_persp_decomp_z_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L232) | decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. z stands for z axis (near / far axis) `CGLM_INLINE void glms_persp_decomp_z_rh_zo ( mat4s proj , float * __restrict nearZ , float * __restrict farZ )` |
| [`math\linear\glms_persp_decompv_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L180) | decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE void glms_persp_decompv_rh_zo ( mat4s proj , float dest [ 6 ] )` |
| [`math\linear\glms_persp_fovy_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L278) | returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE float glms_persp_fovy_rh_zo ( mat4s proj )` |
| [`math\linear\glms_persp_move_far_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L102) | extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_persp_move_far_rh_zo ( mat4s proj , float deltaFar )` |
| [`math\linear\glms_persp_sizes_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L306) | returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE vec4s glms_persp_sizes_rh_zo ( mat4s proj , float fovy )` |
| [`math\linear\glms_perspective_default_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L119) | set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_perspective_default_rh_zo ( float aspect )` |
| [`math\linear\glms_perspective_resize_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L140) | resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_perspective_resize_rh_zo ( mat4s proj , float aspect )` |
| [`math\linear\glms_perspective_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/persp_rh_zo.h#L80) | set up perspective projection matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_perspective_rh_zo ( float fovy , float aspect , float nearZ , float farZ )` |

#### `cglm/struct/clipspace/project_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_project_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/project_no.h#L74) | map object coordinates to window coordinates `static inline __attribute ( ( always_inline ) ) vec3s glms_project_no ( vec3s pos , mat4s m , vec4s vp )` |
| [`math\linear\glms_project_z_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/project_no.h#L94) | map object's z coordinate to window coordinates `static inline __attribute ( ( always_inline ) ) float glms_project_z_no ( vec3s v , mat4s m )` |
| [`math\linear\glms_unprojecti_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/project_no.h#L53) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `static inline __attribute ( ( always_inline ) ) vec3s glms_unprojecti_no ( vec3s pos , mat4s invMat , vec4s vp )` |

#### `cglm/struct/clipspace/project_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_project_z_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/project_zo.h#L94) | map object's z coordinate to window coordinates `CGLM_INLINE float glms_project_z_zo ( vec3s v , mat4s m )` |
| [`math\linear\glms_project_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/project_zo.h#L74) | map object coordinates to window coordinates `CGLM_INLINE vec3s glms_project_zo ( vec3s pos , mat4s m , vec4s vp )` |
| [`math\linear\glms_unprojecti_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/project_zo.h#L53) | maps the specified viewport coordinates into specified space \[1\] the matrix should contain projection matrix. `CGLM_INLINE vec3s glms_unprojecti_zo ( vec3s pos , mat4s invMat , vec4s vp )` |

#### `cglm/struct/clipspace/view_lh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_look_anyup_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_lh_no.h#L83) | set up view matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_look_anyup_lh_no ( vec3s eye , vec3s dir )` |
| [`math\linear\glms_look_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_lh_no.h#L63) | set up view matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_look_lh_no ( vec3s eye , vec3s dir , vec3s up )` |
| [`math\linear\glms_lookat_lh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_lh_no.h#L39) | set up view matrix with a left-hand coordinate system and a clip-space of \[-1, 1\]. `CGLM_INLINE mat4s glms_lookat_lh_no ( vec3s eye , vec3s center , vec3s up )` |

#### `cglm/struct/clipspace/view_lh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_look_anyup_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_lh_zo.h#L83) | set up view matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_look_anyup_lh_zo ( vec3s eye , vec3s dir )` |
| [`math\linear\glms_look_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_lh_zo.h#L63) | set up view matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_look_lh_zo ( vec3s eye , vec3s dir , vec3s up )` |
| [`math\linear\glms_lookat_lh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_lh_zo.h#L39) | set up view matrix with a left-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_lookat_lh_zo ( vec3s eye , vec3s center , vec3s up )` |

#### `cglm/struct/clipspace/view_rh_no.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_look_anyup_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_rh_no.h#L83) | set up view matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_look_anyup_rh_no ( vec3s eye , vec3s dir )` |
| [`math\linear\glms_look_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_rh_no.h#L63) | set up view matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_look_rh_no ( vec3s eye , vec3s dir , vec3s up )` |
| [`math\linear\glms_lookat_rh_no`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_rh_no.h#L39) | set up view matrix with a right-hand coordinate system and a clip-space of \[-1, 1\]. `static inline __attribute ( ( always_inline ) ) mat4s glms_lookat_rh_no ( vec3s eye , vec3s center , vec3s up )` |

#### `cglm/struct/clipspace/view_rh_zo.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_look_anyup_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_rh_zo.h#L83) | set up view matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_look_anyup_rh_zo ( vec3s eye , vec3s dir )` |
| [`math\linear\glms_look_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_rh_zo.h#L63) | set up view matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_look_rh_zo ( vec3s eye , vec3s dir , vec3s up )` |
| [`math\linear\glms_lookat_rh_zo`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/clipspace/view_rh_zo.h#L39) | set up view matrix with a right-hand coordinate system and a clip-space of \[0, 1\]. `CGLM_INLINE mat4s glms_lookat_rh_zo ( vec3s eye , vec3s center , vec3s up )` |

#### `cglm/struct/color.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_luminance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/color.h#L23) | averages the color channels into one value `static inline __attribute ( ( always_inline ) ) float glms_luminance ( vec3s rgb )` |

#### `cglm/struct/curve.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_smc`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/curve.h#L36) | helper function to calculate S\*M\*C multiplication for curves `static inline __attribute ( ( always_inline ) ) float glms_smc ( float s , mat4s m , vec4s c )` |

#### `cglm/struct/euler.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_euler_angles`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L52) | extract euler angles (in radians) using xyz order `static inline __attribute ( ( always_inline ) ) vec3s glms_euler_angles ( mat4s m )` |
| [`math\linear\glms_euler_by_order`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L152) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_by_order ( vec3s angles , glm_euler_seq ord )` |
| [`math\linear\glms_euler_xyz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L66) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_xyz ( vec3s angles )` |
| [`math\linear\glms_euler_xyz_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L167) | creates NEW quaternion using rotation angles and does rotations in x y z order (roll pitch yaw) `static inline __attribute ( ( always_inline ) ) versors glms_euler_xyz_quat ( vec3s angles )` |
| [`math\linear\glms_euler_xzy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L80) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_xzy ( vec3s angles )` |
| [`math\linear\glms_euler_xzy_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L182) | creates NEW quaternion using rotation angles and does rotations in x z y order (roll yaw pitch) `static inline __attribute ( ( always_inline ) ) versors glms_euler_xzy_quat ( vec3s angles )` |
| [`math\linear\glms_euler_yxz`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L95) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_yxz ( vec3s angles )` |
| [`math\linear\glms_euler_yxz_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L197) | creates NEW quaternion using rotation angles and does rotations in y x z order (pitch roll yaw) `static inline __attribute ( ( always_inline ) ) versors glms_euler_yxz_quat ( vec3s angles )` |
| [`math\linear\glms_euler_yzx`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L109) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_yzx ( vec3s angles )` |
| [`math\linear\glms_euler_yzx_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L212) | creates NEW quaternion using rotation angles and does rotations in y z x order (pitch yaw roll) `static inline __attribute ( ( always_inline ) ) versors glms_euler_yzx_quat ( vec3s angles )` |
| [`math\linear\glms_euler_zxy`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L123) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_zxy ( vec3s angles )` |
| [`math\linear\glms_euler_zxy_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L227) | creates NEW quaternion using rotation angles and does rotations in z x y order (yaw roll pitch) `static inline __attribute ( ( always_inline ) ) versors glms_euler_zxy_quat ( vec3s angles )` |
| [`math\linear\glms_euler_zyx`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L137) | build rotation matrix from euler angles `static inline __attribute ( ( always_inline ) ) mat4s glms_euler_zyx ( vec3s angles )` |
| [`math\linear\glms_euler_zyx_quat`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/euler.h#L242) | creates NEW quaternion using rotation angles and does rotations in z y x order (yaw pitch roll) `static inline __attribute ( ( always_inline ) ) versors glms_euler_zyx_quat ( vec3s angles )` |

#### `cglm/struct/frustum.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_frustum_box`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/frustum.h#L120) | finds bounding box of frustum relative to given matrix e.g. view mat `static inline __attribute ( ( always_inline ) ) void glms_frustum_box ( vec4s corners [ 8 ] , mat4s m , vec3s box [ 2 ] )` |
| [`math\linear\glms_frustum_center`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/frustum.h#L102) | finds center of view frustum `static inline __attribute ( ( always_inline ) ) vec4s glms_frustum_center ( vec4s corners [ 8 ] )` |
| [`math\linear\glms_frustum_corners`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/frustum.h#L88) | extracts view frustum corners using clip-space coordinates `static inline __attribute ( ( always_inline ) ) void glms_frustum_corners ( mat4s invMat , vec4s dest [ 8 ] )` |
| [`math\linear\glms_frustum_corners_at`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/frustum.h#L143) | finds planes corners which is between near and far planes (parallel) `static inline __attribute ( ( always_inline ) ) void glms_frustum_corners_at ( vec4s corners [ 8 ] , float splitDist , float farDist , vec4s planeCorners [ 4 ] )` |
| [`math\linear\glms_frustum_planes`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/frustum.h#L57) | extracts view frustum planes `static inline __attribute ( ( always_inline ) ) void glms_frustum_planes ( mat4s m , vec4s dest [ 6 ] )` |

#### `cglm/struct/handed/euler_to_quat_lh.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_euler_xyz_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_lh.h#L33) | creates NEW quaternion using rotation angles and does rotations in x y z order in left hand (roll pitch yaw) `CGLM_INLINE versors glms_euler_xyz_quat_lh ( vec3s angles )` |
| [`math\linear\glms_euler_xzy_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_lh.h#L48) | creates NEW quaternion using rotation angles and does rotations in x z y order in left hand (roll yaw pitch) `CGLM_INLINE versors glms_euler_xzy_quat_lh ( vec3s angles )` |
| [`math\linear\glms_euler_yxz_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_lh.h#L63) | creates NEW quaternion using rotation angles and does rotations in y x z order in left hand (pitch roll yaw) `CGLM_INLINE versors glms_euler_yxz_quat_lh ( vec3s angles )` |
| [`math\linear\glms_euler_yzx_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_lh.h#L78) | creates NEW quaternion using rotation angles and does rotations in y z x order in left hand (pitch yaw roll) `CGLM_INLINE versors glms_euler_yzx_quat_lh ( vec3s angles )` |
| [`math\linear\glms_euler_zxy_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_lh.h#L93) | creates NEW quaternion using rotation angles and does rotations in z x y order in left hand (yaw roll pitch) `CGLM_INLINE versors glms_euler_zxy_quat_lh ( vec3s angles )` |
| [`math\linear\glms_euler_zyx_quat_lh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_lh.h#L108) | creates NEW quaternion using rotation angles and does rotations in z y x order in left hand (yaw pitch roll) `CGLM_INLINE versors glms_euler_zyx_quat_lh ( vec3s angles )` |

#### `cglm/struct/handed/euler_to_quat_rh.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_euler_xyz_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_rh.h#L33) | creates NEW quaternion using rotation angles and does rotations in x y z order in right hand (roll pitch yaw) `CGLM_INLINE versors glms_euler_xyz_quat_rh ( vec3s angles )` |
| [`math\linear\glms_euler_xzy_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_rh.h#L48) | creates NEW quaternion using rotation angles and does rotations in x z y order in right hand (roll yaw pitch) `CGLM_INLINE versors glms_euler_xzy_quat_rh ( vec3s angles )` |
| [`math\linear\glms_euler_yxz_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_rh.h#L63) | creates NEW quaternion using rotation angles and does rotations in y x z order in right hand (pitch roll yaw) `CGLM_INLINE versors glms_euler_yxz_quat_rh ( vec3s angles )` |
| [`math\linear\glms_euler_yzx_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_rh.h#L78) | creates NEW quaternion using rotation angles and does rotations in y z x order in right hand (pitch yaw roll) `CGLM_INLINE versors glms_euler_yzx_quat_rh ( vec3s angles )` |
| [`math\linear\glms_euler_zxy_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_rh.h#L93) | creates NEW quaternion using rotation angles and does rotations in z x y order in right hand (yaw roll pitch) `CGLM_INLINE versors glms_euler_zxy_quat_rh ( vec3s angles )` |
| [`math\linear\glms_euler_zyx_quat_rh`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/handed/euler_to_quat_rh.h#L108) | creates NEW quaternion using rotation angles and does rotations in z y x order in right hand (yaw pitch roll) `CGLM_INLINE versors glms_euler_zyx_quat_rh ( vec3s angles )` |

#### `cglm/struct/io.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_aabb_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L98) | `static inline __attribute ( ( always_inline ) ) void glms_aabb_print ( vec3s bbox [ 2 ] , const char * __restrict tag , FILE * __restrict ostream )` |
| [`math\linear\glms_ivec2_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L84) | `static inline __attribute ( ( always_inline ) ) void glms_ivec2_print ( ivec2s vec , FILE * __restrict ostream )` |
| [`math\linear\glms_ivec3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L70) | `static inline __attribute ( ( always_inline ) ) void glms_ivec3_print ( ivec3s vec , FILE * __restrict ostream )` |
| [`math\linear\glms_ivec4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L56) | `static inline __attribute ( ( always_inline ) ) void glms_ivec4_print ( ivec4s vec , FILE * __restrict ostream )` |
| [`math\linear\glms_mat3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L42) | `static inline __attribute ( ( always_inline ) ) void glms_mat3_print ( mat3s matrix , FILE * __restrict ostream )` |
| [`math\linear\glms_mat4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L34) | `static inline __attribute ( ( always_inline ) ) void glms_mat4_print ( mat4s matrix , FILE * __restrict ostream )` |
| [`math\linear\glms_vec2_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L77) | `static inline __attribute ( ( always_inline ) ) void glms_vec2_print ( vec2s vec , FILE * __restrict ostream )` |
| [`math\linear\glms_vec3_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L63) | `static inline __attribute ( ( always_inline ) ) void glms_vec3_print ( vec3s vec , FILE * __restrict ostream )` |
| [`math\linear\glms_vec4_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L49) | `static inline __attribute ( ( always_inline ) ) void glms_vec4_print ( vec4s vec , FILE * __restrict ostream )` |
| [`math\linear\glms_versor_print`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L91) | `static inline __attribute ( ( always_inline ) ) void glms_versor_print ( versors vec , FILE * __restrict ostream )` |

#### `cglm/struct/ivec2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ivec2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L82) | init ivec2 using ivec3 or ivec4 `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2 ( int * __restrict v )` |
| [`math\linear\glms_ivec2_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L97) | `CGLM_INLINE void glms_ivec2_ ( pack ) ( ivec2s dst [ ] , ivec2 src [ ] , size_t len )` |
| [`math\linear\glms_ivec2_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L702) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_abs ( ivec2s v )` |
| [`math\linear\glms_ivec2_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L187) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_add ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L325) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_addadd ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L342) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_addadds ( ivec2s a , int s , ivec2s dest )` |
| [`math\linear\glms_ivec2_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L202) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_adds ( ivec2s v , int s )` |
| [`math\linear\glms_ivec2_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L495) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_addsub ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L512) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_addsubs ( ivec2s a , int s , ivec2s dest )` |
| [`math\linear\glms_ivec2_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L689) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_clamp ( ivec2s v , int minVal , int maxVal )` |
| [`math\linear\glms_ivec2_cross`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L174) | `static inline __attribute ( ( always_inline ) ) int glms_ivec2_cross ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L607) | `static inline __attribute ( ( always_inline ) ) float glms_ivec2_distance ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L594) | `static inline __attribute ( ( always_inline ) ) int glms_ivec2_distance2 ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L277) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_div ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L292) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_divs ( ivec2s v , int s )` |
| [`math\linear\glms_ivec2_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L158) | `static inline __attribute ( ( always_inline ) ) int glms_ivec2_dot ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L633) | `static inline __attribute ( ( always_inline ) ) _Bool glms_ivec2_eq ( ivec2s v , int val )` |
| [`math\linear\glms_ivec2_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L645) | `static inline __attribute ( ( always_inline ) ) _Bool glms_ivec2_eqv ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L619) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_fill ( int val )` |
| [`math\linear\glms_ivec2_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L427) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_maxadd ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L563) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_maxsub ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L658) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_maxv ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L444) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_minadd ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L580) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_minsub ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L673) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_minv ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_mod`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L307) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_mod ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L247) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_mul ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L393) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_muladd ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L410) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_muladds ( ivec2s a , int s , ivec2s dest )` |
| [`math\linear\glms_ivec2_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L529) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_mulsub ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L546) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_mulsubs ( ivec2s a , int s , ivec2s dest )` |
| [`math\linear\glms_ivec2_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L142) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_one ( void )` |
| [`math\linear\glms_ivec2_pack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L97) | `static inline __attribute ( ( always_inline ) ) void glms_ivec2_pack ( ivec2s dst [ ] , ivec2 src [ ] , size_t len )` |
| [`math\linear\glms_ivec2_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L262) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_scale ( ivec2s v , int s )` |
| [`math\linear\glms_ivec2_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L217) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_sub ( ivec2s a , ivec2s b )` |
| [`math\linear\glms_ivec2_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L359) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_subadd ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L376) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_subadds ( ivec2s a , int s , ivec2s dest )` |
| [`math\linear\glms_ivec2_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L232) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_subs ( ivec2s v , int s )` |
| [`math\linear\glms_ivec2_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L461) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_subsub ( ivec2s a , ivec2s b , ivec2s dest )` |
| [`math\linear\glms_ivec2_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L478) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_subsubs ( ivec2s a , int s , ivec2s dest )` |
| [`math\linear\glms_ivec2_unpack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L114) | `static inline __attribute ( ( always_inline ) ) void glms_ivec2_unpack ( ivec2 dst [ ] , ivec2s src [ ] , size_t len )` |
| [`math\linear\glms_ivec2_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec2.h#L129) | `static inline __attribute ( ( always_inline ) ) ivec2s glms_ivec2_zero ( void )` |

#### `cglm/struct/ivec3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\glms_ivec3`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L82) | init ivec3 using ivec4 `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3 ( ivec4s v4 )` |
| [`math\linear\glms_ivec3_`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L97) | `CGLM_INLINE void glms_ivec3_ ( pack ) ( ivec3s dst [ ] , ivec3 src [ ] , size_t len )` |
| [`math\linear\glms_ivec3_abs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L719) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_abs ( ivec3s v )` |
| [`math\linear\glms_ivec3_add`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L202) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_add ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_addadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L342) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_addadd ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_addadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L359) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_addadds ( ivec3s a , int s , ivec3s dest )` |
| [`math\linear\glms_ivec3_adds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L217) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_adds ( ivec3s v , int s )` |
| [`math\linear\glms_ivec3_addsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L512) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_addsub ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_addsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L529) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_addsubs ( ivec3s a , int s , ivec3s dest )` |
| [`math\linear\glms_ivec3_clamp`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L706) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_clamp ( ivec3s v , int minVal , int maxVal )` |
| [`math\linear\glms_ivec3_distance`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L624) | `static inline __attribute ( ( always_inline ) ) float glms_ivec3_distance ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_distance2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L611) | `static inline __attribute ( ( always_inline ) ) int glms_ivec3_distance2 ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_div`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L292) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_div ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_divs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L307) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_divs ( ivec3s v , int s )` |
| [`math\linear\glms_ivec3_dot`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L158) | `static inline __attribute ( ( always_inline ) ) int glms_ivec3_dot ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_eq`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L650) | `static inline __attribute ( ( always_inline ) ) _Bool glms_ivec3_eq ( ivec3s v , int val )` |
| [`math\linear\glms_ivec3_eqv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L662) | `static inline __attribute ( ( always_inline ) ) _Bool glms_ivec3_eqv ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_fill`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L636) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_fill ( int val )` |
| [`math\linear\glms_ivec3_maxadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L444) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_maxadd ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_maxsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L580) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_maxsub ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_maxv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L675) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_maxv ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_minadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L461) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_minadd ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_minsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L597) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_minsub ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_minv`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L690) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_minv ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_mod`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L324) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_mod ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_mul`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L262) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_mul ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_muladd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L410) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_muladd ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_muladds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L427) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_muladds ( ivec3s a , int s , ivec3s dest )` |
| [`math\linear\glms_ivec3_mulsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L546) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_mulsub ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_mulsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L563) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_mulsubs ( ivec3s a , int s , ivec3s dest )` |
| [`math\linear\glms_ivec3_norm`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L189) | `static inline __attribute ( ( always_inline ) ) int glms_ivec3_norm ( ivec3s v )` |
| [`math\linear\glms_ivec3_norm2`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L175) | `static inline __attribute ( ( always_inline ) ) int glms_ivec3_norm2 ( ivec3s v )` |
| [`math\linear\glms_ivec3_one`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L142) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_one ( void )` |
| [`math\linear\glms_ivec3_pack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L97) | `static inline __attribute ( ( always_inline ) ) void glms_ivec3_pack ( ivec3s dst [ ] , ivec3 src [ ] , size_t len )` |
| [`math\linear\glms_ivec3_scale`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L277) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_scale ( ivec3s v , int s )` |
| [`math\linear\glms_ivec3_sub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L232) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_sub ( ivec3s a , ivec3s b )` |
| [`math\linear\glms_ivec3_subadd`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L376) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_subadd ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_subadds`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L393) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_subadds ( ivec3s a , int s , ivec3s dest )` |
| [`math\linear\glms_ivec3_subs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L247) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_subs ( ivec3s v , int s )` |
| [`math\linear\glms_ivec3_subsub`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L478) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_subsub ( ivec3s a , ivec3s b , ivec3s dest )` |
| [`math\linear\glms_ivec3_subsubs`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L495) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_subsubs ( ivec3s a , int s , ivec3s dest )` |
| [`math\linear\glms_ivec3_unpack`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L114) | `static inline __attribute ( ( always_inline ) ) void glms_ivec3_unpack ( ivec3 dst [ ] , ivec3s src [ ] , size_t len )` |
| [`math\linear\glms_ivec3_zero`](../../third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ivec3.h#L129) | `static inline __attribute ( ( always_inline ) ) ivec3s glms_ivec3_zero ( void )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
