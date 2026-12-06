# text_hash_extra:libccd — method reference

Pinned source version: `2.0 in upstream CMake; pinned upstream commit`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_18caf5ebfbf9e9b5"></a>
## `ccdEq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `ccd_real_t` | Parameter of the source C declaration. |
| `b` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdEq ( ccd_real_t a , ccd_real_t b )
```

Returns true if a and b equal. *

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdEq(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:109](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L109) · [vec3.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)


<a id="method-capi_918d28002d0c9ea3"></a>
## `ccdFirstDirDefault`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `o1` | `const void *` | Parameter of the source C declaration. |
| `o2` | `const void *` | Parameter of the source C declaration. |
| `dir` | `ccd_vec3_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )
```

Default first direction.

**Native result:** `void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdFirstDirDefault(o1 := input_o1; o2 := input_o2; dir := input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ccd.h:72](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L72) · [ccd.h:75](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)


<a id="method-capi_6bc0a889cada71cd"></a>
## `ccdGJKIntersect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj1` | `const void *` | Parameter of the source C declaration. |
| `obj2` | `const void *` | Parameter of the source C declaration. |
| `ccd` | `const ccd_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

Returns true if two given objects interest.

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdGJKIntersect(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ccd.h:93](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L93) · [ccd.h:96](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)


<a id="method-capi_644b2984617de276"></a>
## `ccdGJKPenetration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj1` | `const void *` | Parameter of the source C declaration. |
| `obj2` | `const void *` | Parameter of the source C declaration. |
| `ccd` | `const ccd_t *` | Parameter of the source C declaration. |
| `depth` | `ccd_real_t *` | Parameter of the source C declaration. |
| `dir` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `pos` | `ccd_vec3_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\collision\libccd\ccdGJKPenetration(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd; depth := input_depth; dir := input_dir; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ccd.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L110) · [ccd.h:124](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)


<a id="method-capi_0eed090aaae55860"></a>
## `ccdGJKSeparate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj1` | `const void *` | Parameter of the source C declaration. |
| `obj2` | `const void *` | Parameter of the source C declaration. |
| `ccd` | `const ccd_t *` | Parameter of the source C declaration. |
| `sep` | `ccd_vec3_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )
```

This function computes separation vector of two objects. Separation vector is minimal translation of obj2 to get obj1 and obj2 speparated (without intersection). Returns 0 if obj1 and obj2 intersect and sep is filled with translation vector. If obj1 and obj2 don't intersect -1 is returned. If memory allocation fails -2 is returned.

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdGJKSeparate(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd; sep := input_sep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ccd.h:99](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L99) · [ccd.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)


<a id="method-capi_ffea12cdf4f1104c"></a>
## `ccdIsZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `val` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdIsZero ( ccd_real_t val )
```

Returns true if val is zero. *

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdIsZero(val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L107) · [vec3.h:108](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)


<a id="method-capi_ebb31df8d0febb52"></a>
## `ccdMPRIntersect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj1` | `const void *` | Parameter of the source C declaration. |
| `obj2` | `const void *` | Parameter of the source C declaration. |
| `ccd` | `const ccd_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

Returns true if two given objects intersect - MPR algorithm is used.

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdMPRIntersect(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ccd.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L128) · [ccd.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)


<a id="method-capi_4c3090e68d08eb34"></a>
## `ccdMPRPenetration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj1` | `const void *` | Parameter of the source C declaration. |
| `obj2` | `const void *` | Parameter of the source C declaration. |
| `ccd` | `const ccd_t *` | Parameter of the source C declaration. |
| `depth` | `ccd_real_t *` | Parameter of the source C declaration. |
| `dir` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `pos` | `ccd_vec3_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned, i.e. if obj2 is translated by computed depth in resulting direction obj1 and obj2 would have touching contact. Position is point in global coordinates where force should take a place.

Minkowski Portal Refinement algorithm is used (MPR, a.k.a. XenoCollide,
see Game Programming Gem 7).

Returns 0 if obj1 and obj2 intersect, otherwise -1 is returned.

**Native result:** `int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdMPRPenetration(obj1 := input_obj1; obj2 := input_obj2; ccd := input_ccd; depth := input_depth; dir := input_dir; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ccd.h:134](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L134) · [ccd.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)


<a id="method-capi_2c9f763769c345de"></a>
## `ccdQuatCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `src` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatCopy(dest := input_dest; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:40](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b9683dbd9ca0f47"></a>
## `ccdQuatInvert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdQuatInvert ( ccd_quat_t * q )
```

Inverts quaternion. Returns 0 on success.

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatInvert(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:60](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L60) · [quat.h:64](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)


<a id="method-capi_054c48d1ee8a64c6"></a>
## `ccdQuatInvert2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `src` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatInvert2(dest := input_dest; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:65](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c79d0e55fd6915da"></a>
## `ccdQuatLen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatLen(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:37](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e203008ee5d99d0c"></a>
## `ccdQuatLen2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )
```

* INLINES ***

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatLen2(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:74](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L74) · [quat.h:36](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)


<a id="method-capi_f253d37051c5c50e"></a>
## `ccdQuatMul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `q2` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )
```

q = q * q2

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatMul(q := input_q; q2 := input_q2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:49](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L49) · [quat.h:52](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)


<a id="method-capi_42616380d128f77b"></a>
## `ccdQuatMul2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `a` | `const ccd_quat_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )
```

q = a * b

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatMul2(q := input_q; a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:54](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L54) · [quat.h:57](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)


<a id="method-capi_042eaebb961b52b5"></a>
## `ccdQuatNormalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdQuatNormalize ( ccd_quat_t * q )
```

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatNormalize(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:42](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bc38776e0e76ce2"></a>
## `ccdQuatRotVec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `q` | `const ccd_quat_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )
```

Rotate vector v by quaternion q.

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatRotVec(v := input_v; q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:68](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L68) · [quat.h:71](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)


<a id="method-capi_ff68009124284565"></a>
## `ccdQuatScale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `k` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatScale ( ccd_quat_t * q , ccd_real_t k )
```

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatScale(q := input_q; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:47](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41007660bc3a0e29"></a>
## `ccdQuatSet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `x` | `ccd_real_t` | Parameter of the source C declaration. |
| `y` | `ccd_real_t` | Parameter of the source C declaration. |
| `z` | `ccd_real_t` | Parameter of the source C declaration. |
| `w` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatSet ( ccd_quat_t * q , ccd_real_t x , ccd_real_t y , ccd_real_t z , ccd_real_t w )
```

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatSet(q := input_q; x := input_x; y := input_y; z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:39](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93240ac296a61c3b"></a>
## `ccdQuatSetAngleAxis`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `ccd_quat_t *` | Parameter of the source C declaration. |
| `angle` | `ccd_real_t` | Parameter of the source C declaration. |
| `axis` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )
```

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdQuatSetAngleAxis(q := input_q; angle := input_angle; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quat.h:44](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c82d3cdedfa1202"></a>
## `ccdSign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `val` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdSign ( ccd_real_t val )
```

Returns sign of value.

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdSign(val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:105](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L105) · [vec3.h:106](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)


<a id="method-capi_65a3968744a01d79"></a>
## `ccdVec3Add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `w` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

Adds coordinates of vector w to vector v. v = v + w

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Add(v := input_v; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:151](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L151) · [vec3.h:154](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)


<a id="method-capi_61e04c44a0b49cee"></a>
## `ccdVec3Copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `w` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

v = w

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Copy(v := input_v; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:141](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L141) · [vec3.h:144](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)


<a id="method-capi_c4ca968e6236c1df"></a>
## `ccdVec3Cross`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `a` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Cross product: d = a x b.

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Cross(d := input_d; a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:177](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L177) · [vec3.h:180](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)


<a id="method-capi_327f50326bad13d0"></a>
## `ccdVec3Dist2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Returns distance between a and b.

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Dist2(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:133](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L133) · [vec3.h:136](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)


<a id="method-capi_9ba547e077fffd17"></a>
## `ccdVec3Dot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Dot product of two vectors.

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Dot(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:172](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L172) · [vec3.h:175](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)


<a id="method-capi_9fc95c637d97b8f2"></a>
## `ccdVec3Eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

Returns true if a and b equal.

**Native result:** `_ccd_inline int`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Eq(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:123](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L123) · [vec3.h:126](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)


<a id="method-capi_5109b193bd6148bd"></a>
## `ccdVec3Len2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )
```

Returns squared length of vector.

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Len2(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L128) · [vec3.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)


<a id="method-capi_37658ec0b8f4e19a"></a>
## `ccdVec3Normalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Normalize ( ccd_vec3_t * d )
```

Normalizes given vector to unit length.

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Normalize(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:166](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L166) · [vec3.h:169](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)


<a id="method-capi_3a8687f038a297c4"></a>
## `ccdVec3PointSegmentDist2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `P` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `a` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `witness` | `ccd_vec3_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )
```

Returns distance^2 of point P to segment ab. If witness is non-NULL it is filled with coordinates of point from which was computed distance to point P.

**Native result:** `ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3PointSegmentDist2(P := input_P; a := input_a; b := input_b; witness := input_witness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:183](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L183) · [vec3.h:188](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)


<a id="method-capi_ebb5b32ca7e38679"></a>
## `ccdVec3PointTriDist2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `P` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `a` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `b` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `c` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `witness` | `ccd_vec3_t *` | Parameter of the source C declaration. |

```c
CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )
```

Returns distance^2 of point P from triangle formed by triplet a, b, c. If witness vector is provided it is filled with coordinates of point from which was computed distance to point P.

**Native result:** `ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3PointTriDist2(P := input_P; a := input_a; b := input_b; c := input_c; witness := input_witness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:193](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L193) · [vec3.h:198](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)


<a id="method-capi_01c6a315019a2b31"></a>
## `ccdVec3Scale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `k` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Scale ( ccd_vec3_t * d , ccd_real_t k )
```

d = d * k;

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Scale(d := input_d; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:161](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L161) · [vec3.h:164](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)


<a id="method-capi_114136701cd97310"></a>
## `ccdVec3Set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `x` | `ccd_real_t` | Parameter of the source C declaration. |
| `y` | `ccd_real_t` | Parameter of the source C declaration. |
| `z` | `ccd_real_t` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Set ( ccd_vec3_t * v , ccd_real_t x , ccd_real_t y , ccd_real_t z )
```

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Set(v := input_v; x := input_x; y := input_y; z := input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:139](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4bbf79f8cdcee0c5"></a>
## `ccdVec3Sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `w` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

Substracts coordinates of vector w from vector v. v = v - w

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Sub(v := input_v; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L146) · [vec3.h:149](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)


<a id="method-capi_f885b45c72994398"></a>
## `ccdVec3Sub2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `ccd_vec3_t *` | Parameter of the source C declaration. |
| `v` | `const ccd_vec3_t *` | Parameter of the source C declaration. |
| `w` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )
```

d = v - w

**Native result:** `_ccd_inline void`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Sub2(d := input_d; v := input_v; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:156](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L156) · [vec3.h:159](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)


<a id="method-capi_d58b5c578838b73b"></a>
## `ccdVec3X`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3X(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:119](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a95d6466c4e2de16"></a>
## `ccdVec3Y`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Y(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:120](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6ff774bbae17ca2"></a>
## `ccdVec3Z`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const ccd_vec3_t *` | Parameter of the source C declaration. |

```c
_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )
```

**Native result:** `_ccd_inline ccd_real_t`.

**Call shape:**

```lm2
geo\collision\libccd\ccdVec3Z(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vec3.h:121](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
