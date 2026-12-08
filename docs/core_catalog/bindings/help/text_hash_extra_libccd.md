# text_hash_extra:libccd — method reference

Pinned source version: `2.0 in upstream CMake; pinned upstream commit`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_18caf5ebfbf9e9b5"></a>
## `ccdEq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `ccd_real_t` | Real values compared using the library floating-point tolerance. † |
| `b` | `ccd_real_t` | Real values compared using the library floating-point tolerance. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdEq ( ccd_real_t a , ccd_real_t b )
```

Returns true if a and b equal. *

**Native result:** `_ccd_inline int`.

**Call shape [`ccdEq`](../geo.lm2#L1329):**

```lm2
geo\collision\libccd\ccdEq(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-221)

Source: [vec3.h:109](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L109) · [vec3.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdEq](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)


<a id="method-capi_918d28002d0c9ea3"></a>
## `ccdFirstDirDefault`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `o1` | `const_void_ptr` | Object arguments of the initial-direction callback; the default implementation ignores them. † |
| `o2` | `const_void_ptr` | Object arguments of the initial-direction callback; the default implementation ignores them. † |
| `dir` | `@ccd_vec3_t` | Destination for the default initial search direction. † |

```c
CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )
```

Default first direction.

**Native result:** `void`.

**Call shape [`ccdFirstDirDefault`](../geo.lm2#L1399):**

```lm2
geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ccd.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-86)

Source: [ccd.h:72](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L72) · [ccd.h:75](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdFirstDirDefault](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)


<a id="method-capi_6bc0a889cada71cd"></a>
## `ccdGJKIntersect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `@const_ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

Returns true if two given objects interest.

**Native result:** `int`.

**Call shape [`ccdGJKIntersect`](../geo.lm2#L1414):**

```lm2
geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ccd.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-91)

Source: [ccd.h:93](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L93) · [ccd.h:96](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdGJKIntersect](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)


<a id="method-capi_644b2984617de276"></a>
## `ccdGJKPenetration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `@const_ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |
| `depth` | `@ccd_real_t` | Output penetration distance for moving obj2 to touching contact with obj1. † |
| `dir` | `@ccd_vec3_t` | Output direction in which obj2 is moved by depth to reach touching contact. † |
| `pos` | `@ccd_vec3_t` | Output contact position in global coordinates. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdGJKPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned. It means that if obj2 is translated by distance depth in direction dir objects will have touching contact, pos should be position in global coordinates where force should take a place.

CCD+EPA algorithm is used.

Returns 0 if obj1 and obj2 intersect and depth, dir and pos are filled
if given non-NULL pointers.
If obj1 and obj2 don't intersect -1 is returned.
If memory allocation fails -2 is returned.

**Native result:** `int`.

**Call shape [`ccdGJKPenetration`](../geo.lm2#L1445):**

```lm2
geo\collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ccd.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-175)

Source: [ccd.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L110) · [ccd.h:124](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdGJKPenetration](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)


<a id="method-capi_0eed090aaae55860"></a>
## `ccdGJKSeparate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `@const_ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |
| `sep` | `@ccd_vec3_t` | Output minimum translation vector that separates obj2 from obj1. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )
```

This function computes separation vector of two objects. Separation vector is minimal translation of obj2 to get obj1 and obj2 speparated (without intersection). Returns 0 if obj1 and obj2 intersect and sep is filled with translation vector. If obj1 and obj2 don't intersect -1 is returned. If memory allocation fails -2 is returned.

**Native result:** `int`.

**Call shape [`ccdGJKSeparate`](../geo.lm2#L1477):**

```lm2
geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ccd.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-97)

Source: [ccd.h:99](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L99) · [ccd.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdGJKSeparate](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)


<a id="method-capi_ffea12cdf4f1104c"></a>
## `ccdIsZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `ccd_real_t` | Real value tested for near-zero magnitude or numerical sign. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdIsZero ( ccd_real_t val )
```

Returns true if val is zero. *

**Native result:** `_ccd_inline int`.

**Call shape [`ccdIsZero`](../geo.lm2#L1339):**

```lm2
geo\collision\libccd\ccdIsZero(input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-216)

Source: [vec3.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L107) · [vec3.h:108](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdIsZero](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)


<a id="method-capi_ebb31df8d0febb52"></a>
## `ccdMPRIntersect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `@const_ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

Returns true if two given objects intersect - MPR algorithm is used.

**Native result:** `int`.

**Call shape [`ccdMPRIntersect`](../geo.lm2#L1422):**

```lm2
geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpr.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-99)

Source: [ccd.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L128) · [ccd.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdMPRIntersect](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)


<a id="method-capi_4c3090e68d08eb34"></a>
## `ccdMPRPenetration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj1` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `obj2` | `const_void_ptr` | First or second convex object, interpreted by the support/center callbacks in ccd. † |
| `ccd` | `@const_ccd_t` | Collision-query configuration: support/center callbacks, initial direction, iteration limit and geometric tolerances. † |
| `depth` | `@ccd_real_t` | Output penetration distance for moving obj2 to touching contact with obj1. † |
| `dir` | `@ccd_vec3_t` | Output direction in which obj2 is moved by depth to reach touching contact. † |
| `pos` | `@ccd_vec3_t` | Output contact position in global coordinates. † |

**LMX result type:** `int`.

```c
CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned, i.e. if obj2 is translated by computed depth in resulting direction obj1 and obj2 would have touching contact. Position is point in global coordinates where force should take a place.

Minkowski Portal Refinement algorithm is used (MPR, a.k.a. XenoCollide,
see Game Programming Gem 7).

Returns 0 if obj1 and obj2 intersect, otherwise -1 is returned.

**Native result:** `int`.

**Call shape [`ccdMPRPenetration`](../geo.lm2#L1458):**

```lm2
geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpr.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-117)

Source: [ccd.h:134](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L134) · [ccd.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdMPRPenetration](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)


<a id="method-capi_2c9f763769c345de"></a>
## `ccdQuatCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@ccd_quat_t` | Destination storage for the operation result. † |
| `src` | `@const_ccd_quat_t` | Source data used by the operation. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatCopy`](../geo.lm2#L1544):**

```lm2
geo\collision\libccd\ccdQuatCopy(input_dest input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-100)

Source: [quat.h:40](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatCopy](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)


<a id="method-capi_7b9683dbd9ca0f47"></a>
## `ccdQuatInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Quaternion modified in place by inversion, normalization, scaling or right multiplication by q2. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert ( ccd_quat_t * q )
```

Inverts quaternion. Returns 0 on success.

**Native result:** `_ccd_inline int`.

**Call shape [`ccdQuatInvert`](../geo.lm2#L1718):**

```lm2
geo\collision\libccd\ccdQuatInvert(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-179)

Source: [quat.h:60](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L60) · [quat.h:64](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatInvert](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)


<a id="method-capi_054c48d1ee8a64c6"></a>
## `ccdQuatInvert2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@ccd_quat_t` | Destination quaternion for the inverse of src. † |
| `src` | `@const_ccd_quat_t` | Source quaternion to invert. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline int`.

**Call shape [`ccdQuatInvert2`](../geo.lm2#L1533):**

```lm2
geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-194)

Source: [quat.h:65](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatInvert2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)


<a id="method-capi_c79d0e55fd6915da"></a>
## `ccdQuatLen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_ccd_quat_t` | Input quaternion whose norm is measured or whose rotation is applied to v. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdQuatLen`](../geo.lm2#L1744):**

```lm2
geo\collision\libccd\ccdQuatLen(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-87)

Source: [quat.h:37](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatLen](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)


<a id="method-capi_e203008ee5d99d0c"></a>
## `ccdQuatLen2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_ccd_quat_t` | Input quaternion whose norm is measured or whose rotation is applied to v. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )
```

* INLINES ***

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdQuatLen2`](../geo.lm2#L1750):**

```lm2
geo\collision\libccd\ccdQuatLen2(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-75)

Source: [quat.h:74](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L74) · [quat.h:36](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatLen2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)


<a id="method-capi_f253d37051c5c50e"></a>
## `ccdQuatMul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Quaternion modified in place by inversion, normalization, scaling or right multiplication by q2. † |
| `q2` | `@const_ccd_quat_t` | Right quaternion factor in q = q*q2. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )
```

q = q * q2

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatMul`](../geo.lm2#L1556):**

```lm2
geo\collision\libccd\ccdQuatMul(input_q input_q2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-151)

Source: [quat.h:49](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L49) · [quat.h:52](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatMul](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)


<a id="method-capi_42616380d128f77b"></a>
## `ccdQuatMul2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Destination quaternion receiving the supplied components, axis-angle rotation or product a*b. † |
| `a` | `@const_ccd_quat_t` | Left (a) or right (b) factor of the quaternion product a*b. † |
| `b` | `@const_ccd_quat_t` | Left (a) or right (b) factor of the quaternion product a*b. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )
```

q = a * b

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatMul2`](../geo.lm2#L1571):**

```lm2
geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-158)

Source: [quat.h:54](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L54) · [quat.h:57](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatMul2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)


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

**Call shape [`ccdQuatNormalize`](../geo.lm2#L1723):**

```lm2
geo\collision\libccd\ccdQuatNormalize(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-106)

Source: [quat.h:42](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatNormalize](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)


<a id="method-capi_8bc38776e0e76ce2"></a>
## `ccdQuatRotVec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Vector rotated in place by q. † |
| `q` | `@const_ccd_quat_t` | Input quaternion whose norm is measured or whose rotation is applied to v. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )
```

Rotate vector v by quaternion q.

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatRotVec`](../geo.lm2#L1613):**

```lm2
geo\collision\libccd\ccdQuatRotVec(input_v input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-200)

Source: [quat.h:68](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L68) · [quat.h:71](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatRotVec](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)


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

**Call shape [`ccdQuatScale`](../geo.lm2#L1489):**

```lm2
geo\collision\libccd\ccdQuatScale(input_q input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-144)

Source: [quat.h:47](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatScale](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)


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

**Call shape [`ccdQuatSet`](../geo.lm2#L1507):**

```lm2
geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-92)

Source: [quat.h:39](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatSet](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)


<a id="method-capi_93240ac296a61c3b"></a>
## `ccdQuatSetAngleAxis`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@ccd_quat_t` | Destination quaternion receiving the supplied components, axis-angle rotation or product a*b. † |
| `angle` | `ccd_real_t` | Rotation angle in radians. † |
| `axis` | `@const_ccd_vec3_t` | Axis vector defining the rotation. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )
```

**Native result:** `_ccd_inline void`.

**Call shape [`ccdQuatSetAngleAxis`](../geo.lm2#L1521):**

```lm2
geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [quat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-116)

Source: [quat.h:44](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatSetAngleAxis](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)


<a id="method-capi_2c82d3cdedfa1202"></a>
## `ccdSign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `ccd_real_t` | Real value tested for near-zero magnitude or numerical sign. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdSign ( ccd_real_t val )
```

Returns sign of value.

**Native result:** `_ccd_inline int`.

**Call shape [`ccdSign`](../geo.lm2#L1345):**

```lm2
geo\collision\libccd\ccdSign(input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-206)

Source: [vec3.h:105](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L105) · [vec3.h:106](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdSign](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)


<a id="method-capi_65a3968744a01d79"></a>
## `ccdVec3Add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector updated by adding w, subtracting w, or copying w, respectively. † |
| `w` | `@const_ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

Adds coordinates of vector w to vector v. v = v + w

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Add`](../geo.lm2#L1626):**

```lm2
geo\collision\libccd\ccdVec3Add(input_v input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-299)

Source: [vec3.h:151](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L151) · [vec3.h:154](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Add](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)


<a id="method-capi_61e04c44a0b49cee"></a>
## `ccdVec3Copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector updated by adding w, subtracting w, or copying w, respectively. † |
| `w` | `@const_ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

v = w

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Copy`](../geo.lm2#L1633):**

```lm2
geo\collision\libccd\ccdVec3Copy(input_v input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-281)

Source: [vec3.h:141](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L141) · [vec3.h:144](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Copy](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)


<a id="method-capi_c4ca968e6236c1df"></a>
## `ccdVec3Cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Destination vector receiving a cross b. † |
| `a` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Cross product: d = a x b.

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Cross`](../geo.lm2#L1655):**

```lm2
geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-329)

Source: [vec3.h:177](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L177) · [vec3.h:180](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Cross](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)


<a id="method-capi_327f50326bad13d0"></a>
## `ccdVec3Dist2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Returns distance between a and b.

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Dist2`](../geo.lm2#L1763):**

```lm2
geo\collision\libccd\ccdVec3Dist2(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-267)

Source: [vec3.h:133](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L133) · [vec3.h:136](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Dist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)


<a id="method-capi_9ba547e077fffd17"></a>
## `ccdVec3Dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Dot product of two vectors.

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Dot`](../geo.lm2#L1770):**

```lm2
geo\collision\libccd\ccdVec3Dot(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-319)

Source: [vec3.h:172](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L172) · [vec3.h:175](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Dot](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)


<a id="method-capi_9fc95c637d97b8f2"></a>
## `ccdVec3Eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |
| `b` | `@const_ccd_vec3_t` | Input three-dimensional vectors used for the scalar product, distance, comparison or cross product. † |

**LMX result type:** `ccd_inline_int`.

```c
_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Returns true if a and b equal.

**Native result:** `_ccd_inline int`.

**Call shape [`ccdVec3Eq`](../geo.lm2#L1782):**

```lm2
geo\collision\libccd\ccdVec3Eq(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-255)

Source: [vec3.h:123](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L123) · [vec3.h:126](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Eq](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)


<a id="method-capi_5109b193bd6148bd"></a>
## `ccdVec3Len2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )
```

Returns squared length of vector.

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Len2`](../geo.lm2#L1792):**

```lm2
geo\collision\libccd\ccdVec3Len2(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-262)

Source: [vec3.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L128) · [vec3.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Len2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)


<a id="method-capi_37658ec0b8f4e19a"></a>
## `ccdVec3Normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Vector scaled in place or normalized to unit length. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Normalize ( ccd_vec3_t * d )
```

Normalizes given vector to unit length.

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Normalize`](../geo.lm2#L1734):**

```lm2
geo\collision\libccd\ccdVec3Normalize(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-313)

Source: [vec3.h:166](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L166) · [vec3.h:169](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Normalize](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)


<a id="method-capi_3a8687f038a297c4"></a>
## `ccdVec3PointSegmentDist2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `P` | `@const_ccd_vec3_t` | Point whose squared distance to the segment or triangle is measured. † |
| `a` | `@const_ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `b` | `@const_ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `witness` | `@ccd_vec3_t` | Destination for the closest point on the segment or triangle. † |

**LMX result type:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )
```

Returns distance^2 of point P to segment ab. If witness is non-NULL it is filled with coordinates of point from which was computed distance to point P.

**Native result:** `ccd_real_t`.

**Call shape [`ccdVec3PointSegmentDist2`](../geo.lm2#L1707):**

```lm2
geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vec3.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-130)

Source: [vec3.h:183](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L183) · [vec3.h:188](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3PointSegmentDist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)


<a id="method-capi_ebb5b32ca7e38679"></a>
## `ccdVec3PointTriDist2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `P` | `@const_ccd_vec3_t` | Point whose squared distance to the segment or triangle is measured. † |
| `a` | `@const_ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `b` | `@const_ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `c` | `@const_ccd_vec3_t` | Endpoint of the segment or vertex of the triangle used for the distance query. † |
| `witness` | `@ccd_vec3_t` | Destination for the closest point on the segment or triangle. † |

**LMX result type:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )
```

Returns distance^2 of point P from triangle formed by triplet a, b, c. If witness vector is provided it is filled with coordinates of point from which was computed distance to point P.

**Native result:** `ccd_real_t`.

**Call shape [`ccdVec3PointTriDist2`](../geo.lm2#L1689):**

```lm2
geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vec3.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-137)

Source: [vec3.h:193](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L193) · [vec3.h:198](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3PointTriDist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)


<a id="method-capi_01c6a315019a2b31"></a>
## `ccdVec3Scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Vector scaled in place or normalized to unit length. † |
| `k` | `ccd_real_t` | Scalar multiplier applied to every component. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Scale ( ccd_vec3_t * d , ccd_real_t k )
```

d = d * k;

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Scale`](../geo.lm2#L1584):**

```lm2
geo\collision\libccd\ccdVec3Scale(input_d input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-306)

Source: [vec3.h:161](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L161) · [vec3.h:164](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Scale](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)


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

**Call shape [`ccdVec3Set`](../geo.lm2#L1600):**

```lm2
geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-274)

Source: [vec3.h:139](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Set](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)


<a id="method-capi_4bbf79f8cdcee0c5"></a>
## `ccdVec3Sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@ccd_vec3_t` | Destination vector updated by adding w, subtracting w, or copying w, respectively. † |
| `w` | `@const_ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

Substracts coordinates of vector w from vector v. v = v - w

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Sub`](../geo.lm2#L1640):**

```lm2
geo\collision\libccd\ccdVec3Sub(input_v input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-286)

Source: [vec3.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L146) · [vec3.h:149](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Sub](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)


<a id="method-capi_f885b45c72994398"></a>
## `ccdVec3Sub2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@ccd_vec3_t` | Destination vector receiving v minus w. † |
| `v` | `@const_ccd_vec3_t` | Minuend vector in v minus w. † |
| `w` | `@const_ccd_vec3_t` | Source vector used as the addend, subtrahend or copied value. † |

**LMX result type:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )
```

d = v - w

**Native result:** `_ccd_inline void`.

**Call shape [`ccdVec3Sub2`](../geo.lm2#L1669):**

```lm2
geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-292)

Source: [vec3.h:156](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L156) · [vec3.h:159](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Sub2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)


<a id="method-capi_d58b5c578838b73b"></a>
## `ccdVec3X`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3X`](../geo.lm2#L1797):**

```lm2
geo\collision\libccd\ccdVec3X(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-240)

Source: [vec3.h:119](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3X](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)


<a id="method-capi_a95d6466c4e2de16"></a>
## `ccdVec3Y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Y`](../geo.lm2#L1802):**

```lm2
geo\collision\libccd\ccdVec3Y(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-245)

Source: [vec3.h:120](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Y](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)


<a id="method-capi_c6ff774bbae17ca2"></a>
## `ccdVec3Z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Three-component vector whose selected coordinate or squared norm is read. † |

**LMX result type:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape [`ccdVec3Z`](../geo.lm2#L1807):**

```lm2
geo\collision\libccd\ccdVec3Z(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vec3.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-250)

Source: [vec3.h:121](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Z](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)
