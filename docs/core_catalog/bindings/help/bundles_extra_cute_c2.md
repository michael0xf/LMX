# bundles_extra:cute_c2 — method reference

Pinned source version: `1.10`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `c2CircletoCircle`

Two discs of radius 1 have centres at (0, 0) and (1, 0). Test for overlap.

```lm2
OverlappingDiscs:
    geo\collision\cute_c2\c2Circle: first
    geo\collision\cute_c2\c2Circle: second
    return: int
    run:
        return: geo\collision\cute_c2\c2CircletoCircle(first second)
```

The centres are one unit apart and the radii sum to two. The result 1 confirms overlap.

[`c2CircletoCircle`](#method-capi_c7c06695b6a0cf60)

## Practical examples

- [Find the penetration depth of two circles](#scenario-more_systems_circle_contact)

## Function examples

[`c2CircletoCapsule`](#worked-capi_c819d89ca70b8a41) · [`c2Dot`](#worked-capi_88ea02d6ebf2df28) · [`c2Project`](#worked-capi_6ae29fa33ad71b6d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_1f7619bffab42ace"></a>
## `c2AABBtoAABB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2AABB` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2AABB` | Second collision shape or ray-test target, in the representation selected by its shape type. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2AABBtoAABB ( c2AABB A , c2AABB B )
```

**Native result:** `int`.

**Call shape [`c2AABBtoAABB`](../geo.lm2#L43):**

```lm2
geo\collision\cute_c2\c2AABBtoAABB(input_A input_B)
```

**Implementation in header:** [cute_c2.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1376) · [LMX adapter: geo.lm2:35](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-35)

Source: [cute_c2.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-289) · [LMX adapter: geo.lm2:35](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f7c8f917aa244f58"></a>
## `c2AABBtoAABBManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2AABB` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2AABB` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2AABBtoAABBManifold ( c2AABB A , c2AABB B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2AABBtoAABBManifold`](../geo.lm2#L441):**

```lm2
geo\collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
```

**Implementation in header:** [cute_c2.h:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1784) · [LMX adapter: geo.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-432)

Source: [cute_c2.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-314) · [LMX adapter: geo.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-432)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_caac0f126563c0df"></a>
## `c2AABBtoCapsule`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2AABB` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2AABBtoCapsule ( c2AABB A , c2Capsule B )
```

**Native result:** `int`.

**Call shape [`c2AABBtoCapsule`](../geo.lm2#L454):**

```lm2
geo\collision\cute_c2\c2AABBtoCapsule(input_A input_B)
```

**Implementation in header:** [cute_c2.h:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1429) · [LMX adapter: geo.lm2:446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-446)

Source: [cute_c2.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-290) · [LMX adapter: geo.lm2:446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-446)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2164ef3867deaa90"></a>
## `c2AABBtoCapsuleManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2AABB` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2AABBtoCapsuleManifold ( c2AABB A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2AABBtoCapsuleManifold`](../geo.lm2#L468):**

```lm2
geo\collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
```

**Implementation in header:** [cute_c2.h:1841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1841) · [LMX adapter: geo.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-459)

Source: [cute_c2.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-315) · [LMX adapter: geo.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-459)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e19f2804269d45a0"></a>
## `c2AABBtoPoly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2AABB` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2AABBtoPoly ( c2AABB A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape [`c2AABBtoPoly`](../geo.lm2#L485):**

```lm2
geo\collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
```

**Implementation in header:** [cute_c2.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1447) · [LMX adapter: geo.lm2:473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-473)

Source: [cute_c2.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-293) · [LMX adapter: geo.lm2:473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-473)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_05fcbf54452de098"></a>
## `c2AABBtoPolyManifold`

Forms a c2Poly and uses c2PolytoPolyManifold

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2AABB` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2AABBtoPolyManifold ( c2AABB A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2AABBtoPolyManifold`](../geo.lm2#L504):**

```lm2
geo\collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
```

**Implementation in header:** [cute_c2.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1932) · [LMX adapter: geo.lm2:490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-490)

Source: [cute_c2.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1931) · [LMX adapter: geo.lm2:490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-490) · [cute_c2.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-318) · [LMX adapter: geo.lm2:490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-490)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b9a7de0b6dac141a"></a>
## `c2Absv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Absv ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Absv`](../geo.lm2#L263):**

```lm2
geo\collision\cute_c2\c2Absv(input_a)
```

**Implementation in header:** [cute_c2.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-474) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

Source: [cute_c2.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-474) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ca799efe0a30c69f"></a>
## `c2Add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Add ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Add`](../geo.lm2#L331):**

```lm2
geo\collision\cute_c2\c2Add(input_a input_b)
```

**Implementation in header:** [cute_c2.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-462) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

Source: [cute_c2.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-462) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1b7869f7eba89ded"></a>
## `c2BBVerts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@c2v` | Destination for the four corner vertices of the axis-aligned box. † |
| `bb` | `@c2AABB` | Axis-aligned box defined by its minimum and maximum corner coordinates. † |

```c
C2_INLINE void c2BBVerts ( c2v * out , c2AABB * bb )
```

**Native result:** `C2_INLINE void`.

**Call shape [`c2BBVerts`](../geo.lm2#L1084):**

```lm2
geo\collision\cute_c2\c2BBVerts(input_out input_bb)
```

**Implementation in header:** [cute_c2.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-521) · [LMX adapter: geo.lm2:1078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1078)

Source: [cute_c2.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-521) · [LMX adapter: geo.lm2:1078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1078)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_be2125befcecddff"></a>
## `c2CCW90`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2CCW90 ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2CCW90`](../geo.lm2#L268):**

```lm2
geo\collision\cute_c2\c2CCW90(input_a)
```

**Implementation in header:** [cute_c2.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-469) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

Source: [cute_c2.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-469) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_52b77997513b0e97"></a>
## `c2CapsuletoCapsule`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CapsuletoCapsule ( c2Capsule A , c2Capsule B )
```

**Native result:** `int`.

**Call shape [`c2CapsuletoCapsule`](../geo.lm2#L66):**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
```

**Implementation in header:** [cute_c2.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1435) · [LMX adapter: geo.lm2:58](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-58)

Source: [cute_c2.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-291) · [LMX adapter: geo.lm2:58](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-58)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_576e713c2fcbef54"></a>
## `c2CapsuletoCapsuleManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2CapsuletoCapsuleManifold ( c2Capsule A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2CapsuletoCapsuleManifold`](../geo.lm2#L518):**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
```

**Implementation in header:** [cute_c2.h:1852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1852) · [LMX adapter: geo.lm2:509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-509)

Source: [cute_c2.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-316) · [LMX adapter: geo.lm2:509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-509)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1b96a912e50f5a2c"></a>
## `c2CapsuletoPoly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CapsuletoPoly ( c2Capsule A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape [`c2CapsuletoPoly`](../geo.lm2#L535):**

```lm2
geo\collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
```

**Implementation in header:** [cute_c2.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1453) · [LMX adapter: geo.lm2:523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-523)

Source: [cute_c2.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-294) · [LMX adapter: geo.lm2:523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-523)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e243a2dbb850e17d"></a>
## `c2CapsuletoPolyManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Capsule` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2CapsuletoPolyManifold ( c2Capsule A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2CapsuletoPolyManifold`](../geo.lm2#L553):**

```lm2
geo\collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
```

**Implementation in header:** [cute_c2.h:2052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2052) · [LMX adapter: geo.lm2:540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-540)

Source: [cute_c2.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-319) · [LMX adapter: geo.lm2:540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-540)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_055bc5d59d206cf4"></a>
## `c2CastRay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Ray containing origin, direction and maximum travel parameter. † |
| `B` | `const: @` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional model-to-world transform for polygon B; ignored for boxes, circles and capsules, with null selecting the identity. † |
| `typeB` | `C2_TYPE` | Shape-kind tag identifying how the B pointer is interpreted. † |
| `out` | `@c2Raycast` | Receives ray-hit distance parameter and the unit surface normal at impact. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CastRay ( c2Ray A , const void * B , const c2x * bx , C2_TYPE typeB , c2Raycast * out )
```

**Native result:** `int`.

**Call shape [`c2CastRay`](../geo.lm2#L723):**

```lm2
geo\collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
```

**Implementation in header:** [cute_c2.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-637) · [LMX adapter: geo.lm2:709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-709)

Source: [cute_c2.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-429) · [LMX adapter: geo.lm2:709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-709)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1894ad112fcaaf21"></a>
## `c2CircletoAABB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2AABB` | Second collision shape or ray-test target, in the representation selected by its shape type. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CircletoAABB ( c2Circle A , c2AABB B )
```

**Native result:** `int`.

**Call shape [`c2CircletoAABB`](../geo.lm2#L566):**

```lm2
geo\collision\cute_c2\c2CircletoAABB(input_A input_B)
```

**Implementation in header:** [cute_c2.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1367) · [LMX adapter: geo.lm2:558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-558)

Source: [cute_c2.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-287) · [LMX adapter: geo.lm2:558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-558)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_be428887cfa981cd"></a>
## `c2CircletoAABBManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2AABB` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2CircletoAABBManifold ( c2Circle A , c2AABB B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2CircletoAABBManifold`](../geo.lm2#L580):**

```lm2
geo\collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
```

**Implementation in header:** [cute_c2.h:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1708) · [LMX adapter: geo.lm2:571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-571)

Source: [cute_c2.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-312) · [LMX adapter: geo.lm2:571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-571)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c819d89ca70b8a41"></a>
## `c2CircletoCapsule`

See: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CircletoCapsule ( c2Circle A , c2Capsule B )
```

**Native result:** `int`.

**Call shape [`c2CircletoCapsule`](../geo.lm2#L594):**

```lm2
geo\collision\cute_c2\c2CircletoCapsule(input_A input_B)
```

<a id="worked-capi_c819d89ca70b8a41"></a>
**LMX example · `c2CircletoCapsule`**

Compare the result of `c2CircletoCapsule` with a reference value `expected` of the same type.

```lm2
int: observed := geo\collision\cute_c2\c2CircletoCapsule(A B)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [cute_c2.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1402) · [LMX adapter: geo.lm2:585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-585)

Source: [cute_c2.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1401) · [LMX adapter: geo.lm2:585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-585) · [cute_c2.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-288) · [LMX adapter: geo.lm2:585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-585)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9906dc148100cb9c"></a>
## `c2CircletoCapsuleManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2CircletoCapsuleManifold ( c2Circle A , c2Capsule B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2CircletoCapsuleManifold`](../geo.lm2#L608):**

```lm2
geo\collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
```

**Implementation in header:** [cute_c2.h:1765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1765) · [LMX adapter: geo.lm2:599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-599)

Source: [cute_c2.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-313) · [LMX adapter: geo.lm2:599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-599)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c7c06695b6a0cf60"></a>
## `c2CircletoCircle`

boolean collision detection these versions are faster than the manifold versions, but only give a YES/NO result

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Circle` | Second collision shape or ray-test target, in the representation selected by its shape type. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CircletoCircle ( c2Circle A , c2Circle B )
```

**Native result:** `int`.

**Call shape [`c2CircletoCircle`](../geo.lm2#L90):**

```lm2
geo\collision\cute_c2\c2CircletoCircle(input_A input_B)
```

**Implementation in header:** [cute_c2.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1358) · [LMX adapter: geo.lm2:81](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-81)

Source: [cute_c2.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-284) · [LMX adapter: geo.lm2:81](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-81) · [cute_c2.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-286) · [LMX adapter: geo.lm2:81](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_circle_contact"></a>
**Find the penetration depth of two circles**

Place two unit circles 1.5 units apart. Test overlap and obtain a contact: its normal gives the separation direction and its depth measures penetration.

```lm3
include: "../bindings/geo.lm2"
include: "../bindings/standard.lm2"

MoreSystemsCircleContact:
    return: int
    run:
        geo\collision\cute_c2\c2Circle: a
        geo\collision\cute_c2\c2Circle: b
        geo\collision\cute_c2\c2Manifold: contact
        a\p\x := 0
        a\p\y := 0
        a\r := 1
        b\p\x := 1.5
        b\p\y := 0
        b\r := 1
        Standard\assert(geo\collision\cute_c2\c2CircletoCircle(a b))
        geo\collision\cute_c2\c2CircletoCircleManifold(a b @contact)
        Standard\assert(contact\count = 1 && contact\depths[0] > 0.49999 && contact\depths[0] < 0.50001)
        Standard\assert(contact\n\x > 0.99999 && contact\n\x < 1.00001 && contact\n\y = 0)
        b\p\x := 3
        Standard\assert(geo\collision\cute_c2\c2CircletoCircle(a b) = 0)
        Standard\puts("circle penetration = 0.5; moved circles are disjoint")
        return: 0
```

The penetration depth is 0.5. Moving the second centre to (3, 0) makes the circles disjoint.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.lm3&lang=en&ref=main#line-1)


<a id="method-capi_61ba49f01970b4b9"></a>
## `c2CircletoCircleManifold`

manifold generation These functions are (generally) slower than the boolean versions, but will compute one or two points that represent the plane of contact. This information is usually needed to resolve and prevent shapes from colliding. If no collision occured the count member of the manifold struct is set to 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `c2Circle` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2CircletoCircleManifold ( c2Circle A , c2Circle B , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2CircletoCircleManifold`](../geo.lm2#L625):**

```lm2
geo\collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
```

**Implementation in header:** [cute_c2.h:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1691) · [LMX adapter: geo.lm2:613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-613)

Source: [cute_c2.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-306) · [LMX adapter: geo.lm2:613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-613) · [cute_c2.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-311) · [LMX adapter: geo.lm2:613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-613)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7919335e68a0564b"></a>
## `c2CircletoPoly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2CircletoPoly ( c2Circle A , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape [`c2CircletoPoly`](../geo.lm2#L642):**

```lm2
geo\collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
```

**Implementation in header:** [cute_c2.h:1441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1441) · [LMX adapter: geo.lm2:630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-630)

Source: [cute_c2.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-292) · [LMX adapter: geo.lm2:630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-630)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4448a7849196aca6"></a>
## `c2CircletoPolyManifold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Circle` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2CircletoPolyManifold ( c2Circle A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2CircletoPolyManifold`](../geo.lm2#L660):**

```lm2
geo\collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
```

**Implementation in header:** [cute_c2.h:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1879) · [LMX adapter: geo.lm2:647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-647)

Source: [cute_c2.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-317) · [LMX adapter: geo.lm2:647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-647)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bbeb0aef16e7b22b"></a>
## `c2Clampv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Vector whose coordinates are clamped independently. † |
| `lo` | `c2v` | Per-coordinate lower bounds of the permitted vector range. † |
| `hi` | `c2v` | Per-coordinate upper bounds of the permitted vector range. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Clampv ( c2v a , c2v lo , c2v hi )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Clampv`](../geo.lm2#L301):**

```lm2
geo\collision\cute_c2\c2Clampv(input_a input_lo input_hi)
```

**Implementation in header:** [cute_c2.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-473) · [LMX adapter: geo.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-292)

Source: [cute_c2.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-473) · [LMX adapter: geo.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-292)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4d9fc477aaf8834d"></a>
## `c2Collide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `const: @` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `ax` | `const: @c2x` | Optional model-to-world transform for polygon A; ignored for boxes, circles and capsules, with null selecting the identity. † |
| `typeA` | `C2_TYPE` | Shape-kind tag identifying how the A pointer is interpreted. † |
| `B` | `const: @` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional model-to-world transform for polygon B; ignored for boxes, circles and capsules, with null selecting the identity. † |
| `typeB` | `C2_TYPE` | Shape-kind tag identifying how the B pointer is interpreted. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2Collide ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2Collide`](../geo.lm2#L1005):**

```lm2
geo\collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
```

**Implementation in header:** [cute_c2.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-589) · [LMX adapter: geo.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-986)

Source: [cute_c2.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-428) · [LMX adapter: geo.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-986)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2a2e753ef9aa55f9"></a>
## `c2Collided`

Generic collision detection routines, useful for games that want to use some poly- morphism to write more generic-styled code. Internally calls various above functions. For AABBs/Circles/Capsules ax and bx are ignored. For polys ax and bx can define model to world transformations (for polys only), or be NULL for identity transforms.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `const: @` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `ax` | `const: @c2x` | Optional model-to-world transform for polygon A; ignored for boxes, circles and capsules, with null selecting the identity. † |
| `typeA` | `C2_TYPE` | Shape-kind tag identifying how the A pointer is interpreted. † |
| `B` | `const: @` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional model-to-world transform for polygon B; ignored for boxes, circles and capsules, with null selecting the identity. † |
| `typeB` | `C2_TYPE` | Shape-kind tag identifying how the B pointer is interpreted. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2Collided ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB )
```

**Native result:** `int`.

**Call shape [`c2Collided`](../geo.lm2#L1032):**

```lm2
geo\collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
```

**Implementation in header:** [cute_c2.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-536) · [LMX adapter: geo.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1010)

Source: [cute_c2.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-423) · [LMX adapter: geo.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1010) · [cute_c2.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-427) · [LMX adapter: geo.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1010)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ac7997858a16472"></a>
## `c2Det2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `float`.

```c
C2_INLINE float c2Det2 ( c2v a , c2v b )
```

**Native result:** `C2_INLINE float`.

**Call shape [`c2Det2`](../geo.lm2#L366):**

```lm2
geo\collision\cute_c2\c2Det2(input_a input_b)
```

**Implementation in header:** [cute_c2.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-470) · [LMX adapter: geo.lm2:359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-359)

Source: [cute_c2.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-470) · [LMX adapter: geo.lm2:359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-359)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_12ddcb4e56d43fc9"></a>
## `c2Dist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `c2h` | Half-space boundary described by its normal and signed offset from the origin. † |
| `p` | `c2v` | Point whose signed distance or projection onto the boundary is calculated. † |

**LMX result type:** `float`.

```c
C2_INLINE float c2Dist ( c2h h , c2v p )
```

**Native result:** `C2_INLINE float`.

**Call shape [`c2Dist`](../geo.lm2#L764):**

```lm2
geo\collision\cute_c2\c2Dist(input_h input_p)
```

**Implementation in header:** [cute_c2.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-515) · [LMX adapter: geo.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-757)

Source: [cute_c2.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-515) · [LMX adapter: geo.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-757)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c81faf46273d02a5"></a>
## `c2Div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector to divide or multiply by the scalar. † |
| `b` | `float` | Scalar divisor applied to both vector coordinates. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Div ( c2v a , float b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Div`](../geo.lm2#L857):**

```lm2
geo\collision\cute_c2\c2Div(input_a input_b)
```

**Implementation in header:** [cute_c2.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-467) · [LMX adapter: geo.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-850)

Source: [cute_c2.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-467) · [LMX adapter: geo.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-850)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_88ea02d6ebf2df28"></a>
## `c2Dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `float`.

```c
C2_INLINE float c2Dot ( c2v a , c2v b )
```

**Native result:** `C2_INLINE float`.

**Call shape [`c2Dot`](../geo.lm2#L372):**

```lm2
geo\collision\cute_c2\c2Dot(input_a input_b)
```

<a id="worked-capi_88ea02d6ebf2df28"></a>
**LMX example · `c2Dot`**

Measure how far the result of `c2Dot` lies from `reference`.

```lm2
float: observed := geo\collision\cute_c2\c2Dot(a b)
float: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [cute_c2.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-464) · [LMX adapter: geo.lm2:359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-359)

Source: [cute_c2.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-464) · [LMX adapter: geo.lm2:359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-359)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ceb1872dc84d7b0"></a>
## `c2GJK`

This is an advanced function, intended to be used by people who know what they're doing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `const: @` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `typeA` | `C2_TYPE` | Shape-kind tag identifying how the A pointer is interpreted. † |
| `ax_ptr` | `const: @c2x` | Optional rotation and translation mapping shape A's local coordinates into the common collision space. † |
| `B` | `const: @` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `typeB` | `C2_TYPE` | Shape-kind tag identifying how the B pointer is interpreted. † |
| `bx_ptr` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `outA` | `@c2v` | Optional destination for the closest point on shape A. † |
| `outB` | `@c2v` | Optional destination for the closest point on shape B. † |
| `use_radius` | `int` | Nonzero includes the rounded radius of circles and capsules in the distance or impact calculation. † |
| `iterations` | `@int` | Optional destination for the number of GJK iterations performed. † |
| `cache` | `@c2GJKCache` | In/out simplex cache retaining support-point indices and metrics for repeated distance queries. † |

**LMX result type:** `float`.

```c
CUTE_C2_API float c2GJK ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v * outA , c2v * outB , int use_radius , int * iterations , c2GJKCache * cache )
```

**Native result:** `float`.

**Call shape [`c2GJK`](../geo.lm2#L981):**

```lm2
geo\collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [cute_c2.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-901) · [LMX adapter: geo.lm2:950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-950)

Source: [cute_c2.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-342) · [LMX adapter: geo.lm2:950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-950) · [cute_c2.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-358) · [LMX adapter: geo.lm2:950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-950)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2f7e81014b74b83"></a>
## `c2Hmax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `float`.

```c
C2_INLINE float c2Hmax ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Call shape [`c2Hmax`](../geo.lm2#L310):**

```lm2
geo\collision\cute_c2\c2Hmax(input_a)
```

**Implementation in header:** [cute_c2.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-476) · [LMX adapter: geo.lm2:305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-305)

Source: [cute_c2.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-476) · [LMX adapter: geo.lm2:305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-305)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c6cde31c783ab631"></a>
## `c2Hmin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `float`.

```c
C2_INLINE float c2Hmin ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Call shape [`c2Hmin`](../geo.lm2#L315):**

```lm2
geo\collision\cute_c2\c2Hmin(input_a)
```

**Implementation in header:** [cute_c2.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-475) · [LMX adapter: geo.lm2:305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-305)

Source: [cute_c2.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-475) · [LMX adapter: geo.lm2:305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-305)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3e522ed6e3d77237"></a>
## `c2Hull`

Computes 2D convex hull. Will not do anything if less than two verts supplied. If more than C2_MAX_POLYGON_VERTS are supplied extras are ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `verts` | `@c2v` | In/out vertex array rearranged to contain the convex hull. † |
| `count` | `int` | Number of vertices supplied in the polygon array. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2Hull ( c2v * verts , int count )
```

**Native result:** `int`.

**Call shape [`c2Hull`](../geo.lm2#L1073):**

```lm2
geo\collision\cute_c2\c2Hull(input_verts input_count)
```

**Implementation in header:** [cute_c2.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1195) · [LMX adapter: geo.lm2:1064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1064)

Source: [cute_c2.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-415) · [LMX adapter: geo.lm2:1064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1064) · [cute_c2.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-417) · [LMX adapter: geo.lm2:1064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1064)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_eadfeede3e68a243"></a>
## `c2Inflate`

Inflating a shape.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@` | Mutable collision shape to enlarge or shrink. † |
| `type` | `C2_TYPE` | Shape-kind tag selecting the appropriate inflation procedure. † |
| `skin_factor` | `float` | Signed distance added to the shape's radius or supporting boundaries. † |

```c
CUTE_C2_API void c2Inflate ( void * shape , C2_TYPE type , float skin_factor )
```

**Native result:** `void`.

**Call shape [`c2Inflate`](../geo.lm2#L1059):**

```lm2
geo\collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
```

<details>
<summary>Details from the library documentation</summary>

This is useful to numerically grow or shrink a polytope. For example, when calling
a time of impact function it can be good to use a slightly smaller shape. Then, once
both shapes are moved to the time of impact a collision manifold can be made from the
slightly larger (and now overlapping) shapes.

IMPORTANT NOTE
Inflating a shape with sharp corners can cause those corners to move dramatically.
Deflating a shape can avoid this problem, but deflating a very small shape can invert
the planes and result in something that is no longer convex. Make sure to pick an
appropriately small skin factor, for example 1.0e-6f.

</details>

**Implementation in header:** [cute_c2.h:1326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1326) · [LMX adapter: geo.lm2:1050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1050)

Source: [cute_c2.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-401) · [LMX adapter: geo.lm2:1050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1050) · [cute_c2.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-413) · [LMX adapter: geo.lm2:1050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1050)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b021649bf645ab0c"></a>
## `c2Intersect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | One endpoint of the segment intersecting the clipping boundary. † |
| `b` | `c2v` | One endpoint of the segment intersecting the clipping boundary. † |
| `da` | `float` | Signed boundary distance of endpoint a. † |
| `db` | `float` | Signed boundary distance of endpoint b. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Intersect ( c2v a , c2v b , float da , float db )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Intersect`](../geo.lm2#L845):**

```lm2
geo\collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
```

**Implementation in header:** [cute_c2.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-519) · [LMX adapter: geo.lm2:834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-834)

Source: [cute_c2.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-519) · [LMX adapter: geo.lm2:834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-834)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5ba1c9535dcd7c18"></a>
## `c2Len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `float`.

```c
C2_INLINE float c2Len ( c2v a )
```

**Native result:** `C2_INLINE float`.

**Call shape [`c2Len`](../geo.lm2#L320):**

```lm2
geo\collision\cute_c2\c2Len(input_a)
```

**Implementation in header:** [cute_c2.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-477) · [LMX adapter: geo.lm2:305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-305)

Source: [cute_c2.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-477) · [LMX adapter: geo.lm2:305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-305)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_49359d19b3e9c8d1"></a>
## `c2Lerp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |
| `t` | `float` | Interpolation fraction, with 0 selecting a and 1 selecting b. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Lerp ( c2v a , c2v b , float t )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Lerp`](../geo.lm2#L829):**

```lm2
geo\collision\cute_c2\c2Lerp(input_a input_b input_t)
```

**Implementation in header:** [cute_c2.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-481) · [LMX adapter: geo.lm2:820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-820)

Source: [cute_c2.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-481) · [LMX adapter: geo.lm2:820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-820)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0905d734027bce8c"></a>
## `c2MakePoly`

runs c2Hull and c2Norms, assumes p->verts and p->count are both set to valid values

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@c2Poly` | In/out polygon whose supplied vertices are converted to a convex hull with edge normals. † |

```c
CUTE_C2_API void c2MakePoly ( c2Poly * p )
```

**Native result:** `void`.

**Call shape [`c2MakePoly`](../geo.lm2#L1170):**

```lm2
geo\collision\cute_c2\c2MakePoly(input_p)
```

**Implementation in header:** [cute_c2.h:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1261) · [LMX adapter: geo.lm2:1165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1165)

Source: [cute_c2.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-420) · [LMX adapter: geo.lm2:1165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1165) · [cute_c2.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-421) · [LMX adapter: geo.lm2:1165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_870fb96f32e3cd08"></a>
## `c2Maxv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Maxv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Maxv`](../geo.lm2#L337):**

```lm2
geo\collision\cute_c2\c2Maxv(input_a input_b)
```

**Implementation in header:** [cute_c2.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-472) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

Source: [cute_c2.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-472) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cdc81af6b117d57a"></a>
## `c2Minv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Minv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Minv`](../geo.lm2#L343):**

```lm2
geo\collision\cute_c2\c2Minv(input_a input_b)
```

**Implementation in header:** [cute_c2.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-471) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

Source: [cute_c2.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-471) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b0e6e39224bd9ad0"></a>
## `c2Mulmm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2m` | 2×2 matrix applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2m` | Right-hand matrix factor. † |

**LMX result type:** `c2m`.

```c
C2_INLINE c2m c2Mulmm ( c2m a , c2m b )
```

**Native result:** `C2_INLINE c2m`.

**Call shape [`c2Mulmm`](../geo.lm2#L193):**

```lm2
geo\collision\cute_c2\c2Mulmm(input_a input_b)
```

**Implementation in header:** [cute_c2.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-502) · [LMX adapter: geo.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-186)

Source: [cute_c2.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-502) · [LMX adapter: geo.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-186)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_17a42b77ed2e75aa"></a>
## `c2MulmmT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2m` | 2×2 matrix applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2m` | Right-hand matrix factor. † |

**LMX result type:** `c2m`.

```c
C2_INLINE c2m c2MulmmT ( c2m a , c2m b )
```

**Native result:** `C2_INLINE c2m`.

**Call shape [`c2MulmmT`](../geo.lm2#L199):**

```lm2
geo\collision\cute_c2\c2MulmmT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-503) · [LMX adapter: geo.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-186)

Source: [cute_c2.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-503) · [LMX adapter: geo.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-186)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_306c0ae98c8c896a"></a>
## `c2Mulmv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2m` | 2×2 matrix applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2v` | Vector being transformed. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Mulmv ( c2m a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Mulmv`](../geo.lm2#L776):**

```lm2
geo\collision\cute_c2\c2Mulmv(input_a input_b)
```

**Implementation in header:** [cute_c2.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-500) · [LMX adapter: geo.lm2:769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-769)

Source: [cute_c2.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-500) · [LMX adapter: geo.lm2:769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-769)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cc3917f65799ab84"></a>
## `c2MulmvT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2m` | 2×2 matrix applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2v` | Vector being transformed. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2MulmvT ( c2m a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2MulmvT`](../geo.lm2#L782):**

```lm2
geo\collision\cute_c2\c2MulmvT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-501) · [LMX adapter: geo.lm2:769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-769)

Source: [cute_c2.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-501) · [LMX adapter: geo.lm2:769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-769)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3bea752901c588eb"></a>
## `c2Mulrr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2r` | Rotation represented by sine and cosine applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2r` | Right-hand rotation factor. † |

**LMX result type:** `c2r`.

```c
C2_INLINE c2r c2Mulrr ( c2r a , c2r b )
```

**Native result:** `C2_INLINE c2r`.

**Call shape [`c2Mulrr`](../geo.lm2#L222):**

```lm2
geo\collision\cute_c2\c2Mulrr(input_a input_b)
```

**Implementation in header:** [cute_c2.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-497) · [LMX adapter: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-214)

Source: [cute_c2.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-497) · [LMX adapter: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_641d7d6099c28a85"></a>
## `c2MulrrT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2r` | Rotation represented by sine and cosine applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2r` | Right-hand rotation factor. † |

**LMX result type:** `c2r`.

```c
C2_INLINE c2r c2MulrrT ( c2r a , c2r b )
```

**Native result:** `C2_INLINE c2r`.

**Call shape [`c2MulrrT`](../geo.lm2#L229):**

```lm2
geo\collision\cute_c2\c2MulrrT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-498) · [LMX adapter: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-214)

Source: [cute_c2.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-498) · [LMX adapter: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_316a29dcf84e3ee7"></a>
## `c2Mulrv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2r` | Rotation represented by sine and cosine applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2v` | Vector being transformed. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Mulrv ( c2r a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Mulrv`](../geo.lm2#L795):**

```lm2
geo\collision\cute_c2\c2Mulrv(input_a input_b)
```

**Implementation in header:** [cute_c2.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-495) · [LMX adapter: geo.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-787)

Source: [cute_c2.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-495) · [LMX adapter: geo.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-787)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3eaeb4232e4f10c3"></a>
## `c2MulrvT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2r` | Rotation represented by sine and cosine applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2v` | Vector being transformed. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2MulrvT ( c2r a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2MulrvT`](../geo.lm2#L802):**

```lm2
geo\collision\cute_c2\c2MulrvT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-496) · [LMX adapter: geo.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-787)

Source: [cute_c2.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-496) · [LMX adapter: geo.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-787)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_131a5aea0bf81ac8"></a>
## `c2Mulvs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector to divide or multiply by the scalar. † |
| `b` | `float` | Scalar multiplier applied to both vector coordinates. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Mulvs ( c2v a , float b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Mulvs`](../geo.lm2#L863):**

```lm2
geo\collision\cute_c2\c2Mulvs(input_a input_b)
```

**Implementation in header:** [cute_c2.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-465) · [LMX adapter: geo.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-850)

Source: [cute_c2.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-465) · [LMX adapter: geo.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-850)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0ea98f9859ae4f14"></a>
## `c2Mulvv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Mulvv ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Mulvv`](../geo.lm2#L349):**

```lm2
geo\collision\cute_c2\c2Mulvv(input_a input_b)
```

**Implementation in header:** [cute_c2.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-466) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

Source: [cute_c2.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-466) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f865084132de49d5"></a>
## `c2Mulxh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2x` | Rigid transform containing rotation and translation applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2h` | Half-space boundary being transformed. † |

**LMX result type:** `c2h`.

```c
C2_INLINE c2h c2Mulxh ( c2x a , c2h b )
```

**Native result:** `C2_INLINE c2h`.

**Call shape [`c2Mulxh`](../geo.lm2#L887):**

```lm2
geo\collision\cute_c2\c2Mulxh(input_a input_b)
```

**Implementation in header:** [cute_c2.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-517) · [LMX adapter: geo.lm2:879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-879)

Source: [cute_c2.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-517) · [LMX adapter: geo.lm2:879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-879)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_26270bc9116224df"></a>
## `c2MulxhT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2x` | Rigid transform containing rotation and translation applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2h` | Half-space boundary being transformed. † |

**LMX result type:** `c2h`.

```c
C2_INLINE c2h c2MulxhT ( c2x a , c2h b )
```

**Native result:** `C2_INLINE c2h`.

**Call shape [`c2MulxhT`](../geo.lm2#L894):**

```lm2
geo\collision\cute_c2\c2MulxhT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-518) · [LMX adapter: geo.lm2:879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-879)

Source: [cute_c2.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-518) · [LMX adapter: geo.lm2:879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-879)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_be6ea5534d175035"></a>
## `c2Mulxv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2x` | Rigid transform containing rotation and translation applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2v` | Vector being transformed. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Mulxv ( c2x a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Mulxv`](../geo.lm2#L907):**

```lm2
geo\collision\cute_c2\c2Mulxv(input_a input_b)
```

**Implementation in header:** [cute_c2.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-507) · [LMX adapter: geo.lm2:899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-899)

Source: [cute_c2.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-507) · [LMX adapter: geo.lm2:899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-899)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cd7217af35070468"></a>
## `c2MulxvT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2x` | Rigid transform containing rotation and translation applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2v` | Vector being transformed. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2MulxvT ( c2x a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2MulxvT`](../geo.lm2#L914):**

```lm2
geo\collision\cute_c2\c2MulxvT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-508) · [LMX adapter: geo.lm2:899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-899)

Source: [cute_c2.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-508) · [LMX adapter: geo.lm2:899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-899)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f3fdfcd919f841f5"></a>
## `c2Mulxx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2x` | Rigid transform containing rotation and translation applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2x` | Right-hand rigid-transform factor. † |

**LMX result type:** `c2x`.

```c
C2_INLINE c2x c2Mulxx ( c2x a , c2x b )
```

**Native result:** `C2_INLINE c2x`.

**Call shape [`c2Mulxx`](../geo.lm2#L395):**

```lm2
geo\collision\cute_c2\c2Mulxx(input_a input_b)
```

**Implementation in header:** [cute_c2.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-509) · [LMX adapter: geo.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-387)

Source: [cute_c2.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-509) · [LMX adapter: geo.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-387)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5b04858576c94dd6"></a>
## `c2MulxxT`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2x` | Rigid transform containing rotation and translation applied to the right operand, inversely or transposed in the T variant. † |
| `b` | `c2x` | Right-hand rigid-transform factor. † |

**LMX result type:** `c2x`.

```c
C2_INLINE c2x c2MulxxT ( c2x a , c2x b )
```

**Native result:** `C2_INLINE c2x`.

**Call shape [`c2MulxxT`](../geo.lm2#L402):**

```lm2
geo\collision\cute_c2\c2MulxxT(input_a input_b)
```

**Implementation in header:** [cute_c2.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-510) · [LMX adapter: geo.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-387)

Source: [cute_c2.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-510) · [LMX adapter: geo.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-387)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d3e4b43f5bf1ba24"></a>
## `c2Neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Neg ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Neg`](../geo.lm2#L273):**

```lm2
geo\collision\cute_c2\c2Neg(input_a)
```

**Implementation in header:** [cute_c2.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-480) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

Source: [cute_c2.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-480) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1179e64d6de84967"></a>
## `c2Norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Norm ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Norm`](../geo.lm2#L278):**

```lm2
geo\collision\cute_c2\c2Norm(input_a)
```

**Implementation in header:** [cute_c2.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-478) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

Source: [cute_c2.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-478) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3cca7066ae2f56b0"></a>
## `c2Norms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `verts` | `@c2v` | Ordered polygon vertices from which edge normals are calculated. † |
| `norms` | `@c2v` | Destination array for one normal per polygon edge. † |
| `count` | `int` | Number of vertices supplied in the polygon array. † |

```c
CUTE_C2_API void c2Norms ( c2v * verts , c2v * norms , int count )
```

**Native result:** `void`.

**Call shape [`c2Norms`](../geo.lm2#L1097):**

```lm2
geo\collision\cute_c2\c2Norms(input_verts input_norms input_count)
```

**Implementation in header:** [cute_c2.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1250) · [LMX adapter: geo.lm2:1089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1089)

Source: [cute_c2.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-418) · [LMX adapter: geo.lm2:1089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1089)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1d00b18f9f17d0a9"></a>
## `c2Origin`

halfspace ops

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `c2h` | Half-space boundary described by its normal and signed offset from the origin. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Origin ( c2h h )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Origin`](../geo.lm2#L171):**

```lm2
geo\collision\cute_c2\c2Origin(input_h)
```

**Implementation in header:** [cute_c2.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-514) · [LMX adapter: geo.lm2:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-165)

Source: [cute_c2.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-513) · [LMX adapter: geo.lm2:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-165) · [cute_c2.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-514) · [LMX adapter: geo.lm2:165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a050842712e1f701"></a>
## `c2Parallel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |
| `kTol` | `float` | Componentwise tolerance after scaling the vectors to equal length. † |

**LMX result type:** `int`.

```c
C2_INLINE int c2Parallel ( c2v a , c2v b , float kTol )
```

**Native result:** `C2_INLINE int`.

**Call shape [`c2Parallel`](../geo.lm2#L816):**

```lm2
geo\collision\cute_c2\c2Parallel(input_a input_b input_kTol)
```

**Implementation in header:** [cute_c2.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-482) · [LMX adapter: geo.lm2:807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-807)

Source: [cute_c2.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-482) · [LMX adapter: geo.lm2:807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-807)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a3a0c33938ca43e7"></a>
## `c2PolytoPoly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `const: @c2Poly` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `ax` | `const: @c2x` | Optional rotation and translation mapping shape A's local coordinates into the common collision space. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2PolytoPoly ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx )
```

**Native result:** `int`.

**Call shape [`c2PolytoPoly`](../geo.lm2#L1117):**

```lm2
geo\collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
```

**Implementation in header:** [cute_c2.h:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1459) · [LMX adapter: geo.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1102)

Source: [cute_c2.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-295) · [LMX adapter: geo.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1102)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a31968e15b3df06d"></a>
## `c2PolytoPolyManifold`

Please see Dirk Gregorius's 2013 GDC lecture on the Separating Axis Theorem for a full-algorithm overview. The short description is: Test A against faces of B, test B against faces of A Define the reference and incident shapes (denoted by r and i respectively) Define the reference face as the axis of minimum penetration Find the incident face, which is most anti-normal face Clip incident face to reference face side planes Keep all points behind the reference face

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `const: @c2Poly` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `ax` | `const: @c2x` | Optional rotation and translation mapping shape A's local coordinates into the common collision space. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `m` | `@c2Manifold` | Output contact manifold with contact points, penetration depths and a normal from A to B. † |

```c
CUTE_C2_API void c2PolytoPolyManifold ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Native result:** `void`.

**Call shape [`c2PolytoPolyManifold`](../geo.lm2#L1142):**

```lm2
geo\collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
```

**Implementation in header:** [cute_c2.h:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2195) · [LMX adapter: geo.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1122)

Source: [cute_c2.h:2187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2187) · [LMX adapter: geo.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1122) · [cute_c2.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-320) · [LMX adapter: geo.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1122)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6ae29fa33ad71b6d"></a>
## `c2Project`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `c2h` | Half-space boundary described by its normal and signed offset from the origin. † |
| `p` | `c2v` | Point whose signed distance or projection onto the boundary is calculated. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Project ( c2h h , c2v p )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Project`](../geo.lm2#L753):**

```lm2
geo\collision\cute_c2\c2Project(input_h input_p)
```

<a id="worked-capi_6ae29fa33ad71b6d"></a>
**LMX example · `c2Project`**

Collect the inputs of `c2Project` in one method description.

```lm2
ReadC2Project:
    geo\collision\cute_c2\c2h: h
    geo\collision\cute_c2\c2v: p
    return: geo\collision\cute_c2\c2v
    run:
        return: geo\collision\cute_c2\c2Project(h p)
```

Calling `run` yields a `c2v` value that another method of the same input type can receive.

**Implementation in header:** [cute_c2.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-516) · [LMX adapter: geo.lm2:746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-746)

Source: [cute_c2.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-516) · [LMX adapter: geo.lm2:746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-746)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47d8caef8e09a0e3"></a>
## `c2RaytoAABB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Ray containing origin, direction and maximum travel parameter. † |
| `B` | `c2AABB` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `out` | `@c2Raycast` | Receives ray-hit distance parameter and the unit surface normal at impact. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2RaytoAABB ( c2Ray A , c2AABB B , c2Raycast * out )
```

**Native result:** `int`.

**Call shape [`c2RaytoAABB`](../geo.lm2#L674):**

```lm2
geo\collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
```

**Implementation in header:** [cute_c2.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1502) · [LMX adapter: geo.lm2:665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-665)

Source: [cute_c2.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-302) · [LMX adapter: geo.lm2:665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-665)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_22e87aaee1258a76"></a>
## `c2RaytoCapsule`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Ray containing origin, direction and maximum travel parameter. † |
| `B` | `c2Capsule` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `out` | `@c2Raycast` | Receives ray-hit distance parameter and the unit surface normal at impact. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2RaytoCapsule ( c2Ray A , c2Capsule B , c2Raycast * out )
```

**Native result:** `int`.

**Call shape [`c2RaytoCapsule`](../geo.lm2#L688):**

```lm2
geo\collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
```

**Implementation in header:** [cute_c2.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1581) · [LMX adapter: geo.lm2:679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-679)

Source: [cute_c2.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-303) · [LMX adapter: geo.lm2:679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-679)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6e06e5206151a291"></a>
## `c2RaytoCircle`

ray operations output is placed into the c2Raycast struct, which represents the hit location of the ray. the out param contains no meaningful information if these funcs return 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Ray containing origin, direction and maximum travel parameter. † |
| `B` | `c2Circle` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `out` | `@c2Raycast` | Receives ray-hit distance parameter and the unit surface normal at impact. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2RaytoCircle ( c2Ray A , c2Circle B , c2Raycast * out )
```

**Native result:** `int`.

**Call shape [`c2RaytoCircle`](../geo.lm2#L704):**

```lm2
geo\collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
```

**Implementation in header:** [cute_c2.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1465) · [LMX adapter: geo.lm2:693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-693)

Source: [cute_c2.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-297) · [LMX adapter: geo.lm2:693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-693) · [cute_c2.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-301) · [LMX adapter: geo.lm2:693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-693)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_734348796b887bfd"></a>
## `c2RaytoPoly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `c2Ray` | Ray containing origin, direction and maximum travel parameter. † |
| `B` | `const: @c2Poly` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `bx_ptr` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `out` | `@c2Raycast` | Receives ray-hit distance parameter and the unit surface normal at impact. † |

**LMX result type:** `int`.

```c
CUTE_C2_API int c2RaytoPoly ( c2Ray A , const c2Poly * B , const c2x * bx_ptr , c2Raycast * out )
```

**Native result:** `int`.

**Call shape [`c2RaytoPoly`](../geo.lm2#L741):**

```lm2
geo\collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
```

**Implementation in header:** [cute_c2.h:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1654) · [LMX adapter: geo.lm2:728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-728)

Source: [cute_c2.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-304) · [LMX adapter: geo.lm2:728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-728)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c8d948d0d4b2b826"></a>
## `c2Rot`

rotation ops

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `float` | Rotation angle measured in radians. † |

**LMX result type:** `c2r`.

```c
C2_INLINE c2r c2Rot ( float radians )
```

**Native result:** `C2_INLINE c2r`.

**Call shape [`c2Rot`](../geo.lm2#L413):**

```lm2
geo\collision\cute_c2\c2Rot(input_radians)
```

**Implementation in header:** [cute_c2.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-491) · [LMX adapter: geo.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-407)

Source: [cute_c2.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-490) · [LMX adapter: geo.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-407) · [cute_c2.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-491) · [LMX adapter: geo.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-407)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_63e02f002374c80d"></a>
## `c2RotIdentity`

### Arguments

No arguments.

**LMX result type:** `c2r`.

```c
C2_INLINE c2r c2RotIdentity ( void )
```

**Native result:** `C2_INLINE c2r`.

**Call shape [`c2RotIdentity`](../geo.lm2#L1151):**

```lm2
geo\collision\cute_c2\c2RotIdentity()
```

**Implementation in header:** [cute_c2.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-492) · [LMX adapter: geo.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1146)

Source: [cute_c2.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-492) · [LMX adapter: geo.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1146)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d7e47d1318d6199b"></a>
## `c2RotX`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `c2r` | Rotation represented by its sine and cosine. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2RotX ( c2r r )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2RotX`](../geo.lm2#L238):**

```lm2
geo\collision\cute_c2\c2RotX(input_r)
```

**Implementation in header:** [cute_c2.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-493) · [LMX adapter: geo.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-233)

Source: [cute_c2.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-493) · [LMX adapter: geo.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ffd0c710f631085c"></a>
## `c2RotY`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `c2r` | Rotation represented by its sine and cosine. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2RotY ( c2r r )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2RotY`](../geo.lm2#L243):**

```lm2
geo\collision\cute_c2\c2RotY(input_r)
```

**Implementation in header:** [cute_c2.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-494) · [LMX adapter: geo.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-233)

Source: [cute_c2.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-494) · [LMX adapter: geo.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_521b2a5c55901219"></a>
## `c2SafeNorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2SafeNorm ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2SafeNorm`](../geo.lm2#L283):**

```lm2
geo\collision\cute_c2\c2SafeNorm(input_a)
```

**Implementation in header:** [cute_c2.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-479) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

Source: [cute_c2.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-479) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_208a01a5937e2dae"></a>
## `c2SinCos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `float` | Rotation angle measured in radians. † |
| `s` | `@float` | Receives the sine of the supplied angle. † |
| `c` | `@float` | Receives the cosine of the supplied angle. † |

```c
C2_INLINE void c2SinCos ( float radians , float * s , float * c )
```

**Native result:** `C2_INLINE void`.

**Call shape [`c2SinCos`](../geo.lm2#L1045):**

```lm2
geo\collision\cute_c2\c2SinCos(input_radians input_s input_c)
```

**Implementation in header:** [cute_c2.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-447) · [LMX adapter: geo.lm2:1037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1037)

Source: [cute_c2.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-447) · [LMX adapter: geo.lm2:1037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1037)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ca6aa26a754ed7ef"></a>
## `c2Skew`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | Two-dimensional vector transformed, normalized or reduced by the selected operation. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Skew ( c2v a )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Skew`](../geo.lm2#L288):**

```lm2
geo\collision\cute_c2\c2Skew(input_a)
```

**Implementation in header:** [cute_c2.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-468) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

Source: [cute_c2.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-468) · [LMX adapter: geo.lm2:258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2b4562bc06015fea"></a>
## `c2Sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c2v` | First two-dimensional vector operand. † |
| `b` | `c2v` | Second two-dimensional vector operand. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2Sub ( c2v a , c2v b )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2Sub`](../geo.lm2#L355):**

```lm2
geo\collision\cute_c2\c2Sub(input_a input_b)
```

**Implementation in header:** [cute_c2.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-463) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

Source: [cute_c2.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-463) · [LMX adapter: geo.lm2:324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-324)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4702357cd5335eb2"></a>
## `c2TOI`

This is an advanced function, intended to be used by people who know what they're doing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `const: @` | First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. † |
| `typeA` | `C2_TYPE` | Shape-kind tag identifying how the A pointer is interpreted. † |
| `ax_ptr` | `const: @c2x` | Optional rotation and translation mapping shape A's local coordinates into the common collision space. † |
| `vA` | `c2v` | Linear displacement of shape A during the normalized motion interval. † |
| `B` | `const: @` | Second collision shape or ray-test target, in the representation selected by its shape type. † |
| `typeB` | `C2_TYPE` | Shape-kind tag identifying how the B pointer is interpreted. † |
| `bx_ptr` | `const: @c2x` | Optional rotation and translation mapping shape B's local coordinates into the common collision space. † |
| `vB` | `c2v` | Linear displacement of shape B during the normalized motion interval. † |
| `use_radius` | `int` | Nonzero includes the rounded radius of circles and capsules in the distance or impact calculation. † |

**LMX result type:** `c2TOIResult`.

```c
CUTE_C2_API c2TOIResult c2TOI ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , c2v vA , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v vB , int use_radius )
```

**Native result:** `c2TOIResult`.

**Call shape [`c2TOI`](../geo.lm2#L945):**

```lm2
geo\collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
```

<details>
<summary>Details from the library documentation</summary>

Computes the time of impact from shape A and shape B. The velocity of each shape is provided
by vA and vB respectively. The shapes are *not* allowed to rotate over time.

The velocity is
assumed to represent the change in motion from time 0 to time 1, and so the return value will
be a number from 0 to 1. To move each shape to the colliding configuration, multiply vA and vB
each by the return value. ax_ptr and bx_ptr are optional parameters to transforms for each shape,
and are typically used for polygon shapes to transform from model to world space.

Set these to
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

</details>

**Implementation in header:** [cute_c2.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1088) · [LMX adapter: geo.lm2:919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-919)

Source: [cute_c2.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-370) · [LMX adapter: geo.lm2:919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-919) · [cute_c2.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-399) · [LMX adapter: geo.lm2:919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-919)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a57e3a1f847aca53"></a>
## `c2Transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c2v` | Translation vector of the constructed rigid transform. † |
| `radians` | `float` | Rotation angle measured in radians. † |

**LMX result type:** `c2x`.

```c
C2_INLINE c2x c2Transform ( c2v p , float radians )
```

**Native result:** `C2_INLINE c2x`.

**Call shape [`c2Transform`](../geo.lm2#L874):**

```lm2
geo\collision\cute_c2\c2Transform(input_p input_radians)
```

**Implementation in header:** [cute_c2.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-511) · [LMX adapter: geo.lm2:867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-867)

Source: [cute_c2.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-511) · [LMX adapter: geo.lm2:867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-867)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c53f564f8928f7a7"></a>
## `c2V`

The rest of the functions in the header-only portion are all for internal use and use the author's personal naming conventions. It is recommended to use one's own math library instead of the one embedded here in cute_c2, but for those curious or interested in trying it out here's the details:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Horizontal coordinate of the constructed vector. † |
| `y` | `float` | Vertical coordinate of the constructed vector. † |

**LMX result type:** `c2v`.

```c
C2_INLINE c2v c2V ( float x , float y )
```

**Native result:** `C2_INLINE c2v`.

**Call shape [`c2V`](../geo.lm2#L427):**

```lm2
geo\collision\cute_c2\c2V(input_x input_y)
```

<details>
<summary>Details from the library documentation</summary>

The Mul functions are used to perform multiplication. x stands for transform,
v stands for vector, s stands for scalar, r stands for rotation, h stands for
halfspace and T stands for transpose.For example c2MulxvT stands for "multiply
a transform with a vector, and transpose the transform".

vector ops

</details>

**Implementation in header:** [cute_c2.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-461) · [LMX adapter: geo.lm2:417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-417)

Source: [cute_c2.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-450) · [LMX adapter: geo.lm2:417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-417) · [cute_c2.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-461) · [LMX adapter: geo.lm2:417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-417)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_114e3c20083ecd0c"></a>
## `c2xIdentity`

transform ops

### Arguments

No arguments.

**LMX result type:** `c2x`.

```c
C2_INLINE c2x c2xIdentity ( void )
```

**Native result:** `C2_INLINE c2x`.

**Call shape [`c2xIdentity`](../geo.lm2#L1160):**

```lm2
geo\collision\cute_c2\c2xIdentity()
```

**Implementation in header:** [cute_c2.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-506) · [LMX adapter: geo.lm2:1154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1154)

Source: [cute_c2.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-505) · [LMX adapter: geo.lm2:1154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1154) · [cute_c2.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-506) · [LMX adapter: geo.lm2:1154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1154)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)
