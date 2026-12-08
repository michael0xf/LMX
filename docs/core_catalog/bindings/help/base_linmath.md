# base:linmath — method reference

Pinned source version: `snapshot 2022-06-19`. License: WTFPL-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a91b25f97bef8e88"></a>
## `mat4x4_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the sum a + b. † |
| `a` | `mat4x4_const` | Left matrix operand; multiplication forms a times b. † |
| `b` | `mat4x4_const` | Right matrix operand; multiplication forms a times b. † |

```c
static inline void mat4x4_add ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_add`](../math.lm2#L34409):**

```lm2
math\linear\linmath\mat4x4_add(input_M input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140)

Source: [linmath.h:140](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)


<a id="method-capi_8ccb6d15de0c0dc7"></a>
## `mat4x4_arcball`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix receiving the M rotated between the two arcball positions. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `_a` | `vec2_const` | Initial (a) or final (b) two-dimensional position projected onto the virtual trackball. † |
| `_b` | `vec2_const` | Initial (a) or final (b) two-dimensional position projected onto the virtual trackball. † |
| `s` | `float` | Multiplier for the angle between the two projected arcball positions. † |

```c
static inline void mat4x4_arcball ( mat4x4 R , mat4x4 const M , vec2 const _a , vec2 const _b , float s )
```

**Native result:** `void`.

**Call shape [`mat4x4_arcball`](../math.lm2#L34453):**

```lm2
math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576)

Source: [linmath.h:576](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_arcball](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)


<a id="method-capi_09c54dc7816ec8e4"></a>
## `mat4x4_col`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector for the selected matrix row or column. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `i` | `int` | Zero-based index of the matrix column to copy. † |

```c
static inline void mat4x4_col ( vec4 r , mat4x4 const M , int i )
```

**Native result:** `void`.

**Call shape [`mat4x4_col`](../math.lm2#L34721):**

```lm2
math\linear\linmath\mat4x4_col(input_r input_M input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125)

Source: [linmath.h:125](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_col](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)


<a id="method-capi_8dea46093a5fda1a"></a>
## `mat4x4_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the copy of N. † |
| `N` | `mat4x4_const` | Source matrix to copy or transpose. † |

```c
static inline void mat4x4_dup ( mat4x4 M , mat4x4 const N )
```

**Native result:** `void`.

**Call shape [`mat4x4_dup`](../math.lm2#L34295):**

```lm2
math\linear\linmath\mat4x4_dup(input_M input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113)

Source: [linmath.h:113](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)


<a id="method-capi_7548bf46b7a529f0"></a>
## `mat4x4_from_quat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the rotation matrix formed from q. † |
| `q` | `quat_const` | Quaternion describing the rotation or supplying the value to conjugate. † |

```c
static inline void mat4x4_from_quat ( mat4x4 M , quat const q )
```

**Native result:** `void`.

**Call shape [`mat4x4_from_quat`](../math.lm2#L34464):**

```lm2
math\linear\linmath\mat4x4_from_quat(input_M input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502)

Source: [linmath.h:502](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_from_quat](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)


<a id="method-capi_9b2da424afddb6fa"></a>
## `mat4x4_from_vec3_mul_outer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the outer product of a and b in the upper-left 3-by-3 block. † |
| `a` | `vec3_const` | Three-component vector operand of the outer product. † |
| `b` | `vec3_const` | Three-component vector operand of the outer product. † |

```c
static inline void mat4x4_from_vec3_mul_outer ( mat4x4 M , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_from_vec3_mul_outer`](../math.lm2#L34477):**

```lm2
math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202)

Source: [linmath.h:202](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_from_vec3_mul_outer](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)


<a id="method-capi_c977f362f4cc7b41"></a>
## `mat4x4_frustum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the perspective projection matrix for the supplied clipping planes. † |
| `l` | `float` | Position of the left clipping plane. † |
| `r` | `float` | Position of the right clipping plane. † |
| `b` | `float` | Position of the bottom clipping plane. † |
| `t` | `float` | Position of the top clipping plane. † |
| `n` | `float` | Position of the near clipping plane. † |
| `f` | `float` | Position of the far clipping plane. † |

```c
static inline void mat4x4_frustum ( mat4x4 M , float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Call shape [`mat4x4_frustum`](../math.lm2#L34273):**

```lm2
math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342)

Source: [linmath.h:342](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_frustum](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)


<a id="method-capi_8afa026c8a3953bb"></a>
## `mat4x4_identity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the 4-by-4 identity matrix. † |

```c
static inline void mat4x4_identity ( mat4x4 M )
```

**Native result:** `void`.

**Call shape [`mat4x4_identity`](../math.lm2#L34196):**

```lm2
math\linear\linmath\mat4x4_identity(input_M)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106)

Source: [linmath.h:106](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_identity](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)


<a id="method-capi_dd82e666a6bd6b54"></a>
## `mat4x4_invert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `mat4x4` | Destination matrix receiving the inverse of M. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |

```c
static inline void mat4x4_invert ( mat4x4 T , mat4x4 const M )
```

**Native result:** `void`.

**Call shape [`mat4x4_invert`](../math.lm2#L34321):**

```lm2
math\linear\linmath\mat4x4_invert(input_T input_M)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278)

Source: [linmath.h:278](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_invert](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)


<a id="method-capi_6ad1151670490ac7"></a>
## `mat4x4_look_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `mat4x4` | Destination matrix receiving the view matrix defined by eye, center and up. † |
| `eye` | `vec3_const` | Camera position in the viewed coordinate system. † |
| `center` | `vec3_const` | Point toward which the camera looks. † |
| `up` | `vec3_const` | Reference upward direction used to construct the view basis. † |

```c
static inline void mat4x4_look_at ( mat4x4 m , vec3 const eye , vec3 const center , vec3 const up )
```

**Native result:** `void`.

**Call shape [`mat4x4_look_at`](../math.lm2#L34492):**

```lm2
math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400)

Source: [linmath.h:400](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_look_at](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)


<a id="method-capi_7597625fb04e8871"></a>
## `mat4x4_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the matrix product a times b. † |
| `a` | `mat4x4_const` | Left matrix operand; multiplication forms a times b. † |
| `b` | `mat4x4_const` | Right matrix operand; multiplication forms a times b. † |

```c
static inline void mat4x4_mul ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_mul`](../math.lm2#L34416):**

```lm2
math\linear\linmath\mat4x4_mul(input_M input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165)

Source: [linmath.h:165](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_mul](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)


<a id="method-capi_7b5a96bd2f0100e4"></a>
## `mat4x4_mul_vec4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving M times v. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `v` | `vec4_const` | Vector multiplied on the left by M. † |

```c
static inline void mat4x4_mul_vec4 ( vec4 r , mat4x4 const M , vec4 const v )
```

**Native result:** `void`.

**Call shape [`mat4x4_mul_vec4`](../math.lm2#L34741):**

```lm2
math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176)

Source: [linmath.h:176](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_mul_vec4](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)


<a id="method-capi_b1084dc8db452964"></a>
## `mat4x4_ortho`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the orthographic projection matrix for the supplied clipping planes. † |
| `l` | `float` | Position of the left clipping plane. † |
| `r` | `float` | Position of the right clipping plane. † |
| `b` | `float` | Position of the bottom clipping plane. † |
| `t` | `float` | Position of the top clipping plane. † |
| `n` | `float` | Position of the near clipping plane. † |
| `f` | `float` | Position of the far clipping plane. † |

```c
static inline void mat4x4_ortho ( mat4x4 M , float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Call shape [`mat4x4_ortho`](../math.lm2#L34284):**

```lm2
math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358)

Source: [linmath.h:358](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_ortho](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)


<a id="method-capi_6d4d0c7a2a64debd"></a>
## `mat4x4_orthonormalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix receiving the M with its three spatial basis columns orthonormalized. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |

```c
static inline void mat4x4_orthonormalize ( mat4x4 R , mat4x4 const M )
```

**Native result:** `void`.

**Call shape [`mat4x4_orthonormalize`](../math.lm2#L34311):**

```lm2
math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319)

Source: [linmath.h:319](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_orthonormalize](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)


<a id="method-capi_3faf16e0c33c8372"></a>
## `mat4x4_perspective`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `mat4x4` | Destination matrix receiving the perspective projection matrix from the field of view and aspect ratio. † |
| `y_fov` | `float` | Vertical field-of-view angle in radians. † |
| `aspect` | `float` | Viewport width divided by its height. † |
| `n` | `float` | Distance to the corresponding near (n) or far (f) clipping plane. † |
| `f` | `float` | Distance to the corresponding near (n) or far (f) clipping plane. † |

```c
static inline void mat4x4_perspective ( mat4x4 m , float y_fov , float aspect , float n , float f )
```

**Native result:** `void`.

**Call shape [`mat4x4_perspective`](../math.lm2#L34252):**

```lm2
math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374)

Source: [linmath.h:374](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_perspective](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)


<a id="method-capi_a590700f113d9380"></a>
## `mat4x4_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix receiving the M transformed by the specified axis-angle rotation. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `x` | `float` | X component of the rotation axis. † |
| `y` | `float` | Y component of the rotation axis. † |
| `z` | `float` | Z component of the rotation axis. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate ( mat4x4 R , mat4x4 const M , float x , float y , float z , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate`](../math.lm2#L34396):**

```lm2
math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208)

Source: [linmath.h:208](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)


<a id="method-capi_a778bbc83299b418"></a>
## `mat4x4_rotate_X`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mat4x4` | Destination matrix receiving the M rotated about the X axis. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate_X ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate_X`](../math.lm2#L34346):**

```lm2
math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242)

Source: [linmath.h:242](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate_X](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)


<a id="method-capi_9f9f4d15de279a44"></a>
## `mat4x4_rotate_Y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mat4x4` | Destination matrix receiving the M rotated about the Y axis. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate_Y ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate_Y`](../math.lm2#L34353):**

```lm2
math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254)

Source: [linmath.h:254](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate_Y](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)


<a id="method-capi_e789b9cc963d2cd5"></a>
## `mat4x4_rotate_Z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mat4x4` | Destination matrix receiving the M rotated about the Z axis. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate_Z ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate_Z`](../math.lm2#L34360):**

```lm2
math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266)

Source: [linmath.h:266](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate_Z](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)


<a id="method-capi_2a297bc79c9925f4"></a>
## `mat4x4_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector for the selected matrix row or column. † |
| `M` | `mat4x4_const` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `i` | `int` | Zero-based index of the matrix row to copy. † |

```c
static inline void mat4x4_row ( vec4 r , mat4x4 const M , int i )
```

**Native result:** `void`.

**Call shape [`mat4x4_row`](../math.lm2#L34728):**

```lm2
math\linear\linmath\mat4x4_row(input_r input_M input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119)

Source: [linmath.h:119](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_row](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)


<a id="method-capi_e83854fb6389a433"></a>
## `mat4x4_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the matrix a multiplied by k. † |
| `a` | `mat4x4_const` | Source matrix whose columns are scaled into the destination. † |
| `k` | `float` | Scalar factor multiplying every matrix element. † |

```c
static inline void mat4x4_scale ( mat4x4 M , mat4x4 const a , float k )
```

**Native result:** `void`.

**Call shape [`mat4x4_scale`](../math.lm2#L34334):**

```lm2
math\linear\linmath\mat4x4_scale(input_M input_a input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152)

Source: [linmath.h:152](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)


<a id="method-capi_7dbff20d15e52dc9"></a>
## `mat4x4_scale_aniso`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the matrix a with its first three columns scaled by x, y and z. † |
| `a` | `mat4x4_const` | Source matrix whose columns are scaled into the destination. † |
| `x` | `float` | Scale factor for the X basis column. † |
| `y` | `float` | Scale factor for the Y basis column. † |
| `z` | `float` | Scale factor for the Z basis column. † |

```c
static inline void mat4x4_scale_aniso ( mat4x4 M , mat4x4 const a , float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`mat4x4_scale_aniso`](../math.lm2#L34377):**

```lm2
math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158)

Source: [linmath.h:158](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_scale_aniso](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)


<a id="method-capi_73a57e9e7bcc3072"></a>
## `mat4x4_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the difference a - b. † |
| `a` | `mat4x4_const` | Left matrix operand; multiplication forms a times b. † |
| `b` | `mat4x4_const` | Right matrix operand; multiplication forms a times b. † |

```c
static inline void mat4x4_sub ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_sub`](../math.lm2#L34423):**

```lm2
math\linear\linmath\mat4x4_sub(input_M input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146)

Source: [linmath.h:146](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)


<a id="method-capi_6fad30afe3ef34b2"></a>
## `mat4x4_translate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `mat4x4` | Destination matrix receiving the translation matrix for x, y, z. † |
| `x` | `float` | Translation distance along the X axis. † |
| `y` | `float` | Translation distance along the Y axis. † |
| `z` | `float` | Translation distance along the Z axis. † |

```c
static inline void mat4x4_translate ( mat4x4 T , float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`mat4x4_translate`](../math.lm2#L34235):**

```lm2
math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185)

Source: [linmath.h:185](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_translate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)


<a id="method-capi_eb22c9b9f7de5934"></a>
## `mat4x4_translate_in_place`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Existing matrix whose translation column is updated using its current basis. † |
| `x` | `float` | Translation distance along the X axis. † |
| `y` | `float` | Translation distance along the Y axis. † |
| `z` | `float` | Translation distance along the Z axis. † |

```c
static inline void mat4x4_translate_in_place ( mat4x4 M , float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`mat4x4_translate_in_place`](../math.lm2#L34221):**

```lm2
math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192)

Source: [linmath.h:192](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_translate_in_place](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)


<a id="method-capi_8468552a2a3fa44b"></a>
## `mat4x4_transpose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the transpose of N. † |
| `N` | `mat4x4_const` | Source matrix to copy or transpose. † |

```c
static inline void mat4x4_transpose ( mat4x4 M , mat4x4 const N )
```

**Native result:** `void`.

**Call shape [`mat4x4_transpose`](../math.lm2#L34301):**

```lm2
math\linear\linmath\mat4x4_transpose(input_M input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131)

Source: [linmath.h:131](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_transpose](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)


<a id="method-capi_eb29e7bbed411826"></a>
## `mat4x4o_mul_quat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix for the quaternion-rotated orthogonal basis. † |
| `M` | `mat4x4_const` | Orthogonal source matrix whose spatial columns are rotated by q. † |
| `q` | `quat_const` | Quaternion describing the rotation or supplying the value to conjugate. † |

```c
static inline void mat4x4o_mul_quat ( mat4x4 R , mat4x4 const M , quat const q )
```

**Native result:** `void`.

**Call shape [`mat4x4o_mul_quat`](../math.lm2#L34436):**

```lm2
math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532)

Source: [linmath.h:532](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4o_mul_quat](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)


<a id="method-capi_0c6ed2899402f2dd"></a>
## `quat_conj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `quat` | Destination quaternion receiving the conjugate of q. † |
| `q` | `quat_const` | Quaternion describing the rotation or supplying the value to conjugate. † |

```c
static inline void quat_conj ( quat r , quat const q )
```

**Native result:** `void`.

**Call shape [`quat_conj`](../math.lm2#L34527):**

```lm2
math\linear\linmath\quat_conj(input_r input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467)

Source: [linmath.h:467](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_conj](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)


<a id="method-capi_3ac1e07691cec9fe"></a>
## `quat_from_mat4x4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `quat` | Destination quaternion extracted from the rotation part of M. † |
| `M` | `mat4x4_const` | Matrix whose rotational 3-by-3 block is converted to a quaternion. † |

```c
static inline void quat_from_mat4x4 ( quat q , mat4x4 const M )
```

**Native result:** `void`.

**Call shape [`quat_from_mat4x4`](../math.lm2#L34516):**

```lm2
math\linear\linmath\quat_from_mat4x4(input_q input_M)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546)

Source: [linmath.h:546](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_from_mat4x4](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)


<a id="method-capi_8bcc1fee37f014fc"></a>
## `quat_identity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `quat` | Destination quaternion receiving the identity rotation (0,0,0,1). † |

```c
static inline void quat_identity ( quat q )
```

**Native result:** `void`.

**Call shape [`quat_identity`](../math.lm2#L34847):**

```lm2
math\linear\linmath\quat_identity(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449)

Source: [linmath.h:449](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_identity](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)


<a id="method-capi_820f9701500fc647"></a>
## `quat_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `quat` | Destination quaternion receiving the Hamilton product p times q. † |
| `p` | `quat_const` | Quaternion operand of the ordered Hamilton product p times q. † |
| `q` | `quat_const` | Quaternion operand of the ordered Hamilton product p times q. † |

```c
static inline void quat_mul ( quat r , quat const p , quat const q )
```

**Native result:** `void`.

**Call shape [`quat_mul`](../math.lm2#L34540):**

```lm2
math\linear\linmath\quat_mul(input_r input_p input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454)

Source: [linmath.h:454](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_mul](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)


<a id="method-capi_2dbf83450b655fa5"></a>
## `quat_mul_vec3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving v rotated by q. † |
| `q` | `quat_const` | Quaternion describing the rotation or supplying the value to conjugate. † |
| `v` | `vec3_const` | Three-dimensional vector to rotate by q. † |

```c
static inline void quat_mul_vec3 ( vec3 r , quat const q , vec3 const v )
```

**Native result:** `void`.

**Call shape [`quat_mul_vec3`](../math.lm2#L34621):**

```lm2
math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482)

Source: [linmath.h:482](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_mul_vec3](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)


<a id="method-capi_6ddda6f6d81b91bc"></a>
## `quat_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `quat` | Destination quaternion constructed from the axis and angle. † |
| `angle` | `float` | Rotation angle in radians. † |
| `axis` | `vec3_const` | Rotation axis; this implementation normalizes it before constructing the quaternion. † |

```c
static inline void quat_rotate ( quat r , float angle , vec3 const axis )
```

**Native result:** `void`.

**Call shape [`quat_rotate`](../math.lm2#L34505):**

```lm2
math\linear\linmath\quat_rotate(input_r input_angle input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474)

Source: [linmath.h:474](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: quat_rotate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)


<a id="method-capi_7c57a17e3e2a4640"></a>
## `vec2_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise sum a + b. † |
| `a` | `vec2_const` | First vector operand of the componentwise addition. † |
| `b` | `vec2_const` | Second vector operand of the componentwise addition. † |

```c
static inline void vec2_add ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_add`](../math.lm2#L34587):**

```lm2
math\linear\linmath\vec2_add(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_816ed4ecb7343a99"></a>
## `vec2_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving a copy of src. † |
| `src` | `vec2_const` | Source vector copied component by component. † |

```c
static inline void vec2_dup ( vec2 r , vec2 const src )
```

**Native result:** `void`.

**Call shape [`vec2_dup`](../math.lm2#L34551):**

```lm2
math\linear\linmath\vec2_dup(input_r input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_5c0df10b87cda4a9"></a>
## `vec2_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `vec2_const` | Vector whose Euclidean length is measured or used for normalization. † |

**LMX result type:** `float`.

```c
static inline float vec2_len ( vec2 const v )
```

**Native result:** `float`.

**Call shape [`vec2_len`](../math.lm2#L34898):**

```lm2
math\linear\linmath\vec2_len(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_6fe99029c7aadc88"></a>
## `vec2_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise maximum of a and b. † |
| `a` | `vec2_const` | First vector operand of the componentwise maximum. † |
| `b` | `vec2_const` | Second vector operand of the componentwise maximum. † |

```c
static inline void vec2_max ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_max`](../math.lm2#L34594):**

```lm2
math\linear\linmath\vec2_max(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_4526a73f6e67a342"></a>
## `vec2_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise minimum of a and b. † |
| `a` | `vec2_const` | First vector operand of the componentwise minimum. † |
| `b` | `vec2_const` | Second vector operand of the componentwise minimum. † |

```c
static inline void vec2_min ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_min`](../math.lm2#L34601):**

```lm2
math\linear\linmath\vec2_min(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_bef171615258660d"></a>
## `vec2_mul_inner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `vec2_const` | First vector operand of the scalar product. † |
| `b` | `vec2_const` | Second vector operand of the scalar product. † |

**LMX result type:** `float`.

```c
static inline float vec2_mul_inner ( vec2 const a , vec2 const b )
```

**Native result:** `float`.

**Call shape [`vec2_mul_inner`](../math.lm2#L34889):**

```lm2
math\linear\linmath\vec2_mul_inner(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_36efb80671c9a764"></a>
## `vec2_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving v divided by its Euclidean length. † |
| `v` | `vec2_const` | Vector whose Euclidean length is measured or used for normalization. † |

```c
static inline void vec2_norm ( vec2 r , vec2 const v )
```

**Native result:** `void`.

**Call shape [`vec2_norm`](../math.lm2#L34561):**

```lm2
math\linear\linmath\vec2_norm(input_r input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_39048a8e9f420dac"></a>
## `vec2_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving vector v multiplied by scalar s. † |
| `v` | `vec2_const` | Vector whose components are multiplied by s. † |
| `s` | `const_float` | Scalar multiplier applied to every component of v. † |

```c
static inline void vec2_scale ( vec2 r , vec2 const v , float const s )
```

**Native result:** `void`.

**Call shape [`vec2_scale`](../math.lm2#L34574):**

```lm2
math\linear\linmath\vec2_scale(input_r input_v input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_bb351ab02faf5012"></a>
## `vec2_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise difference a - b. † |
| `a` | `vec2_const` | First vector operand of the componentwise subtraction. † |
| `b` | `vec2_const` | Second vector operand of the componentwise subtraction. † |

```c
static inline void vec2_sub ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_sub`](../math.lm2#L34608):**

```lm2
math\linear\linmath\vec2_sub(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_8837e9f7a560dfec"></a>
## `vec3_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise sum a + b. † |
| `a` | `vec3_const` | First vector operand of the componentwise addition. † |
| `b` | `vec3_const` | Second vector operand of the componentwise addition. † |

```c
static inline void vec3_add ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_add`](../math.lm2#L34668):**

```lm2
math\linear\linmath\vec3_add(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_a86acfcb885e9437"></a>
## `vec3_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving a copy of src. † |
| `src` | `vec3_const` | Source vector copied component by component. † |

```c
static inline void vec3_dup ( vec3 r , vec3 const src )
```

**Native result:** `void`.

**Call shape [`vec3_dup`](../math.lm2#L34632):**

```lm2
math\linear\linmath\vec3_dup(input_r input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_42d5cad74d4b3777"></a>
## `vec3_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `vec3_const` | Vector whose Euclidean length is measured or used for normalization. † |

**LMX result type:** `float`.

```c
static inline float vec3_len ( vec3 const v )
```

**Native result:** `float`.

**Call shape [`vec3_len`](../math.lm2#L34939):**

```lm2
math\linear\linmath\vec3_len(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_125370c9e087d9bb"></a>
## `vec3_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise maximum of a and b. † |
| `a` | `vec3_const` | First vector operand of the componentwise maximum. † |
| `b` | `vec3_const` | Second vector operand of the componentwise maximum. † |

```c
static inline void vec3_max ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_max`](../math.lm2#L34675):**

```lm2
math\linear\linmath\vec3_max(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_cc37153428952ed4"></a>
## `vec3_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise minimum of a and b. † |
| `a` | `vec3_const` | First vector operand of the componentwise minimum. † |
| `b` | `vec3_const` | Second vector operand of the componentwise minimum. † |

```c
static inline void vec3_min ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_min`](../math.lm2#L34682):**

```lm2
math\linear\linmath\vec3_min(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_c2c0d25870ffffef"></a>
## `vec3_mul_cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving cross product of the first three components of a and b. † |
| `a` | `vec3_const` | First vector operand of the cross product. † |
| `b` | `vec3_const` | Second vector operand of the cross product. † |

```c
static inline void vec3_mul_cross ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_mul_cross`](../math.lm2#L34689):**

```lm2
math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74)

Source: [linmath.h:74](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_mul_cross](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)


<a id="method-capi_02d076ab6e28e8e5"></a>
## `vec3_mul_inner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `vec3_const` | First vector operand of the scalar product. † |
| `b` | `vec3_const` | Second vector operand of the scalar product. † |

**LMX result type:** `float`.

```c
static inline float vec3_mul_inner ( vec3 const a , vec3 const b )
```

**Native result:** `float`.

**Call shape [`vec3_mul_inner`](../math.lm2#L34930):**

```lm2
math\linear\linmath\vec3_mul_inner(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_d08e79c165afb3f4"></a>
## `vec3_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving v divided by its Euclidean length. † |
| `v` | `vec3_const` | Vector whose Euclidean length is measured or used for normalization. † |

```c
static inline void vec3_norm ( vec3 r , vec3 const v )
```

**Native result:** `void`.

**Call shape [`vec3_norm`](../math.lm2#L34642):**

```lm2
math\linear\linmath\vec3_norm(input_r input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_763aa2eac7af0f53"></a>
## `vec3_reflect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving v - 2 dot(v,n) n. † |
| `v` | `vec3_const` | Incident vector in the reflection formula v - 2 dot(v,n) n. † |
| `n` | `vec3_const` | Surface normal used by the reflection formula; the function does not normalize it. † |

```c
static inline void vec3_reflect ( vec3 r , vec3 const v , vec3 const n )
```

**Native result:** `void`.

**Call shape [`vec3_reflect`](../math.lm2#L34708):**

```lm2
math\linear\linmath\vec3_reflect(input_r input_v input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81)

Source: [linmath.h:81](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_reflect](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)


<a id="method-capi_47a40462dc5b626b"></a>
## `vec3_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving vector v multiplied by scalar s. † |
| `v` | `vec3_const` | Vector whose components are multiplied by s. † |
| `s` | `const_float` | Scalar multiplier applied to every component of v. † |

```c
static inline void vec3_scale ( vec3 r , vec3 const v , float const s )
```

**Native result:** `void`.

**Call shape [`vec3_scale`](../math.lm2#L34655):**

```lm2
math\linear\linmath\vec3_scale(input_r input_v input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_70258d73d1786e94"></a>
## `vec3_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise difference a - b. † |
| `a` | `vec3_const` | First vector operand of the componentwise subtraction. † |
| `b` | `vec3_const` | Second vector operand of the componentwise subtraction. † |

```c
static inline void vec3_sub ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_sub`](../math.lm2#L34696):**

```lm2
math\linear\linmath\vec3_sub(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_1054cdafabdcde67"></a>
## `vec4_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise sum a + b. † |
| `a` | `vec4_const` | First vector operand of the componentwise addition. † |
| `b` | `vec4_const` | Second vector operand of the componentwise addition. † |

```c
static inline void vec4_add ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_add`](../math.lm2#L34788):**

```lm2
math\linear\linmath\vec4_add(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_592e2f3698f98abf"></a>
## `vec4_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving a copy of src. † |
| `src` | `vec4_const` | Source vector copied component by component. † |

```c
static inline void vec4_dup ( vec4 r , vec4 const src )
```

**Native result:** `void`.

**Call shape [`vec4_dup`](../math.lm2#L34752):**

```lm2
math\linear\linmath\vec4_dup(input_r input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_fb32102f2f826c46"></a>
## `vec4_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `vec4_const` | Vector whose Euclidean length is measured or used for normalization. † |

**LMX result type:** `float`.

```c
static inline float vec4_len ( vec4 const v )
```

**Native result:** `float`.

**Call shape [`vec4_len`](../math.lm2#L34980):**

```lm2
math\linear\linmath\vec4_len(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_c2577f0dc927051e"></a>
## `vec4_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise maximum of a and b. † |
| `a` | `vec4_const` | First vector operand of the componentwise maximum. † |
| `b` | `vec4_const` | Second vector operand of the componentwise maximum. † |

```c
static inline void vec4_max ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_max`](../math.lm2#L34795):**

```lm2
math\linear\linmath\vec4_max(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_390b861e222afb84"></a>
## `vec4_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise minimum of a and b. † |
| `a` | `vec4_const` | First vector operand of the componentwise minimum. † |
| `b` | `vec4_const` | Second vector operand of the componentwise minimum. † |

```c
static inline void vec4_min ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_min`](../math.lm2#L34802):**

```lm2
math\linear\linmath\vec4_min(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_2e7fc4260d3a971f"></a>
## `vec4_mul_cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving cross product of the first three components of a and b. † |
| `a` | `vec4_const` | First vector operand of the cross product. † |
| `b` | `vec4_const` | Second vector operand of the cross product. † |

```c
static inline void vec4_mul_cross ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_mul_cross`](../math.lm2#L34809):**

```lm2
math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89)

Source: [linmath.h:89](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_mul_cross](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)


<a id="method-capi_9b1fb88d351e0ac6"></a>
## `vec4_mul_inner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `vec4_const` | First vector operand of the scalar product. † |
| `b` | `vec4_const` | Second vector operand of the scalar product. † |

**LMX result type:** `float`.

```c
static inline float vec4_mul_inner ( vec4 const a , vec4 const b )
```

**Native result:** `float`.

**Call shape [`vec4_mul_inner`](../math.lm2#L34971):**

```lm2
math\linear\linmath\vec4_mul_inner(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_9208b0b639fad5d1"></a>
## `vec4_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving v divided by its Euclidean length. † |
| `v` | `vec4_const` | Vector whose Euclidean length is measured or used for normalization. † |

```c
static inline void vec4_norm ( vec4 r , vec4 const v )
```

**Native result:** `void`.

**Call shape [`vec4_norm`](../math.lm2#L34762):**

```lm2
math\linear\linmath\vec4_norm(input_r input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_842a6b2a5bc01aa4"></a>
## `vec4_reflect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving v - 2 dot(v,n) n. † |
| `v` | `vec4_const` | Incident vector in the reflection formula v - 2 dot(v,n) n. † |
| `n` | `vec4_const` | Surface normal used by the reflection formula; the function does not normalize it. † |

```c
static inline void vec4_reflect ( vec4 r , vec4 const v , vec4 const n )
```

**Native result:** `void`.

**Call shape [`vec4_reflect`](../math.lm2#L34828):**

```lm2
math\linear\linmath\vec4_reflect(input_r input_v input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97)

Source: [linmath.h:97](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_reflect](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)


<a id="method-capi_7ad0cbf141e70f42"></a>
## `vec4_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving vector v multiplied by scalar s. † |
| `v` | `vec4_const` | Vector whose components are multiplied by s. † |
| `s` | `const_float` | Scalar multiplier applied to every component of v. † |

```c
static inline void vec4_scale ( vec4 r , vec4 const v , float const s )
```

**Native result:** `void`.

**Call shape [`vec4_scale`](../math.lm2#L34775):**

```lm2
math\linear\linmath\vec4_scale(input_r input_v input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_8633c19e00659e77"></a>
## `vec4_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise difference a - b. † |
| `a` | `vec4_const` | First vector operand of the componentwise subtraction. † |
| `b` | `vec4_const` | Second vector operand of the componentwise subtraction. † |

```c
static inline void vec4_sub ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_sub`](../math.lm2#L34816):**

```lm2
math\linear\linmath\vec4_sub(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)
