# bundles_extra:cute_c2 — method reference

Pinned source version: `1.10`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_1f7619bffab42ace"></a>
## `c2AABBtoAABB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2AABB` | Parameter of the source C declaration. |
| `B` | `c2AABB` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2AABBtoAABB ( c2AABB A , c2AABB B )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2AABBtoAABB(A := input_A; B := input_B)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7c8f917aa244f58"></a>
## `c2AABBtoAABBManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2AABB` | Parameter of the source C declaration. |
| `B` | `c2AABB` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2AABBtoAABBManifold ( c2AABB A , c2AABB B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2AABBtoAABBManifold(A := input_A; B := input_B; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_caac0f126563c0df"></a>
## `c2AABBtoCapsule`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2AABB` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2AABBtoCapsule ( c2AABB A , c2Capsule B )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2AABBtoCapsule(A := input_A; B := input_B)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2164ef3867deaa90"></a>
## `c2AABBtoCapsuleManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2AABB` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2AABBtoCapsuleManifold ( c2AABB A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2AABBtoCapsuleManifold(A := input_A; B := input_B; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L315)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e19f2804269d45a0"></a>
## `c2AABBtoPoly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2AABB` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2AABBtoPoly ( c2AABB A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2AABBtoPoly(A := input_A; B := input_B; bx := input_bx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05fcbf54452de098"></a>
## `c2AABBtoPolyManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2AABB` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2AABBtoPolyManifold ( c2AABB A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

Forms a c2Poly and uses c2PolytoPolyManifold

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2AABBtoPolyManifold(A := input_A; B := input_B; bx := input_bx; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1931) · [cute_c2.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L318)


<a id="method-capi_b9a7de0b6dac141a"></a>
## `c2Absv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Absv ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Absv(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L474)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca799efe0a30c69f"></a>
## `c2Add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Add ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Add(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b7869f7eba89ded"></a>
## `c2BBVerts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out` | `c2v *` | Parameter of the source C declaration. |
| `bb` | `c2AABB *` | Parameter of the source C declaration. |

```c
C2_INLINE void c2BBVerts ( c2v * out , c2AABB * bb )
```

**Native result:** `C2_INLINE void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2BBVerts(out := input_out; bb := input_bb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L521)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be2125befcecddff"></a>
## `c2CCW90`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2CCW90 ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CCW90(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52b77997513b0e97"></a>
## `c2CapsuletoCapsule`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CapsuletoCapsule ( c2Capsule A , c2Capsule B )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsule(A := input_A; B := input_B)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_576e713c2fcbef54"></a>
## `c2CapsuletoCapsuleManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2CapsuletoCapsuleManifold ( c2Capsule A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsuleManifold(A := input_A; B := input_B; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b96a912e50f5a2c"></a>
## `c2CapsuletoPoly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CapsuletoPoly ( c2Capsule A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CapsuletoPoly(A := input_A; B := input_B; bx := input_bx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e243a2dbb850e17d"></a>
## `c2CapsuletoPolyManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2CapsuletoPolyManifold ( c2Capsule A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CapsuletoPolyManifold(A := input_A; B := input_B; bx := input_bx; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L319)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_055bc5d59d206cf4"></a>
## `c2CastRay`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Parameter of the source C declaration. |
| `B` | `const void *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `typeB` | `C2_TYPE` | Parameter of the source C declaration. |
| `out` | `c2Raycast *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CastRay ( c2Ray A , const void * B , const c2x * bx , C2_TYPE typeB , c2Raycast * out )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CastRay(A := input_A; B := input_B; bx := input_bx; typeB := input_typeB; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L429)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1894ad112fcaaf21"></a>
## `c2CircletoAABB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `c2AABB` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CircletoAABB ( c2Circle A , c2AABB B )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoAABB(A := input_A; B := input_B)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be428887cfa981cd"></a>
## `c2CircletoAABBManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `c2AABB` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2CircletoAABBManifold ( c2Circle A , c2AABB B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoAABBManifold(A := input_A; B := input_B; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c819d89ca70b8a41"></a>
## `c2CircletoCapsule`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CircletoCapsule ( c2Circle A , c2Capsule B )
```

See: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoCapsule(A := input_A; B := input_B)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1401) · [cute_c2.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L288)


<a id="method-capi_9906dc148100cb9c"></a>
## `c2CircletoCapsuleManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2CircletoCapsuleManifold ( c2Circle A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoCapsuleManifold(A := input_A; B := input_B; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L313)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7c06695b6a0cf60"></a>
## `c2CircletoCircle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `c2Circle` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CircletoCircle ( c2Circle A , c2Circle B )
```

boolean collision detection these versions are faster than the manifold versions, but only give a YES/NO result

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoCircle(A := input_A; B := input_B)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L284) · [cute_c2.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L286)


<a id="method-capi_61ba49f01970b4b9"></a>
## `c2CircletoCircleManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `c2Circle` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2CircletoCircleManifold ( c2Circle A , c2Circle B , c2Manifold * m )
```

manifold generation These functions are (generally) slower than the boolean versions, but will compute one or two points that represent the plane of contact. This information is usually needed to resolve and prevent shapes from colliding. If no collision occured the count member of the manifold struct is set to 0.

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoCircleManifold(A := input_A; B := input_B; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L306) · [cute_c2.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L311)


<a id="method-capi_7919335e68a0564b"></a>
## `c2CircletoPoly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2CircletoPoly ( c2Circle A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoPoly(A := input_A; B := input_B; bx := input_bx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4448a7849196aca6"></a>
## `c2CircletoPolyManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Circle` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2CircletoPolyManifold ( c2Circle A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2CircletoPolyManifold(A := input_A; B := input_B; bx := input_bx; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L317)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbeb0aef16e7b22b"></a>
## `c2Clampv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `lo` | `c2v` | Parameter of the source C declaration. |
| `hi` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Clampv ( c2v a , c2v lo , c2v hi )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Clampv(a := input_a; lo := input_lo; hi := input_hi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L473)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d9fc477aaf8834d"></a>
## `c2Collide`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `const void *` | Parameter of the source C declaration. |
| `ax` | `const c2x *` | Parameter of the source C declaration. |
| `typeA` | `C2_TYPE` | Parameter of the source C declaration. |
| `B` | `const void *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `typeB` | `C2_TYPE` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2Collide ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB , c2Manifold * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Collide(A := input_A; ax := input_ax; typeA := input_typeA; B := input_B; bx := input_bx; typeB := input_typeB; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L428)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a2e753ef9aa55f9"></a>
## `c2Collided`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `const void *` | Parameter of the source C declaration. |
| `ax` | `const c2x *` | Parameter of the source C declaration. |
| `typeA` | `C2_TYPE` | Parameter of the source C declaration. |
| `B` | `const void *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `typeB` | `C2_TYPE` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2Collided ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB )
```

Generic collision detection routines, useful for games that want to use some poly- morphism to write more generic-styled code. Internally calls various above functions. For AABBs/Circles/Capsules ax and bx are ignored. For polys ax and bx can define model to world transformations (for polys only), or be NULL for identity transforms.

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Collided(A := input_A; ax := input_ax; typeA := input_typeA; B := input_B; bx := input_bx; typeB := input_typeB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L423) · [cute_c2.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L427)


<a id="method-capi_7ac7997858a16472"></a>
## `c2Det2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE float c2Det2 ( c2v a , c2v b )
```

**Native result:** `C2_INLINE float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Det2(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12ddcb4e56d43fc9"></a>
## `c2Dist`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `c2h` | Parameter of the source C declaration. |
| `p` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE float c2Dist ( c2h h , c2v p )
```

**Native result:** `C2_INLINE float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Dist(h := input_h; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L515)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c81faf46273d02a5"></a>
## `c2Div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Div ( c2v a , float b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Div(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88ea02d6ebf2df28"></a>
## `c2Dot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE float c2Dot ( c2v a , c2v b )
```

**Native result:** `C2_INLINE float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Dot(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L464)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ceb1872dc84d7b0"></a>
## `c2GJK`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `const void *` | Parameter of the source C declaration. |
| `typeA` | `C2_TYPE` | Parameter of the source C declaration. |
| `ax_ptr` | `const c2x *` | Parameter of the source C declaration. |
| `B` | `const void *` | Parameter of the source C declaration. |
| `typeB` | `C2_TYPE` | Parameter of the source C declaration. |
| `bx_ptr` | `const c2x *` | Parameter of the source C declaration. |
| `outA` | `c2v *` | Parameter of the source C declaration. |
| `outB` | `c2v *` | Parameter of the source C declaration. |
| `use_radius` | `int` | Parameter of the source C declaration. |
| `iterations` | `int *` | Parameter of the source C declaration. |
| `cache` | `c2GJKCache *` | Parameter of the source C declaration. |

```c
CUTE_C2_API float c2GJK ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v * outA , c2v * outB , int use_radius , int * iterations , c2GJKCache * cache )
```

This is an advanced function, intended to be used by people who know what they're doing.

Runs the GJK algorithm to find closest points, returns distance between closest points.
outA and outB can be NULL, in this case only distance is returned. ax_ptr and bx_ptr
can be NULL, and represent local to world transformations for shapes A and B respectively.
use_radius will apply radii for capsules and circles (if set to false, spheres are
treated as points and capsules are treated as line segments i.e. rays). The cache parameter
should be NULL, as it is only for advanced usage (unless you know what you're doing, then
go ahead and use it). iterations is an optional parameter.

IMPORTANT NOTE:
The GJK function is sensitive to large shapes, since it internally will compute signed area
values. `c2GJK` is called throughout cute c2 in many ways, so try to make sure all of your
collision shapes are not gigantic. For example, try to keep the volume of all your shapes
less than 100.0f. If you need large shapes, you should use tiny collision geometry for all
cute c2 function, and simply render the geometry larger on-screen by scaling it up.

**Native result:** `float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2GJK(A := input_A; typeA := input_typeA; ax_ptr := input_ax_ptr; B := input_B; typeB := input_typeB; bx_ptr := input_bx_ptr; outA := input_outA; outB := input_outB; use_radius := input_use_radius; iterations := input_iterations; cache := input_cache)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L342) · [cute_c2.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L358)


<a id="method-capi_b2f7e81014b74b83"></a>
## `c2Hmax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE float c2Hmax ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Hmax(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L476)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6cde31c783ab631"></a>
## `c2Hmin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE float c2Hmin ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Hmin(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e522ed6e3d77237"></a>
## `c2Hull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `verts` | `c2v *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2Hull ( c2v * verts , int count )
```

Computes 2D convex hull. Will not do anything if less than two verts supplied. If more than C2_MAX_POLYGON_VERTS are supplied extras are ignored.

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Hull(verts := input_verts; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L415) · [cute_c2.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L417)


<a id="method-capi_eadfeede3e68a243"></a>
## `c2Inflate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `shape` | `void *` | Parameter of the source C declaration. |
| `type` | `C2_TYPE` | Parameter of the source C declaration. |
| `skin_factor` | `float` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2Inflate ( void * shape , C2_TYPE type , float skin_factor )
```

Inflating a shape.

This is useful to numerically grow or shrink a polytope. For example, when calling
a time of impact function it can be good to use a slightly smaller shape. Then, once
both shapes are moved to the time of impact a collision manifold can be made from the
slightly larger (and now overlapping) shapes.

IMPORTANT NOTE
Inflating a shape with sharp corners can cause those corners to move dramatically.
Deflating a shape can avoid this problem, but deflating a very small shape can invert
the planes and result in something that is no longer convex. Make sure to pick an
appropriately small skin factor, for example 1.0e-6f.

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Inflate(shape := input_shape; type := input_type; skin_factor := input_skin_factor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L401) · [cute_c2.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L413)


<a id="method-capi_b021649bf645ab0c"></a>
## `c2Intersect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |
| `da` | `float` | Parameter of the source C declaration. |
| `db` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Intersect ( c2v a , c2v b , float da , float db )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Intersect(a := input_a; b := input_b; da := input_da; db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L519)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ba1c9535dcd7c18"></a>
## `c2Len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE float c2Len ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Len(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L477)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49359d19b3e9c8d1"></a>
## `c2Lerp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |
| `t` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Lerp ( c2v a , c2v b , float t )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Lerp(a := input_a; b := input_b; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L481)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0905d734027bce8c"></a>
## `c2MakePoly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `c2Poly *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2MakePoly ( c2Poly * p )
```

runs c2Hull and c2Norms, assumes p->verts and p->count are both set to valid values

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MakePoly(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L420) · [cute_c2.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L421)


<a id="method-capi_870fb96f32e3cd08"></a>
## `c2Maxv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Maxv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Maxv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L472)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cdc81af6b117d57a"></a>
## `c2Minv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Minv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Minv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0e6e39224bd9ad0"></a>
## `c2Mulmm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2m` | Parameter of the source C declaration. |
| `b` | `c2m` | Parameter of the source C declaration. |

```c
C2_INLINE c2m c2Mulmm ( c2m a , c2m b )
```

**Native result:** `C2_INLINE c2m`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulmm(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17a42b77ed2e75aa"></a>
## `c2MulmmT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2m` | Parameter of the source C declaration. |
| `b` | `c2m` | Parameter of the source C declaration. |

```c
C2_INLINE c2m c2MulmmT ( c2m a , c2m b )
```

**Native result:** `C2_INLINE c2m`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulmmT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L503)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_306c0ae98c8c896a"></a>
## `c2Mulmv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2m` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Mulmv ( c2m a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulmv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc3917f65799ab84"></a>
## `c2MulmvT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2m` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2MulmvT ( c2m a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulmvT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L501)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3bea752901c588eb"></a>
## `c2Mulrr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2r` | Parameter of the source C declaration. |
| `b` | `c2r` | Parameter of the source C declaration. |

```c
C2_INLINE c2r c2Mulrr ( c2r a , c2r b )
```

**Native result:** `C2_INLINE c2r`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulrr(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_641d7d6099c28a85"></a>
## `c2MulrrT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2r` | Parameter of the source C declaration. |
| `b` | `c2r` | Parameter of the source C declaration. |

```c
C2_INLINE c2r c2MulrrT ( c2r a , c2r b )
```

**Native result:** `C2_INLINE c2r`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulrrT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L498)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_316a29dcf84e3ee7"></a>
## `c2Mulrv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2r` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Mulrv ( c2r a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulrv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L495)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3eaeb4232e4f10c3"></a>
## `c2MulrvT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2r` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2MulrvT ( c2r a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulrvT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L496)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_131a5aea0bf81ac8"></a>
## `c2Mulvs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Mulvs ( c2v a , float b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulvs(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L465)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ea98f9859ae4f14"></a>
## `c2Mulvv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Mulvv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulvv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f865084132de49d5"></a>
## `c2Mulxh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2x` | Parameter of the source C declaration. |
| `b` | `c2h` | Parameter of the source C declaration. |

```c
C2_INLINE c2h c2Mulxh ( c2x a , c2h b )
```

**Native result:** `C2_INLINE c2h`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulxh(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26270bc9116224df"></a>
## `c2MulxhT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2x` | Parameter of the source C declaration. |
| `b` | `c2h` | Parameter of the source C declaration. |

```c
C2_INLINE c2h c2MulxhT ( c2x a , c2h b )
```

**Native result:** `C2_INLINE c2h`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulxhT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L518)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be6ea5534d175035"></a>
## `c2Mulxv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2x` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Mulxv ( c2x a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulxv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L507)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd7217af35070468"></a>
## `c2MulxvT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2x` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2MulxvT ( c2x a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulxvT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3fdfcd919f841f5"></a>
## `c2Mulxx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2x` | Parameter of the source C declaration. |
| `b` | `c2x` | Parameter of the source C declaration. |

```c
C2_INLINE c2x c2Mulxx ( c2x a , c2x b )
```

**Native result:** `C2_INLINE c2x`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Mulxx(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b04858576c94dd6"></a>
## `c2MulxxT`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2x` | Parameter of the source C declaration. |
| `b` | `c2x` | Parameter of the source C declaration. |

```c
C2_INLINE c2x c2MulxxT ( c2x a , c2x b )
```

**Native result:** `C2_INLINE c2x`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2MulxxT(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3e4b43f5bf1ba24"></a>
## `c2Neg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Neg ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Neg(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L480)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1179e64d6de84967"></a>
## `c2Norm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Norm ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Norm(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L478)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3cca7066ae2f56b0"></a>
## `c2Norms`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `verts` | `c2v *` | Parameter of the source C declaration. |
| `norms` | `c2v *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2Norms ( c2v * verts , c2v * norms , int count )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Norms(verts := input_verts; norms := input_norms; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L418)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d00b18f9f17d0a9"></a>
## `c2Origin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `c2h` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Origin ( c2h h )
```

halfspace ops

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Origin(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L513) · [cute_c2.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L514)


<a id="method-capi_a050842712e1f701"></a>
## `c2Parallel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |
| `kTol` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE int c2Parallel ( c2v a , c2v b , float kTol )
```

**Native result:** `C2_INLINE int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Parallel(a := input_a; b := input_b; kTol := input_kTol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L482)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3a0c33938ca43e7"></a>
## `c2PolytoPoly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `const c2Poly *` | Parameter of the source C declaration. |
| `ax` | `const c2x *` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2PolytoPoly ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2PolytoPoly(A := input_A; ax := input_ax; B := input_B; bx := input_bx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a31968e15b3df06d"></a>
## `c2PolytoPolyManifold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `const c2Poly *` | Parameter of the source C declaration. |
| `ax` | `const c2x *` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx` | `const c2x *` | Parameter of the source C declaration. |
| `m` | `c2Manifold *` | Parameter of the source C declaration. |

```c
CUTE_C2_API void c2PolytoPolyManifold ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

Please see Dirk Gregorius's 2013 GDC lecture on the Separating Axis Theorem for a full-algorithm overview. The short description is: Test A against faces of B, test B against faces of A Define the reference and incident shapes (denoted by r and i respectively) Define the reference face as the axis of minimum penetration Find the incident face, which is most anti-normal face Clip incident face to reference face side planes Keep all points behind the reference face

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2PolytoPolyManifold(A := input_A; ax := input_ax; B := input_B; bx := input_bx; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:2187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L2187) · [cute_c2.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L320)


<a id="method-capi_6ae29fa33ad71b6d"></a>
## `c2Project`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `c2h` | Parameter of the source C declaration. |
| `p` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Project ( c2h h , c2v p )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Project(h := input_h; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L516)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47d8caef8e09a0e3"></a>
## `c2RaytoAABB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Parameter of the source C declaration. |
| `B` | `c2AABB` | Parameter of the source C declaration. |
| `out` | `c2Raycast *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2RaytoAABB ( c2Ray A , c2AABB B , c2Raycast * out )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RaytoAABB(A := input_A; B := input_B; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22e87aaee1258a76"></a>
## `c2RaytoCapsule`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Parameter of the source C declaration. |
| `B` | `c2Capsule` | Parameter of the source C declaration. |
| `out` | `c2Raycast *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2RaytoCapsule ( c2Ray A , c2Capsule B , c2Raycast * out )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RaytoCapsule(A := input_A; B := input_B; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e06e5206151a291"></a>
## `c2RaytoCircle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Parameter of the source C declaration. |
| `B` | `c2Circle` | Parameter of the source C declaration. |
| `out` | `c2Raycast *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2RaytoCircle ( c2Ray A , c2Circle B , c2Raycast * out )
```

ray operations output is placed into the c2Raycast struct, which represents the hit location of the ray. the out param contains no meaningful information if these funcs return 0

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RaytoCircle(A := input_A; B := input_B; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L297) · [cute_c2.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L301)


<a id="method-capi_734348796b887bfd"></a>
## `c2RaytoPoly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Parameter of the source C declaration. |
| `B` | `const c2Poly *` | Parameter of the source C declaration. |
| `bx_ptr` | `const c2x *` | Parameter of the source C declaration. |
| `out` | `c2Raycast *` | Parameter of the source C declaration. |

```c
CUTE_C2_API int c2RaytoPoly ( c2Ray A , const c2Poly * B , const c2x * bx_ptr , c2Raycast * out )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RaytoPoly(A := input_A; B := input_B; bx_ptr := input_bx_ptr; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L304)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8d948d0d4b2b826"></a>
## `c2Rot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `radians` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2r c2Rot ( float radians )
```

rotation ops

**Native result:** `C2_INLINE c2r`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Rot(radians := input_radians)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L490) · [cute_c2.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L491)


<a id="method-capi_63e02f002374c80d"></a>
## `c2RotIdentity`

### Arguments

No arguments.

```c
C2_INLINE c2r c2RotIdentity ( void )
```

**Native result:** `C2_INLINE c2r`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RotIdentity()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cute_c2.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L492)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7e47d1318d6199b"></a>
## `c2RotX`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `c2r` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2RotX ( c2r r )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RotX(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ffd0c710f631085c"></a>
## `c2RotY`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `c2r` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2RotY ( c2r r )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2RotY(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L494)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_521b2a5c55901219"></a>
## `c2SafeNorm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2SafeNorm ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2SafeNorm(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L479)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_208a01a5937e2dae"></a>
## `c2SinCos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `radians` | `float` | Parameter of the source C declaration. |
| `s` | `float *` | Parameter of the source C declaration. |
| `c` | `float *` | Parameter of the source C declaration. |

```c
C2_INLINE void c2SinCos ( float radians , float * s , float * c )
```

**Native result:** `C2_INLINE void`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2SinCos(radians := input_radians; s := input_s; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L447)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca6aa26a754ed7ef"></a>
## `c2Skew`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Skew ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Skew(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L468)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b4562bc06015fea"></a>
## `c2Sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `c2v` | Parameter of the source C declaration. |
| `b` | `c2v` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2Sub ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Sub(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L463)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4702357cd5335eb2"></a>
## `c2TOI`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `const void *` | Parameter of the source C declaration. |
| `typeA` | `C2_TYPE` | Parameter of the source C declaration. |
| `ax_ptr` | `const c2x *` | Parameter of the source C declaration. |
| `vA` | `c2v` | Parameter of the source C declaration. |
| `B` | `const void *` | Parameter of the source C declaration. |
| `typeB` | `C2_TYPE` | Parameter of the source C declaration. |
| `bx_ptr` | `const c2x *` | Parameter of the source C declaration. |
| `vB` | `c2v` | Parameter of the source C declaration. |
| `use_radius` | `int` | Parameter of the source C declaration. |

```c
CUTE_C2_API c2TOIResult c2TOI ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , c2v vA , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v vB , int use_radius )
```

This is an advanced function, intended to be used by people who know what they're doing.

Computes the time of impact from shape A and shape B. The velocity of each shape is provided
by vA and vB respectively. The shapes are *not* allowed to rotate over time. The velocity is
assumed to represent the change in motion from time 0 to time 1, and so the return value will
be a number from 0 to 1. To move each shape to the colliding configuration, multiply vA and vB
each by the return value. ax_ptr and bx_ptr are optional parameters to transforms for each shape,
and are typically used for polygon shapes to transform from model to world space. Set these to
NULL to represent identity transforms. iterations is an optional parameter. use_radius
will apply radii for capsules and circles (if set to false, spheres are treated as points and
capsules are treated as line segments i.e. rays).

IMPORTANT NOTE:
The c2TOI function can be used to implement a "swept character controller", but it can be
difficult to do so. Say we compute a time of impact with `c2TOI` and move the shapes to the
time of impact, and adjust the velocity by zeroing out the velocity along the surface normal.
If we then call `c2TOI` again, it will fail since the shapes will be considered to start in
a colliding configuration. There are many styles of tricks to get around this problem, and
all of them involve giving the next call to `c2TOI` some breathing room. It is recommended
to use some variation of the following algorithm:

1. Call c2TOI.
2. Move the shapes to the TOI.
3. Slightly inflate the size of one, or both, of the shapes so they will be intersecting.
The purpose is to make the shapes numerically intersecting, but not visually intersecting.
Another option is to call c2TOI with slightly deflated shapes.
See the function `c2Inflate` for some more details.
4. Compute the collision manifold between the inflated shapes (for example, use c2PolytoPolyManifold).
5. Gently push the shapes apart. This will give the next call to c2TOI some breathing room.

**Native result:** `c2TOIResult`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2TOI(A := input_A; typeA := input_typeA; ax_ptr := input_ax_ptr; vA := input_vA; B := input_B; typeB := input_typeB; bx_ptr := input_bx_ptr; vB := input_vB; use_radius := input_use_radius)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L370) · [cute_c2.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L399)


<a id="method-capi_a57e3a1f847aca53"></a>
## `c2Transform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `c2v` | Parameter of the source C declaration. |
| `radians` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2x c2Transform ( c2v p , float radians )
```

**Native result:** `C2_INLINE c2x`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2Transform(p := input_p; radians := input_radians)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L511)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c53f564f8928f7a7"></a>
## `c2V`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |

```c
C2_INLINE c2v c2V ( float x , float y )
```

The rest of the functions in the header-only portion are all for internal use and use the author's personal naming conventions. It is recommended to use one's own math library instead of the one embedded here in cute_c2, but for those curious or interested in trying it out here's the details:

The Mul functions are used to perform multiplication. x stands for transform,
v stands for vector, s stands for scalar, r stands for rotation, h stands for
halfspace and T stands for transpose.For example c2MulxvT stands for "multiply
a transform with a vector, and transpose the transform".

vector ops

**Native result:** `C2_INLINE c2v`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2V(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_c2.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L450) · [cute_c2.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L461)


<a id="method-capi_114e3c20083ecd0c"></a>
## `c2xIdentity`

### Arguments

No arguments.

```c
C2_INLINE c2x c2xIdentity ( void )
```

transform ops

**Native result:** `C2_INLINE c2x`.

**Call shape:**

```lm2
geo\collision\cute_c2\c2xIdentity()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cute_c2.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L505) · [cute_c2.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L506)
