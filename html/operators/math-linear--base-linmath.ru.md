# linmath

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-base-linmath"></a>
## linmath

Компактные операции с векторами, матрицами и кватернионами типа float. Длины массивов и порядок строк и столбцов задаются контрактом каждой функции.

[Справка библиотеки](../../docs/core_catalog/bindings/base_linmath.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_linmath.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_linmath.lmx)

### Пример

Вычисление евклидовой длины вектора (3,4).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_linmath\capi_5c0df10b87cda4a9(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | A readable native vec2 with exactly two float elements \[3.0, 4.0\]. |

Ожидаемое значение в проверке примера: `5.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_linmath.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\mat4x4_add`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L140) | `static inline void mat4x4_add ( mat4x4 M , mat4x4 const a , mat4x4 const b )` |
| [`math\linear\mat4x4_arcball`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L576) | `static inline void mat4x4_arcball ( mat4x4 R , mat4x4 const M , vec2 const _a , vec2 const _b , float s )` |
| [`math\linear\mat4x4_col`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L125) | `static inline void mat4x4_col ( vec4 r , mat4x4 const M , int i )` |
| [`math\linear\mat4x4_dup`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L113) | `static inline void mat4x4_dup ( mat4x4 M , mat4x4 const N )` |
| [`math\linear\mat4x4_from_quat`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L502) | `static inline void mat4x4_from_quat ( mat4x4 M , quat const q )` |
| [`math\linear\mat4x4_from_vec3_mul_outer`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L202) | `static inline void mat4x4_from_vec3_mul_outer ( mat4x4 M , vec3 const a , vec3 const b )` |
| [`math\linear\mat4x4_frustum`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L342) | `static inline void mat4x4_frustum ( mat4x4 M , float l , float r , float b , float t , float n , float f )` |
| [`math\linear\mat4x4_identity`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L106) | `static inline void mat4x4_identity ( mat4x4 M )` |
| [`math\linear\mat4x4_invert`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L278) | `static inline void mat4x4_invert ( mat4x4 T , mat4x4 const M )` |
| [`math\linear\mat4x4_look_at`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L400) | `static inline void mat4x4_look_at ( mat4x4 m , vec3 const eye , vec3 const center , vec3 const up )` |
| [`math\linear\mat4x4_mul`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L165) | `static inline void mat4x4_mul ( mat4x4 M , mat4x4 const a , mat4x4 const b )` |
| [`math\linear\mat4x4_mul_vec4`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L176) | `static inline void mat4x4_mul_vec4 ( vec4 r , mat4x4 const M , vec4 const v )` |
| [`math\linear\mat4x4_ortho`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L358) | `static inline void mat4x4_ortho ( mat4x4 M , float l , float r , float b , float t , float n , float f )` |
| [`math\linear\mat4x4_orthonormalize`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L319) | `static inline void mat4x4_orthonormalize ( mat4x4 R , mat4x4 const M )` |
| [`math\linear\mat4x4_perspective`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L374) | `static inline void mat4x4_perspective ( mat4x4 m , float y_fov , float aspect , float n , float f )` |
| [`math\linear\mat4x4_rotate`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L208) | `static inline void mat4x4_rotate ( mat4x4 R , mat4x4 const M , float x , float y , float z , float angle )` |
| [`math\linear\mat4x4_rotate_X`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L242) | `static inline void mat4x4_rotate_X ( mat4x4 Q , mat4x4 const M , float angle )` |
| [`math\linear\mat4x4_rotate_Y`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L254) | `static inline void mat4x4_rotate_Y ( mat4x4 Q , mat4x4 const M , float angle )` |
| [`math\linear\mat4x4_rotate_Z`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L266) | `static inline void mat4x4_rotate_Z ( mat4x4 Q , mat4x4 const M , float angle )` |
| [`math\linear\mat4x4_row`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L119) | `static inline void mat4x4_row ( vec4 r , mat4x4 const M , int i )` |
| [`math\linear\mat4x4_scale`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L152) | `static inline void mat4x4_scale ( mat4x4 M , mat4x4 const a , float k )` |
| [`math\linear\mat4x4_scale_aniso`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L158) | `static inline void mat4x4_scale_aniso ( mat4x4 M , mat4x4 const a , float x , float y , float z )` |
| [`math\linear\mat4x4_sub`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L146) | `static inline void mat4x4_sub ( mat4x4 M , mat4x4 const a , mat4x4 const b )` |
| [`math\linear\mat4x4_translate`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L185) | `static inline void mat4x4_translate ( mat4x4 T , float x , float y , float z )` |
| [`math\linear\mat4x4_translate_in_place`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L192) | `static inline void mat4x4_translate_in_place ( mat4x4 M , float x , float y , float z )` |
| [`math\linear\mat4x4_transpose`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L131) | `static inline void mat4x4_transpose ( mat4x4 M , mat4x4 const N )` |
| [`math\linear\mat4x4o_mul_quat`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L532) | `static inline void mat4x4o_mul_quat ( mat4x4 R , mat4x4 const M , quat const q )` |
| [`math\linear\quat_conj`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L467) | `static inline void quat_conj ( quat r , quat const q )` |
| [`math\linear\quat_from_mat4x4`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L546) | `static inline void quat_from_mat4x4 ( quat q , mat4x4 const M )` |
| [`math\linear\quat_identity`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L449) | `static inline void quat_identity ( quat q )` |
| [`math\linear\quat_mul`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L454) | `static inline void quat_mul ( quat r , quat const p , quat const q )` |
| [`math\linear\quat_mul_vec3`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L482) | `static inline void quat_mul_vec3 ( vec3 r , quat const q , vec3 const v )` |
| [`math\linear\quat_rotate`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L474) | `static inline void quat_rotate ( quat r , float angle , vec3 const axis )` |
| [`math\linear\vec2_add`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_add ( vec2 r , vec2 const a , vec2 const b )` |
| [`math\linear\vec2_dup`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_dup ( vec2 r , vec2 const src )` |
| [`math\linear\vec2_len`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline float vec2_len ( vec2 const v )` |
| [`math\linear\vec2_max`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_max ( vec2 r , vec2 const a , vec2 const b )` |
| [`math\linear\vec2_min`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_min ( vec2 r , vec2 const a , vec2 const b )` |
| [`math\linear\vec2_mul_inner`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline float vec2_mul_inner ( vec2 const a , vec2 const b )` |
| [`math\linear\vec2_norm`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_norm ( vec2 r , vec2 const v )` |
| [`math\linear\vec2_scale`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_scale ( vec2 r , vec2 const v , float const s )` |
| [`math\linear\vec2_sub`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L70) | `static inline void vec2_sub ( vec2 r , vec2 const a , vec2 const b )` |
| [`math\linear\vec3_add`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_add ( vec3 r , vec3 const a , vec3 const b )` |
| [`math\linear\vec3_dup`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_dup ( vec3 r , vec3 const src )` |
| [`math\linear\vec3_len`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline float vec3_len ( vec3 const v )` |
| [`math\linear\vec3_max`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_max ( vec3 r , vec3 const a , vec3 const b )` |
| [`math\linear\vec3_min`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_min ( vec3 r , vec3 const a , vec3 const b )` |
| [`math\linear\vec3_mul_cross`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L74) | `static inline void vec3_mul_cross ( vec3 r , vec3 const a , vec3 const b )` |
| [`math\linear\vec3_mul_inner`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline float vec3_mul_inner ( vec3 const a , vec3 const b )` |
| [`math\linear\vec3_norm`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_norm ( vec3 r , vec3 const v )` |
| [`math\linear\vec3_reflect`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L81) | `static inline void vec3_reflect ( vec3 r , vec3 const v , vec3 const n )` |
| [`math\linear\vec3_scale`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_scale ( vec3 r , vec3 const v , float const s )` |
| [`math\linear\vec3_sub`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L71) | `static inline void vec3_sub ( vec3 r , vec3 const a , vec3 const b )` |
| [`math\linear\vec4_add`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_add ( vec4 r , vec4 const a , vec4 const b )` |
| [`math\linear\vec4_dup`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_dup ( vec4 r , vec4 const src )` |
| [`math\linear\vec4_len`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline float vec4_len ( vec4 const v )` |
| [`math\linear\vec4_max`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_max ( vec4 r , vec4 const a , vec4 const b )` |
| [`math\linear\vec4_min`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_min ( vec4 r , vec4 const a , vec4 const b )` |
| [`math\linear\vec4_mul_cross`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L89) | `static inline void vec4_mul_cross ( vec4 r , vec4 const a , vec4 const b )` |
| [`math\linear\vec4_mul_inner`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline float vec4_mul_inner ( vec4 const a , vec4 const b )` |
| [`math\linear\vec4_norm`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_norm ( vec4 r , vec4 const v )` |
| [`math\linear\vec4_reflect`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L97) | `static inline void vec4_reflect ( vec4 r , vec4 const v , vec4 const n )` |
| [`math\linear\vec4_scale`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_scale ( vec4 r , vec4 const v , float const s )` |
| [`math\linear\vec4_sub`](../../third_party/lmx_c99_compact/vendor/linmath/linmath.h#L72) | `static inline void vec4_sub ( vec4 r , vec4 const a , vec4 const b )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
