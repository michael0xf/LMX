# text_hash_extra:libccd — method reference

Pinned source version: `2.0 in upstream CMake; pinned upstream commit`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `ccdGJKIntersect`

Two axis-aligned cubes of side 2 are centred at (0, 0, 0) and (3, 0, 0). Set up `geometry` with functions that return the extreme point of each cube in a given direction.

```lm2
IntersectingCubes:
    const: @: first
    const: @: second
    const: @geo\collision\libccd\ccd_t: geometry
    return: int
    run:
        return: geo\collision\libccd\ccdGJKIntersect(first second geometry)
```

A gap of 1 separates the cubes along the first axis. The intersection test returns 0.

[`ccdGJKIntersect`](#method-capi_6bc0a889cada71cd)

## Practical examples

- [Clearance from a point to a segment](#scenario-more_science_point_segment_clearance)

## Function examples

[`ccdGJKSeparate`](#worked-capi_0eed090aaae55860) · [`ccdQuatLen2`](#worked-capi_e203008ee5d99d0c)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_18caf5ebfbf9e9b5"></a>
## `ccdEq`

Returns true if a and b equal. *

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `ccd_real_t` | Real values compared using the library floating-point tolerance. † |
| `b` | `ccd_real_t` | Real values compared using the library floating-point tolerance. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdEq ( ccd_real_t a , ccd_real_t b )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdEq`](../geo.lm2#L1375):**

```lm2
geo\collision\libccd\ccdEq(input_a input_b)
```

**Implementation in header:** [vec3.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-221) · [LMX adapter: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1367)

Source: [vec3.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-109) · [LMX adapter: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1367) · [vec3.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-110) · [LMX adapter: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:110 (libccd: ccdEq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-110) · [LMX adapter: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1367)


<a id="method-capi_918d28002d0c9ea3"></a>
## `ccdFirstDirDefault`

Default first direction.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o1` | `const: @` | Object arguments of the initial-direction callback; the default implementation ignores them. † |
| `o2` | `const: @` | Object arguments of the initial-direction callback; the default implementation ignores them. † |
| `dir` | `@ccd_vec3_t` | Destination for the default initial search direction. † |

```c
CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )
```

**Native result:** `void`.

**Call shape [`ccdFirstDirDefault`](../geo.lm2#L1427):**

```lm2
geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
```

**C implementation:** [ccd.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-86)

Source: [ccd.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-72) · [LMX adapter: geo.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1416) · [ccd.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-75) · [LMX adapter: geo.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1416)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: ccd.h:75 (libccd: ccdFirstDirDefault)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-75) · [LMX adapter: geo.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1416)


<a id="method-capi_6bc0a889cada71cd"></a>
## `ccdGJKIntersect`

Returns true if two given objects interest.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `const: @ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

**Native result:** `int`.

**Call shape [`ccdGJKIntersect`](../geo.lm2#L1443):**

```lm2
geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
```

**C implementation:** [ccd.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-91)

Source: [ccd.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-93) · [LMX adapter: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432) · [ccd.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-96) · [LMX adapter: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: ccd.h:96 (libccd: ccdGJKIntersect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-96) · [LMX adapter: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432)


<a id="method-capi_644b2984617de276"></a>
## `ccdGJKPenetration`

Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned. It means that if obj2 is translated by distance depth in direction dir objects will have touching contact, pos should be position in global coordinates where force should take a place.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `const: @ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |
| `depth` | `@ccd_real_t` | Output penetration distance for moving obj2 to touching contact with obj1. † |
| `dir` | `@ccd_vec3_t` | Output direction in which obj2 is moved by depth to reach touching contact. † |
| `pos` | `@ccd_vec3_t` | Output contact position in global coordinates. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdGJKPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

**Native result:** `int`.

**Call shape [`ccdGJKPenetration`](../geo.lm2#L1476):**

```lm2
geo\collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

<details>
<summary>Details from the library documentation</summary>

CCD+EPA algorithm is used.

Returns 0 if obj1 and obj2 intersect and depth, dir and pos are filled
if given non-NULL pointers.
If obj1 and obj2 don't intersect -1 is returned.
If memory allocation fails -2 is returned.

</details>

**C implementation:** [ccd.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-175)

Source: [ccd.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-110) · [LMX adapter: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1457) · [ccd.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-124) · [LMX adapter: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1457)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: ccd.h:124 (libccd: ccdGJKPenetration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-124) · [LMX adapter: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1457)


<a id="method-capi_0eed090aaae55860"></a>
## `ccdGJKSeparate`

This function computes separation vector of two objects. Separation vector is minimal translation of obj2 to get obj1 and obj2 speparated (without intersection). Returns 0 if obj1 and obj2 intersect and sep is filled with translation vector. If obj1 and obj2 don't intersect -1 is returned. If memory allocation fails -2 is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `const: @ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |
| `sep` | `@ccd_vec3_t` | Output minimum translation vector that separates obj2 from obj1. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )
```

**Native result:** `int`.

**Call shape [`ccdGJKSeparate`](../geo.lm2#L1510):**

```lm2
geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
```

<a id="worked-capi_0eed090aaae55860"></a>
**LMX example · `ccdGJKSeparate`**

Check whether the second body needs to move to separate it from the first.

```lm2
int: status := geo\collision\libccd\ccdGJKSeparate(first second settings displacement)
int: hasDisplacement := status = 0
```

On success, `displacement` holds the separation vector. A result of −1 means the bodies do not intersect. A result of −2 means allocation failed.

**C implementation:** [ccd.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-97)

Source: [ccd.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-99) · [LMX adapter: geo.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1495) · [ccd.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-107) · [LMX adapter: geo.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1495)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: ccd.h:107 (libccd: ccdGJKSeparate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-107) · [LMX adapter: geo.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1495)


<a id="method-capi_ffea12cdf4f1104c"></a>
## `ccdIsZero`

Returns true if val is zero. *

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `ccd_real_t` | Real value tested for near-zero magnitude or numerical sign. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdIsZero ( ccd_real_t val )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdIsZero`](../geo.lm2#L1385):**

```lm2
geo\collision\libccd\ccdIsZero(input_val)
```

**Implementation in header:** [vec3.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-216) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379)

Source: [vec3.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-107) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379) · [vec3.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-108) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:108 (libccd: ccdIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-108) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379)


<a id="method-capi_ebb31df8d0febb52"></a>
## `ccdMPRIntersect`

Returns true if two given objects intersect - MPR algorithm is used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `const: @ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

**Native result:** `int`.

**Call shape [`ccdMPRIntersect`](../geo.lm2#L1452):**

```lm2
geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
```

**C implementation:** [mpr.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-99)

Source: [ccd.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-128) · [LMX adapter: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432) · [ccd.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-131) · [LMX adapter: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: ccd.h:131 (libccd: ccdMPRIntersect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-131) · [LMX adapter: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432)


<a id="method-capi_4c3090e68d08eb34"></a>
## `ccdMPRPenetration`

Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned, i.e. if obj2 is translated by computed depth in resulting direction obj1 and obj2 would have touching contact. Position is point in global coordinates where force should take a place.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const: @` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `const: @ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |
| `depth` | `@ccd_real_t` | Output penetration distance for moving obj2 to touching contact with obj1. † |
| `dir` | `@ccd_vec3_t` | Output direction in which obj2 is moved by depth to reach touching contact. † |
| `pos` | `@ccd_vec3_t` | Output contact position in global coordinates. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

**Native result:** `int`.

**Call shape [`ccdMPRPenetration`](../geo.lm2#L1490):**

```lm2
geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

<details>
<summary>Details from the library documentation</summary>

Minkowski Portal Refinement algorithm is used (MPR, a.k.a. XenoCollide,
see Game Programming Gem 7).

Returns 0 if obj1 and obj2 intersect, otherwise -1 is returned.

</details>

**C implementation:** [mpr.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-117)

Source: [ccd.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-134) · [LMX adapter: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1457) · [ccd.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-146) · [LMX adapter: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1457)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: ccd.h:146 (libccd: ccdMPRPenetration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-146) · [LMX adapter: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1457)


<a id="method-capi_2c9f763769c345de"></a>
## `ccdQuatCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@ccd_quat_t` | Destination storage for the operation result. † |
| `src` | `const: @ccd_quat_t` | Source data used by the operation. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatCopy`](../geo.lm2#L1580):**

```lm2
geo\collision\libccd\ccdQuatCopy(input_dest input_src)
```

**Implementation in header:** [quat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-100) · [LMX adapter: geo.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1573)

Source: [quat.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-40) · [LMX adapter: geo.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1573)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:40 (libccd: ccdQuatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-40) · [LMX adapter: geo.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1573)


<a id="method-capi_7b9683dbd9ca0f47"></a>
## `ccdQuatInvert`

Inverts quaternion. Returns 0 on success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Quaternion modified in place by inversion, normalization, scaling or right multiplication by q2. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert ( ccd_quat_t * q )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdQuatInvert`](../geo.lm2#L1759):**

```lm2
geo\collision\libccd\ccdQuatInvert(input_q)
```

**Implementation in header:** [quat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-179) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752)

Source: [quat.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-60) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752) · [quat.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-64) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:64 (libccd: ccdQuatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-64) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752)


<a id="method-capi_054c48d1ee8a64c6"></a>
## `ccdQuatInvert2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@ccd_quat_t` | Destination quaternion for the inverse of src. † |
| `src` | `const: @ccd_quat_t` | Source quaternion to invert. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdQuatInvert2`](../geo.lm2#L1569):**

```lm2
geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
```

**Implementation in header:** [quat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-194) · [LMX adapter: geo.lm2:1562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1562)

Source: [quat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-65) · [LMX adapter: geo.lm2:1562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1562)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:65 (libccd: ccdQuatInvert2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-65) · [LMX adapter: geo.lm2:1562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1562)


<a id="method-capi_c79d0e55fd6915da"></a>
## `ccdQuatLen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: @ccd_quat_t` | Input quaternion whose norm is measured or whose rotation is applied to v. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdQuatLen`](../geo.lm2#L1786):**

```lm2
geo\collision\libccd\ccdQuatLen(input_q)
```

**Implementation in header:** [quat.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-87) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781)

Source: [quat.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-37) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:37 (libccd: ccdQuatLen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-37) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781)


<a id="method-capi_e203008ee5d99d0c"></a>
## `ccdQuatLen2`

* INLINES ***

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: @ccd_quat_t` | Input quaternion whose norm is measured or whose rotation is applied to v. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdQuatLen2`](../geo.lm2#L1792):**

```lm2
geo\collision\libccd\ccdQuatLen2(input_q)
```

<a id="worked-capi_e203008ee5d99d0c"></a>
**LMX example · `ccdQuatLen2`**

Collect the inputs of `ccdQuatLen2` in one method description.

```lm2
ReadCcdQuatLen2:
    const: @geo\collision\libccd\ccd_quat_t: q
    return: geo\collision\libccd\ccd_inline_ccd_real_t
    run:
        return: geo\collision\libccd\ccdQuatLen2(q)
```

Calling `run` yields a `ccd_inline_ccd_real_t` value that another method of the same input type can receive.

**Implementation in header:** [quat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-75) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781)

Source: [quat.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-74) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781) · [quat.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-36) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:36 (libccd: ccdQuatLen2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-36) · [LMX adapter: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1781)


<a id="method-capi_f253d37051c5c50e"></a>
## `ccdQuatMul`

q = q * q2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Quaternion modified in place by inversion, normalization, scaling or right multiplication by q2. † |
| `q2` | `const: @ccd_quat_t` | Right quaternion factor in q = q*q2. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatMul`](../geo.lm2#L1593):**

```lm2
geo\collision\libccd\ccdQuatMul(input_q input_q2)
```

**Implementation in header:** [quat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-151) · [LMX adapter: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1584)

Source: [quat.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-49) · [LMX adapter: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1584) · [quat.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-52) · [LMX adapter: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1584)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:52 (libccd: ccdQuatMul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-52) · [LMX adapter: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1584)


<a id="method-capi_42616380d128f77b"></a>
## `ccdQuatMul2`

q = a * b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Destination quaternion receiving the supplied components, axis-angle rotation or product a*b. † |
| `a` | `const: @ccd_quat_t` | Left (a) or right (b) factor of the quaternion product a*b. † |
| `b` | `const: @ccd_quat_t` | Left (a) or right (b) factor of the quaternion product a*b. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatMul2`](../geo.lm2#L1609):**

```lm2
geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
```

**Implementation in header:** [quat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-158) · [LMX adapter: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1598)

Source: [quat.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-54) · [LMX adapter: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1598) · [quat.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-57) · [LMX adapter: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1598)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:57 (libccd: ccdQuatMul2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-57) · [LMX adapter: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1598)


<a id="method-capi_042eaebb961b52b5"></a>
## `ccdQuatNormalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Quaternion modified in place by inversion, normalization, scaling or right multiplication by q2. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatNormalize ( ccd_quat_t * q )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdQuatNormalize`](../geo.lm2#L1765):**

```lm2
geo\collision\libccd\ccdQuatNormalize(input_q)
```

**Implementation in header:** [quat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-106) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752)

Source: [quat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-42) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:42 (libccd: ccdQuatNormalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-42) · [LMX adapter: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1752)


<a id="method-capi_8bc38776e0e76ce2"></a>
## `ccdQuatRotVec`

Rotate vector v by quaternion q.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Vector rotated in place by q. † |
| `q` | `const: @ccd_quat_t` | Input quaternion whose norm is measured or whose rotation is applied to v. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatRotVec`](../geo.lm2#L1651):**

```lm2
geo\collision\libccd\ccdQuatRotVec(input_v input_q)
```

**Implementation in header:** [quat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-200) · [LMX adapter: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)

Source: [quat.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-68) · [LMX adapter: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643) · [quat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-71) · [LMX adapter: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:71 (libccd: ccdQuatRotVec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-71) · [LMX adapter: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)


<a id="method-capi_ff68009124284565"></a>
## `ccdQuatScale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Quaternion modified in place by inversion, normalization, scaling or right multiplication by q2. † |
| `k` | `ccd_real_t` | Scalar multiplier applied to every component. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatScale ( ccd_quat_t * q , ccd_real_t k )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatScale`](../geo.lm2#L1523):**

```lm2
geo\collision\libccd\ccdQuatScale(input_q input_k)
```

**Implementation in header:** [quat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-144) · [LMX adapter: geo.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1515)

Source: [quat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-47) · [LMX adapter: geo.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1515)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:47 (libccd: ccdQuatScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-47) · [LMX adapter: geo.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1515)


<a id="method-capi_41007660bc3a0e29"></a>
## `ccdQuatSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Destination quaternion receiving the supplied components, axis-angle rotation or product a*b. † |
| `x` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |
| `y` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |
| `z` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |
| `w` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatSet ( ccd_quat_t * q , ccd_real_t x , ccd_real_t y , ccd_real_t z , ccd_real_t w )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatSet`](../geo.lm2#L1542):**

```lm2
geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
```

**Implementation in header:** [quat.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-92) · [LMX adapter: geo.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1528)

Source: [quat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-39) · [LMX adapter: geo.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1528)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:39 (libccd: ccdQuatSet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-39) · [LMX adapter: geo.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1528)


<a id="method-capi_93240ac296a61c3b"></a>
## `ccdQuatSetAngleAxis`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Destination quaternion receiving the supplied components, axis-angle rotation or product a*b. † |
| `angle` | `ccd_real_t` | Rotation angle in radians. † |
| `axis` | `const: @ccd_vec3_t` | Axis vector defining the rotation. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatSetAngleAxis`](../geo.lm2#L1557):**

```lm2
geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
```

**Implementation in header:** [quat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-116) · [LMX adapter: geo.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1547)

Source: [quat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-44) · [LMX adapter: geo.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1547)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: quat.h:44 (libccd: ccdQuatSetAngleAxis)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-44) · [LMX adapter: geo.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1547)


<a id="method-capi_2c82d3cdedfa1202"></a>
## `ccdSign`

Returns sign of value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `ccd_real_t` | Real value tested for near-zero magnitude or numerical sign. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdSign ( ccd_real_t val )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdSign`](../geo.lm2#L1391):**

```lm2
geo\collision\libccd\ccdSign(input_val)
```

**Implementation in header:** [vec3.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-206) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379)

Source: [vec3.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-105) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379) · [vec3.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-106) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:106 (libccd: ccdSign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-106) · [LMX adapter: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1379)


<a id="method-capi_65a3968744a01d79"></a>
## `ccdVec3Add`

Adds coordinates of vector w to vector v. v = v + w

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector updated by adding w, subtracting w, or copying w, respectively. † |
| `w` | `const: @ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Add`](../geo.lm2#L1664):**

```lm2
geo\collision\libccd\ccdVec3Add(input_v input_w)
```

**Implementation in header:** [vec3.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-299) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)

Source: [vec3.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-151) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656) · [vec3.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-154) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:154 (libccd: ccdVec3Add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-154) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)


<a id="method-capi_61e04c44a0b49cee"></a>
## `ccdVec3Copy`

v = w

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector updated by adding w, subtracting w, or copying w, respectively. † |
| `w` | `const: @ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Copy`](../geo.lm2#L1671):**

```lm2
geo\collision\libccd\ccdVec3Copy(input_v input_w)
```

**Implementation in header:** [vec3.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-281) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)

Source: [vec3.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-141) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656) · [vec3.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-144) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:144 (libccd: ccdVec3Copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-144) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)


<a id="method-capi_c4ca968e6236c1df"></a>
## `ccdVec3Cross`

Cross product: d = a x b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Destination vector receiving a cross b. † |
| `a` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Cross`](../geo.lm2#L1695):**

```lm2
geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
```

**Implementation in header:** [vec3.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-329) · [LMX adapter: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1683)

Source: [vec3.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-177) · [LMX adapter: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1683) · [vec3.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-180) · [LMX adapter: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1683)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:180 (libccd: ccdVec3Cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-180) · [LMX adapter: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1683)


<a id="method-capi_327f50326bad13d0"></a>
## `ccdVec3Dist2`

Returns distance between a and b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Dist2`](../geo.lm2#L1807):**

```lm2
geo\collision\libccd\ccdVec3Dist2(input_a input_b)
```

**Implementation in header:** [vec3.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-267) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797)

Source: [vec3.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-133) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797) · [vec3.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-136) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:136 (libccd: ccdVec3Dist2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-136) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797)


<a id="method-capi_9ba547e077fffd17"></a>
## `ccdVec3Dot`

Dot product of two vectors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Dot`](../geo.lm2#L1816):**

```lm2
geo\collision\libccd\ccdVec3Dot(input_a input_b)
```

**Implementation in header:** [vec3.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-319) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797)

Source: [vec3.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-172) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797) · [vec3.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-175) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:175 (libccd: ccdVec3Dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-175) · [LMX adapter: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1797)


<a id="method-capi_9fc95c637d97b8f2"></a>
## `ccdVec3Eq`

Returns true if a and b equal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `const: @ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdVec3Eq`](../geo.lm2#L1830):**

```lm2
geo\collision\libccd\ccdVec3Eq(input_a input_b)
```

**Implementation in header:** [vec3.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-255) · [LMX adapter: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1820)

Source: [vec3.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-123) · [LMX adapter: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1820) · [vec3.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-126) · [LMX adapter: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1820)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:126 (libccd: ccdVec3Eq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-126) · [LMX adapter: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1820)


<a id="method-capi_5109b193bd6148bd"></a>
## `ccdVec3Len2`

Returns squared length of vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Len2`](../geo.lm2#L1840):**

```lm2
geo\collision\libccd\ccdVec3Len2(input_v)
```

**Implementation in header:** [vec3.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-262) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

Source: [vec3.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-128) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834) · [vec3.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-131) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:131 (libccd: ccdVec3Len2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-131) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)


<a id="method-capi_37658ec0b8f4e19a"></a>
## `ccdVec3Normalize`

Normalizes given vector to unit length.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Vector scaled in place or normalized to unit length. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Normalize ( ccd_vec3_t * d )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Normalize`](../geo.lm2#L1776):**

```lm2
geo\collision\libccd\ccdVec3Normalize(input_d)
```

**Implementation in header:** [vec3.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-313) · [LMX adapter: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1770)

Source: [vec3.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-166) · [LMX adapter: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1770) · [vec3.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-169) · [LMX adapter: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1770)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:169 (libccd: ccdVec3Normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-169) · [LMX adapter: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1770)


<a id="method-capi_3a8687f038a297c4"></a>
## `ccdVec3PointSegmentDist2`

Returns distance^2 of point P to segment ab. If witness is non-NULL it is filled with coordinates of point from which was computed distance to point P.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `P` | `const: @ccd_vec3_t` | Point whose squared distance to the segment or triangle is measured. † |
| `a` | `const: @ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `b` | `const: @ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `witness` | `@ccd_vec3_t` | Destination for the closest point on the segment or triangle. † |

**LMX result type:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )
```

**Native result:** `ccd_real_t`.

**Call shape [`ccdVec3PointSegmentDist2`](../geo.lm2#L1747):**

```lm2
geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
```

**C implementation:** [vec3.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-130)

Source: [vec3.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-183) · [LMX adapter: geo.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1734) · [vec3.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-188) · [LMX adapter: geo.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1734)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:188 (libccd: ccdVec3PointSegmentDist2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-188) · [LMX adapter: geo.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1734)

<a id="scenario-more_science_point_segment_clearance"></a>
**Clearance from a point to a segment**

Find the closest point on the segment from (0,0,0) to (4,0,0) for point (2,3,0). The function returns both squared distance and the closest point.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/geo.lm2"
include: "../bindings/math.lm2"

PointSegmentClearance:
    return: int
    run:
        geo\collision\libccd\ccd_vec3_t: a
        geo\collision\libccd\ccd_vec3_t: b
        geo\collision\libccd\ccd_vec3_t: point
        geo\collision\libccd\ccd_vec3_t: nearest
        geo\collision\ccdVec3Set(@a 0 0 0)
        geo\collision\ccdVec3Set(@b 4 0 0)
        geo\collision\ccdVec3Set(@point 2 3 0)
        double: squared := geo\collision\ccdVec3PointSegmentDist2(@point @a @b @nearest)
        Standard\assert(math\fabs(squared - 9) < 1e-12)
        Standard\assert(math\fabs(geo\collision\ccdVec3X(@nearest) - 2) < 1e-12)
        Standard\assert(geo\collision\ccdVec3Y(@nearest) = 0 && geo\collision\ccdVec3Z(@nearest) = 0)
        Standard\puts("nearest point = (2, 0, 0); squared clearance = 9")
        return: 0
```

The closest point is (2,0,0), and squared distance is 9, corresponding to clearance 3. Check the geometric result without an unnecessary square root.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.lm3&lang=en&ref=main#line-1)


<a id="method-capi_ebb5b32ca7e38679"></a>
## `ccdVec3PointTriDist2`

Returns distance^2 of point P from triangle formed by triplet a, b, c. If witness vector is provided it is filled with coordinates of point from which was computed distance to point P.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `P` | `const: @ccd_vec3_t` | Point whose squared distance to the segment or triangle is measured. † |
| `a` | `const: @ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `b` | `const: @ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `c` | `const: @ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `witness` | `@ccd_vec3_t` | Destination for the closest point on the segment or triangle. † |

**LMX result type:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )
```

**Native result:** `ccd_real_t`.

**Call shape [`ccdVec3PointTriDist2`](../geo.lm2#L1729):**

```lm2
geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
```

**C implementation:** [vec3.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-137)

Source: [vec3.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-193) · [LMX adapter: geo.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1714) · [vec3.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-198) · [LMX adapter: geo.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1714)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:198 (libccd: ccdVec3PointTriDist2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-198) · [LMX adapter: geo.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1714)


<a id="method-capi_01c6a315019a2b31"></a>
## `ccdVec3Scale`

d = d * k;

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Vector scaled in place or normalized to unit length. † |
| `k` | `ccd_real_t` | Scalar multiplier applied to every component. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Scale ( ccd_vec3_t * d , ccd_real_t k )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Scale`](../geo.lm2#L1622):**

```lm2
geo\collision\libccd\ccdVec3Scale(input_d input_k)
```

**Implementation in header:** [vec3.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-306) · [LMX adapter: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1614)

Source: [vec3.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-161) · [LMX adapter: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1614) · [vec3.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-164) · [LMX adapter: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1614)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:164 (libccd: ccdVec3Scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-164) · [LMX adapter: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1614)


<a id="method-capi_114136701cd97310"></a>
## `ccdVec3Set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector receiving the supplied x, y and z components. † |
| `x` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |
| `y` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |
| `z` | `ccd_real_t` | Corresponding explicitly supplied Cartesian or quaternion component. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Set ( ccd_vec3_t * v , ccd_real_t x , ccd_real_t y , ccd_real_t z )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Set`](../geo.lm2#L1638):**

```lm2
geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
```

**Implementation in header:** [vec3.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-274) · [LMX adapter: geo.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1627)

Source: [vec3.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-139) · [LMX adapter: geo.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1627)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:139 (libccd: ccdVec3Set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-139) · [LMX adapter: geo.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1627)


<a id="method-capi_4bbf79f8cdcee0c5"></a>
## `ccdVec3Sub`

Substracts coordinates of vector w from vector v. v = v - w

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector updated by adding w, subtracting w, or copying w, respectively. † |
| `w` | `const: @ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Sub`](../geo.lm2#L1678):**

```lm2
geo\collision\libccd\ccdVec3Sub(input_v input_w)
```

**Implementation in header:** [vec3.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-286) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)

Source: [vec3.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-146) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656) · [vec3.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-149) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:149 (libccd: ccdVec3Sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-149) · [LMX adapter: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1656)


<a id="method-capi_f885b45c72994398"></a>
## `ccdVec3Sub2`

d = v - w

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Destination vector receiving v minus w. † |
| `v` | `const: @ccd_vec3_t` | Minuend vector in v minus w. † |
| `w` | `const: @ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Sub2`](../geo.lm2#L1709):**

```lm2
geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
```

**Implementation in header:** [vec3.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-292) · [LMX adapter: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1699)

Source: [vec3.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-156) · [LMX adapter: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1699) · [vec3.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-159) · [LMX adapter: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1699)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:159 (libccd: ccdVec3Sub2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-159) · [LMX adapter: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1699)


<a id="method-capi_d58b5c578838b73b"></a>
## `ccdVec3X`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3X`](../geo.lm2#L1845):**

```lm2
geo\collision\libccd\ccdVec3X(input_v)
```

**Implementation in header:** [vec3.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-240) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

Source: [vec3.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-119) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:119 (libccd: ccdVec3X)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-119) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)


<a id="method-capi_a95d6466c4e2de16"></a>
## `ccdVec3Y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Y`](../geo.lm2#L1850):**

```lm2
geo\collision\libccd\ccdVec3Y(input_v)
```

**Implementation in header:** [vec3.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-245) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

Source: [vec3.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-120) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:120 (libccd: ccdVec3Y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-120) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)


<a id="method-capi_c6ff774bbae17ca2"></a>
## `ccdVec3Z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Z`](../geo.lm2#L1855):**

```lm2
geo\collision\libccd\ccdVec3Z(input_v)
```

**Implementation in header:** [vec3.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-250) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

Source: [vec3.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-121) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [C source: vec3.h:121 (libccd: ccdVec3Z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-121) · [LMX adapter: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1834)
