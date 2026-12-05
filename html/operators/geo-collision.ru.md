# Пересечения и столкновения

[Все группы операторов](../operators.ru.md)

Группа: `geo\collision`.

## Библиотеки

- [cute_c2](#library-bundles-extra-cute-c2)
- [libccd](#library-text-hash-extra-libccd)

<a id="library-bundles-extra-cute-c2"></a>
## cute_c2

Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. Фигуры передаются по значению с точным C-размещением.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx)

### Пример

Проверка пересечения двух единичных кругов с расстоянием между центрами 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_c2\capi_c7c06695b6a0cf60(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `A` | A c2Circle value with p = (0, 0) and r = 1. |
| `B` | A c2Circle value with p = (1, 0) and r = 1. |

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\collision\c2AABBtoAABB`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L289) | `CUTE_C2_API int c2AABBtoAABB ( c2AABB A , c2AABB B )` |
| [`geo\collision\c2AABBtoAABBManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L314) | `CUTE_C2_API void c2AABBtoAABBManifold ( c2AABB A , c2AABB B , c2Manifold * m )` |
| [`geo\collision\c2AABBtoCapsule`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L290) | `CUTE_C2_API int c2AABBtoCapsule ( c2AABB A , c2Capsule B )` |
| [`geo\collision\c2AABBtoCapsuleManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L315) | `CUTE_C2_API void c2AABBtoCapsuleManifold ( c2AABB A , c2Capsule B , c2Manifold * m )` |
| [`geo\collision\c2AABBtoPoly`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L293) | `CUTE_C2_API int c2AABBtoPoly ( c2AABB A , const c2Poly * B , const c2x * bx )` |
| [`geo\collision\c2AABBtoPolyManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L318) | `CUTE_C2_API void c2AABBtoPolyManifold ( c2AABB A , const c2Poly * B , const c2x * bx , c2Manifold * m )` |
| [`geo\collision\c2Absv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L474) | `C2_INLINE c2v c2Absv ( c2v a )` |
| [`geo\collision\c2Add`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L462) | `C2_INLINE c2v c2Add ( c2v a , c2v b )` |
| [`geo\collision\c2BBVerts`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L521) | `C2_INLINE void c2BBVerts ( c2v * out , c2AABB * bb )` |
| [`geo\collision\c2CCW90`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L469) | `C2_INLINE c2v c2CCW90 ( c2v a )` |
| [`geo\collision\c2CapsuletoCapsule`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L291) | `CUTE_C2_API int c2CapsuletoCapsule ( c2Capsule A , c2Capsule B )` |
| [`geo\collision\c2CapsuletoCapsuleManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L316) | `CUTE_C2_API void c2CapsuletoCapsuleManifold ( c2Capsule A , c2Capsule B , c2Manifold * m )` |
| [`geo\collision\c2CapsuletoPoly`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L294) | `CUTE_C2_API int c2CapsuletoPoly ( c2Capsule A , const c2Poly * B , const c2x * bx )` |
| [`geo\collision\c2CapsuletoPolyManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L319) | `CUTE_C2_API void c2CapsuletoPolyManifold ( c2Capsule A , const c2Poly * B , const c2x * bx , c2Manifold * m )` |
| [`geo\collision\c2CastRay`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L429) | `CUTE_C2_API int c2CastRay ( c2Ray A , const void * B , const c2x * bx , C2_TYPE typeB , c2Raycast * out )` |
| [`geo\collision\c2CircletoAABB`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L287) | `CUTE_C2_API int c2CircletoAABB ( c2Circle A , c2AABB B )` |
| [`geo\collision\c2CircletoAABBManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L312) | `CUTE_C2_API void c2CircletoAABBManifold ( c2Circle A , c2AABB B , c2Manifold * m )` |
| [`geo\collision\c2CircletoCapsule`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L288) | `CUTE_C2_API int c2CircletoCapsule ( c2Circle A , c2Capsule B )` |
| [`geo\collision\c2CircletoCapsuleManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L313) | `CUTE_C2_API void c2CircletoCapsuleManifold ( c2Circle A , c2Capsule B , c2Manifold * m )` |
| [`geo\collision\c2CircletoCircle`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L286) | `CUTE_C2_API int c2CircletoCircle ( c2Circle A , c2Circle B )` |
| [`geo\collision\c2CircletoCircleManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L311) | `CUTE_C2_API void c2CircletoCircleManifold ( c2Circle A , c2Circle B , c2Manifold * m )` |
| [`geo\collision\c2CircletoPoly`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L292) | `CUTE_C2_API int c2CircletoPoly ( c2Circle A , const c2Poly * B , const c2x * bx )` |
| [`geo\collision\c2CircletoPolyManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L317) | `CUTE_C2_API void c2CircletoPolyManifold ( c2Circle A , const c2Poly * B , const c2x * bx , c2Manifold * m )` |
| [`geo\collision\c2Clampv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L473) | `C2_INLINE c2v c2Clampv ( c2v a , c2v lo , c2v hi )` |
| [`geo\collision\c2Collide`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L428) | `CUTE_C2_API void c2Collide ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB , c2Manifold * m )` |
| [`geo\collision\c2Collided`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L427) | `CUTE_C2_API int c2Collided ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB )` |
| [`geo\collision\c2Det2`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L470) | `C2_INLINE float c2Det2 ( c2v a , c2v b )` |
| [`geo\collision\c2Dist`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L515) | `C2_INLINE float c2Dist ( c2h h , c2v p )` |
| [`geo\collision\c2Div`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L467) | `C2_INLINE c2v c2Div ( c2v a , float b )` |
| [`geo\collision\c2Dot`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L464) | `C2_INLINE float c2Dot ( c2v a , c2v b )` |
| [`geo\collision\c2GJK`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L358) | `CUTE_C2_API float c2GJK ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v * outA , c2v * outB , int use_radius , int * iterations , c2GJKCache * cache )` |
| [`geo\collision\c2Hmax`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L476) | `C2_INLINE float c2Hmax ( c2v a )` |
| [`geo\collision\c2Hmin`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L475) | `C2_INLINE float c2Hmin ( c2v a )` |
| [`geo\collision\c2Hull`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L417) | `CUTE_C2_API int c2Hull ( c2v * verts , int count )` |
| [`geo\collision\c2Inflate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L413) | `CUTE_C2_API void c2Inflate ( void * shape , C2_TYPE type , float skin_factor )` |
| [`geo\collision\c2Intersect`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L519) | `C2_INLINE c2v c2Intersect ( c2v a , c2v b , float da , float db )` |
| [`geo\collision\c2Len`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L477) | `C2_INLINE float c2Len ( c2v a )` |
| [`geo\collision\c2Lerp`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L481) | `C2_INLINE c2v c2Lerp ( c2v a , c2v b , float t )` |
| [`geo\collision\c2MakePoly`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L421) | `CUTE_C2_API void c2MakePoly ( c2Poly * p )` |
| [`geo\collision\c2Maxv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L472) | `C2_INLINE c2v c2Maxv ( c2v a , c2v b )` |
| [`geo\collision\c2Minv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L471) | `C2_INLINE c2v c2Minv ( c2v a , c2v b )` |
| [`geo\collision\c2Mulmm`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L502) | `C2_INLINE c2m c2Mulmm ( c2m a , c2m b )` |
| [`geo\collision\c2MulmmT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L503) | `C2_INLINE c2m c2MulmmT ( c2m a , c2m b )` |
| [`geo\collision\c2Mulmv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L500) | `C2_INLINE c2v c2Mulmv ( c2m a , c2v b )` |
| [`geo\collision\c2MulmvT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L501) | `C2_INLINE c2v c2MulmvT ( c2m a , c2v b )` |
| [`geo\collision\c2Mulrr`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L497) | `C2_INLINE c2r c2Mulrr ( c2r a , c2r b )` |
| [`geo\collision\c2MulrrT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L498) | `C2_INLINE c2r c2MulrrT ( c2r a , c2r b )` |
| [`geo\collision\c2Mulrv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L495) | `C2_INLINE c2v c2Mulrv ( c2r a , c2v b )` |
| [`geo\collision\c2MulrvT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L496) | `C2_INLINE c2v c2MulrvT ( c2r a , c2v b )` |
| [`geo\collision\c2Mulvs`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L465) | `C2_INLINE c2v c2Mulvs ( c2v a , float b )` |
| [`geo\collision\c2Mulvv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L466) | `C2_INLINE c2v c2Mulvv ( c2v a , c2v b )` |
| [`geo\collision\c2Mulxh`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L517) | `C2_INLINE c2h c2Mulxh ( c2x a , c2h b )` |
| [`geo\collision\c2MulxhT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L518) | `C2_INLINE c2h c2MulxhT ( c2x a , c2h b )` |
| [`geo\collision\c2Mulxv`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L507) | `C2_INLINE c2v c2Mulxv ( c2x a , c2v b )` |
| [`geo\collision\c2MulxvT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L508) | `C2_INLINE c2v c2MulxvT ( c2x a , c2v b )` |
| [`geo\collision\c2Mulxx`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L509) | `C2_INLINE c2x c2Mulxx ( c2x a , c2x b )` |
| [`geo\collision\c2MulxxT`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L510) | `C2_INLINE c2x c2MulxxT ( c2x a , c2x b )` |
| [`geo\collision\c2Neg`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L480) | `C2_INLINE c2v c2Neg ( c2v a )` |
| [`geo\collision\c2Norm`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L478) | `C2_INLINE c2v c2Norm ( c2v a )` |
| [`geo\collision\c2Norms`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L418) | `CUTE_C2_API void c2Norms ( c2v * verts , c2v * norms , int count )` |
| [`geo\collision\c2Origin`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L514) | `C2_INLINE c2v c2Origin ( c2h h )` |
| [`geo\collision\c2Parallel`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L482) | `C2_INLINE int c2Parallel ( c2v a , c2v b , float kTol )` |
| [`geo\collision\c2PolytoPoly`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L295) | `CUTE_C2_API int c2PolytoPoly ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx )` |
| [`geo\collision\c2PolytoPolyManifold`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L320) | `CUTE_C2_API void c2PolytoPolyManifold ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx , c2Manifold * m )` |
| [`geo\collision\c2Project`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L516) | `C2_INLINE c2v c2Project ( c2h h , c2v p )` |
| [`geo\collision\c2RaytoAABB`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L302) | `CUTE_C2_API int c2RaytoAABB ( c2Ray A , c2AABB B , c2Raycast * out )` |
| [`geo\collision\c2RaytoCapsule`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L303) | `CUTE_C2_API int c2RaytoCapsule ( c2Ray A , c2Capsule B , c2Raycast * out )` |
| [`geo\collision\c2RaytoCircle`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L301) | `CUTE_C2_API int c2RaytoCircle ( c2Ray A , c2Circle B , c2Raycast * out )` |
| [`geo\collision\c2RaytoPoly`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L304) | `CUTE_C2_API int c2RaytoPoly ( c2Ray A , const c2Poly * B , const c2x * bx_ptr , c2Raycast * out )` |
| [`geo\collision\c2Rot`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L491) | `C2_INLINE c2r c2Rot ( float radians )` |
| [`geo\collision\c2RotIdentity`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L492) | `C2_INLINE c2r c2RotIdentity ( void )` |
| [`geo\collision\c2RotX`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L493) | `C2_INLINE c2v c2RotX ( c2r r )` |
| [`geo\collision\c2RotY`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L494) | `C2_INLINE c2v c2RotY ( c2r r )` |
| [`geo\collision\c2SafeNorm`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L479) | `C2_INLINE c2v c2SafeNorm ( c2v a )` |
| [`geo\collision\c2SinCos`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L447) | `C2_INLINE void c2SinCos ( float radians , float * s , float * c )` |
| [`geo\collision\c2Skew`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L468) | `C2_INLINE c2v c2Skew ( c2v a )` |
| [`geo\collision\c2Sub`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L463) | `C2_INLINE c2v c2Sub ( c2v a , c2v b )` |
| [`geo\collision\c2TOI`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L399) | `CUTE_C2_API c2TOIResult c2TOI ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , c2v vA , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v vB , int use_radius )` |
| [`geo\collision\c2Transform`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L511) | `C2_INLINE c2x c2Transform ( c2v p , float radians )` |
| [`geo\collision\c2V`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L461) | `C2_INLINE c2v c2V ( float x , float y )` |
| [`geo\collision\c2xIdentity`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L506) | `C2_INLINE c2x c2xIdentity ( void )` |

<a id="library-text-hash-extra-libccd"></a>
## libccd

Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR.

[Справка библиотеки](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3) · [Каталог операций](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx)

### Пример

Проверка двух осевых параллелепипедов с полуразмером 1 и центрами (0,0,0), (3,0,0): пересечения нет.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libccd\capi_6bc0a889cada71cd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_obj1` | A live native box fixture with center \[0,0,0\] and half extent 1. |
| `arg_obj2` | A live native box fixture with center \[3,0,0\] and half extent 1. |
| `arg_ccd` | A ccd\_t initialized with CCD\_INIT, support1/support2 mappings for these boxes, center callbacks, and max\_iterations=128. |

Условия примера:

- Use the pinned double-precision ccd\_real\_t profile from the retained geometry fixture.
- Support callbacks choose the signed extreme corner immediately; they neither retain the temporary direction pointer nor depend on Message replies.
- The collision query borrows both shapes and the ccd configuration. The fixture owns callback code and all native objects.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libccd/src/ccd/ccd.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\collision\ccdFirstDirDefault`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/ccd.h#L75) | `CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )` |
| [`geo\collision\ccdGJKIntersect`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/ccd.h#L96) | `CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )` |
| [`geo\collision\ccdGJKPenetration`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/ccd.h#L124) | Computes penetration of obj2 into obj1. `CCD_EXPORT int ccdGJKPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )` |
| [`geo\collision\ccdGJKSeparate`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/ccd.h#L107) | This function computes separation vector of two objects. `CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )` |
| [`geo\collision\ccdMPRIntersect`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/ccd.h#L131) | `CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )` |
| [`geo\collision\ccdMPRPenetration`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/ccd.h#L146) | Computes penetration of obj2 into obj1. `CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )` |

#### `libccd/src/ccd/quat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\collision\ccdQuatCopy`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L40) | `_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )` |
| [`geo\collision\ccdQuatInvert`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L64) | `_ccd_inline int ccdQuatInvert ( ccd_quat_t * q )` |
| [`geo\collision\ccdQuatInvert2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L65) | `_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )` |
| [`geo\collision\ccdQuatLen`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L37) | `_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )` |
| [`geo\collision\ccdQuatLen2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L36) | `_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )` |
| [`geo\collision\ccdQuatMul`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L52) | `_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )` |
| [`geo\collision\ccdQuatMul2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L57) | `_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )` |
| [`geo\collision\ccdQuatNormalize`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L42) | `_ccd_inline int ccdQuatNormalize ( ccd_quat_t * q )` |
| [`geo\collision\ccdQuatRotVec`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L71) | Rotate vector v by quaternion q. `_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )` |
| [`geo\collision\ccdQuatScale`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L47) | `_ccd_inline void ccdQuatScale ( ccd_quat_t * q , ccd_real_t k )` |
| [`geo\collision\ccdQuatSet`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L39) | `_ccd_inline void ccdQuatSet ( ccd_quat_t * q , ccd_real_t x , ccd_real_t y , ccd_real_t z , ccd_real_t w )` |
| [`geo\collision\ccdQuatSetAngleAxis`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/quat.h#L44) | `_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )` |

#### `libccd/src/ccd/vec3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\collision\ccdEq`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L110) | `_ccd_inline int ccdEq ( ccd_real_t a , ccd_real_t b )` |
| [`geo\collision\ccdIsZero`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L108) | `_ccd_inline int ccdIsZero ( ccd_real_t val )` |
| [`geo\collision\ccdSign`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L106) | `_ccd_inline int ccdSign ( ccd_real_t val )` |
| [`geo\collision\ccdVec3Add`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L154) | Adds coordinates of vector w to vector v. v = v + w `_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )` |
| [`geo\collision\ccdVec3Copy`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L144) | `_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )` |
| [`geo\collision\ccdVec3Cross`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L180) | `_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )` |
| [`geo\collision\ccdVec3Dist2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L136) | `_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )` |
| [`geo\collision\ccdVec3Dot`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L175) | Dot product of two vectors. `_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )` |
| [`geo\collision\ccdVec3Eq`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L126) | `_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )` |
| [`geo\collision\ccdVec3Len2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L131) | `_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )` |
| [`geo\collision\ccdVec3Normalize`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L169) | Normalizes given vector to unit length. `_ccd_inline void ccdVec3Normalize ( ccd_vec3_t * d )` |
| [`geo\collision\ccdVec3PointSegmentDist2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L188) | `CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )` |
| [`geo\collision\ccdVec3PointTriDist2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L198) | `CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )` |
| [`geo\collision\ccdVec3Scale`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L164) | `_ccd_inline void ccdVec3Scale ( ccd_vec3_t * d , ccd_real_t k )` |
| [`geo\collision\ccdVec3Set`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L139) | `_ccd_inline void ccdVec3Set ( ccd_vec3_t * v , ccd_real_t x , ccd_real_t y , ccd_real_t z )` |
| [`geo\collision\ccdVec3Sub`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L149) | Substracts coordinates of vector w from vector v. v = v - w `_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )` |
| [`geo\collision\ccdVec3Sub2`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L159) | `_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )` |
| [`geo\collision\ccdVec3X`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L119) | `_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )` |
| [`geo\collision\ccdVec3Y`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L120) | `_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )` |
| [`geo\collision\ccdVec3Z`](../../third_party/lmx_c99_compact/vendor/libccd/src/ccd/vec3.h#L121) | `_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )` |

[Все группы операторов](../operators.ru.md)
