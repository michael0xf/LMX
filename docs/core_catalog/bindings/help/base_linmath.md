# base:linmath — method reference

Pinned source version: `snapshot 2022-06-19`. License: WTFPL-2.0.

<a id="example"></a>
## LMX example · `vec2_len`

A destination is 3 units to the right and 4 units up. Store those coordinates in the vector `displacement`.

```lm2
RoundTrip:
    const: math\linear\linmath\vec2: displacement
    return: float
    run:
        float: distance := math\linear\linmath\vec2_len(displacement)
        return: distance * 2.0
```

By the Pythagorean theorem the straight-line distance is 5. The round trip covers 10 units.

[`vec2_len`](#method-capi_5c0df10b87cda4a9)

## Practical examples

- [Turning a direction by a quarter rotation](#scenario-linmath-quaternion-turn)
- [Reflecting velocity from a plane](#scenario-linmath-reflection)
- [Translating a point and returning it](#scenario-linmath-transform-roundtrip)
- [A triangle area and surface normal](#scenario-linmath-triangle-normal)
- [A direction and one movement step](#scenario-linmath-unit-direction)

## Function examples

[`vec2_mul_inner`](#worked-capi_bef171615258660d) · [`vec3_len`](#worked-capi_42d5cad74d4b3777) · [`vec4_len`](#worked-capi_fb32102f2f826c46)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a91b25f97bef8e88"></a>
## `mat4x4_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the sum a + b. † |
| `a` | `const: mat4x4` | Left matrix operand; multiplication forms a times b. † |
| `b` | `const: mat4x4` | Right matrix operand; multiplication forms a times b. † |

```c
static inline void mat4x4_add ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_add`](../math.lm2#L34097):**

```lm2
math\linear\linmath\mat4x4_add(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

Source: [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:140 (linmath: mat4x4_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)


<a id="method-capi_8ccb6d15de0c0dc7"></a>
## `mat4x4_arcball`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix receiving the M rotated between the two arcball positions. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `_a` | `const: vec2` | Initial (a) or final (b) two-dimensional position projected onto the virtual trackball. † |
| `_b` | `const: vec2` | Initial (a) or final (b) two-dimensional position projected onto the virtual trackball. † |
| `s` | `float` | Multiplier for the angle between the two projected arcball positions. † |

```c
static inline void mat4x4_arcball ( mat4x4 R , mat4x4 const M , vec2 const _a , vec2 const _b , float s )
```

**Native result:** `void`.

**Call shape [`mat4x4_arcball`](../math.lm2#L34141):**

```lm2
math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
```

**Implementation in header:** [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:34129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34129)

Source: [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:34129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34129)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:576 (linmath: mat4x4_arcball)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:34129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34129)


<a id="method-capi_09c54dc7816ec8e4"></a>
## `mat4x4_col`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector for the selected matrix row or column. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `i` | `int` | Zero-based index of the matrix column to copy. † |

```c
static inline void mat4x4_col ( vec4 r , mat4x4 const M , int i )
```

**Native result:** `void`.

**Call shape [`mat4x4_col`](../math.lm2#L34409):**

```lm2
math\linear\linmath\mat4x4_col(input_r input_M input_i)
```

**Implementation in header:** [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

Source: [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:125 (linmath: mat4x4_col)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)


<a id="method-capi_8dea46093a5fda1a"></a>
## `mat4x4_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the copy of N. † |
| `N` | `const: mat4x4` | Source matrix to copy or transpose. † |

```c
static inline void mat4x4_dup ( mat4x4 M , mat4x4 const N )
```

**Native result:** `void`.

**Call shape [`mat4x4_dup`](../math.lm2#L33983):**

```lm2
math\linear\linmath\mat4x4_dup(input_M input_N)
```

**Implementation in header:** [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

Source: [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:113 (linmath: mat4x4_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)


<a id="method-capi_7548bf46b7a529f0"></a>
## `mat4x4_from_quat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the rotation matrix formed from q. † |
| `q` | `const: quat` | Quaternion describing the rotation or supplying the value to conjugate. † |

```c
static inline void mat4x4_from_quat ( mat4x4 M , quat const q )
```

**Native result:** `void`.

**Call shape [`mat4x4_from_quat`](../math.lm2#L34152):**

```lm2
math\linear\linmath\mat4x4_from_quat(input_M input_q)
```

**Implementation in header:** [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:34146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34146)

Source: [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:34146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34146)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:502 (linmath: mat4x4_from_quat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:34146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34146)


<a id="method-capi_9b2da424afddb6fa"></a>
## `mat4x4_from_vec3_mul_outer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the outer product of a and b in the upper-left 3-by-3 block. † |
| `a` | `const: vec3` | Three-component vector operand of the outer product. † |
| `b` | `const: vec3` | Three-component vector operand of the outer product. † |

```c
static inline void mat4x4_from_vec3_mul_outer ( mat4x4 M , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_from_vec3_mul_outer`](../math.lm2#L34165):**

```lm2
math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:34157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34157)

Source: [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:34157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34157)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:202 (linmath: mat4x4_from_vec3_mul_outer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:34157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34157)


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

**Call shape [`mat4x4_frustum`](../math.lm2#L33961):**

```lm2
math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
```

**Implementation in header:** [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

Source: [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:342 (linmath: mat4x4_frustum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)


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

**Call shape [`mat4x4_identity`](../math.lm2#L33893):**

```lm2
math\linear\linmath\mat4x4_identity(input_M)
```

**Implementation in header:** [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33889)

Source: [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33889)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:106 (linmath: mat4x4_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33889)


<a id="method-capi_dd82e666a6bd6b54"></a>
## `mat4x4_invert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `mat4x4` | Destination matrix receiving the inverse of M. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |

```c
static inline void mat4x4_invert ( mat4x4 T , mat4x4 const M )
```

**Native result:** `void`.

**Call shape [`mat4x4_invert`](../math.lm2#L34009):**

```lm2
math\linear\linmath\mat4x4_invert(input_T input_M)
```

**Implementation in header:** [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:34003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34003)

Source: [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:34003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34003)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:278 (linmath: mat4x4_invert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:34003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34003)

<a id="scenario-linmath-transform-roundtrip"></a>
**Translating a point and returning it**

Translate local point (1,2,3) by (10,−2,5) into world space. Write the point in homogeneous coordinates (1,2,3,1), where the final one makes translation apply. Invert the matrix and transform the point back.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathTransformRoundtrip:
    return: int
    run:
        math\linear\linmath\mat4x4: transform
        math\linear\linmath\mat4x4: inverse
        math\linear\linmath\vec4: local := [1.0, 2.0, 3.0, 1.0]
        math\linear\linmath\vec4: world := [0.0, 0.0, 0.0, 0.0]
        math\linear\linmath\vec4: restored := [0.0, 0.0, 0.0, 0.0]
        math\linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
        math\linear\mat4x4_mul_vec4(world transform local)
        math\linear\mat4x4_invert(inverse transform)
        math\linear\mat4x4_mul_vec4(restored inverse world)
        Standard\assert(world[0] = 11.0)
        Standard\assert(world[1] = 0.0)
        Standard\assert(world[2] = 8.0)
        Standard\assert(world[3] = 1.0)
        int: i := 0
        while: i < 4
            Standard\assert(math\fabs(restored[i] - local[i]) < 1e-6)
            i := i + 1
        Standard\puts("world = (11, 0, 8); local point restored")
        return: 0
```

The world position is (11,0,8). The inverse transformation restores all four original coordinates.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_6ad1151670490ac7"></a>
## `mat4x4_look_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `mat4x4` | Destination matrix receiving the view matrix defined by eye, center and up. † |
| `eye` | `const: vec3` | Camera position in the viewed coordinate system. † |
| `center` | `const: vec3` | Point toward which the camera looks. † |
| `up` | `const: vec3` | Reference upward direction used to construct the view basis. † |

```c
static inline void mat4x4_look_at ( mat4x4 m , vec3 const eye , vec3 const center , vec3 const up )
```

**Native result:** `void`.

**Call shape [`mat4x4_look_at`](../math.lm2#L34180):**

```lm2
math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
```

**Implementation in header:** [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34170)

Source: [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34170)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:400 (linmath: mat4x4_look_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34170)


<a id="method-capi_7597625fb04e8871"></a>
## `mat4x4_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the matrix product a times b. † |
| `a` | `const: mat4x4` | Left matrix operand; multiplication forms a times b. † |
| `b` | `const: mat4x4` | Right matrix operand; multiplication forms a times b. † |

```c
static inline void mat4x4_mul ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_mul`](../math.lm2#L34104):**

```lm2
math\linear\linmath\mat4x4_mul(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

Source: [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:165 (linmath: mat4x4_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)


<a id="method-capi_7b5a96bd2f0100e4"></a>
## `mat4x4_mul_vec4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving M times v. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `v` | `const: vec4` | Vector multiplied on the left by M. † |

```c
static inline void mat4x4_mul_vec4 ( vec4 r , mat4x4 const M , vec4 const v )
```

**Native result:** `void`.

**Call shape [`mat4x4_mul_vec4`](../math.lm2#L34429):**

```lm2
math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
```

**Implementation in header:** [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34421)

Source: [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34421)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:176 (linmath: mat4x4_mul_vec4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34421)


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

**Call shape [`mat4x4_ortho`](../math.lm2#L33972):**

```lm2
math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
```

**Implementation in header:** [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

Source: [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:358 (linmath: mat4x4_ortho)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)


<a id="method-capi_6d4d0c7a2a64debd"></a>
## `mat4x4_orthonormalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix receiving the M with its three spatial basis columns orthonormalized. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |

```c
static inline void mat4x4_orthonormalize ( mat4x4 R , mat4x4 const M )
```

**Native result:** `void`.

**Call shape [`mat4x4_orthonormalize`](../math.lm2#L33999):**

```lm2
math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
```

**Implementation in header:** [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33993)

Source: [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33993)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:319 (linmath: mat4x4_orthonormalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33993)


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

**Call shape [`mat4x4_perspective`](../math.lm2#L33940):**

```lm2
math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
```

**Implementation in header:** [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33927)

Source: [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33927)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:374 (linmath: mat4x4_perspective)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33927)


<a id="method-capi_a590700f113d9380"></a>
## `mat4x4_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix receiving the M transformed by the specified axis-angle rotation. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `x` | `float` | X component of the rotation axis. † |
| `y` | `float` | Y component of the rotation axis. † |
| `z` | `float` | Z component of the rotation axis. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate ( mat4x4 R , mat4x4 const M , float x , float y , float z , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate`](../math.lm2#L34084):**

```lm2
math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
```

**Implementation in header:** [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:34070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34070)

Source: [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:34070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34070)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:208 (linmath: mat4x4_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:34070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34070)


<a id="method-capi_a778bbc83299b418"></a>
## `mat4x4_rotate_X`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mat4x4` | Destination matrix receiving the M rotated about the X axis. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate_X ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate_X`](../math.lm2#L34034):**

```lm2
math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
```

**Implementation in header:** [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

Source: [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:242 (linmath: mat4x4_rotate_X)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)


<a id="method-capi_9f9f4d15de279a44"></a>
## `mat4x4_rotate_Y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mat4x4` | Destination matrix receiving the M rotated about the Y axis. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate_Y ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate_Y`](../math.lm2#L34041):**

```lm2
math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
```

**Implementation in header:** [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

Source: [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:254 (linmath: mat4x4_rotate_Y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)


<a id="method-capi_e789b9cc963d2cd5"></a>
## `mat4x4_rotate_Z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mat4x4` | Destination matrix receiving the M rotated about the Z axis. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `angle` | `float` | Rotation angle in radians. † |

```c
static inline void mat4x4_rotate_Z ( mat4x4 Q , mat4x4 const M , float angle )
```

**Native result:** `void`.

**Call shape [`mat4x4_rotate_Z`](../math.lm2#L34048):**

```lm2
math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
```

**Implementation in header:** [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

Source: [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:266 (linmath: mat4x4_rotate_Z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)


<a id="method-capi_2a297bc79c9925f4"></a>
## `mat4x4_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector for the selected matrix row or column. † |
| `M` | `const: mat4x4` | Source matrix read by this transformation; matrices are stored as four column vectors. † |
| `i` | `int` | Zero-based index of the matrix row to copy. † |

```c
static inline void mat4x4_row ( vec4 r , mat4x4 const M , int i )
```

**Native result:** `void`.

**Call shape [`mat4x4_row`](../math.lm2#L34416):**

```lm2
math\linear\linmath\mat4x4_row(input_r input_M input_i)
```

**Implementation in header:** [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

Source: [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:119 (linmath: mat4x4_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)


<a id="method-capi_e83854fb6389a433"></a>
## `mat4x4_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the matrix a multiplied by k. † |
| `a` | `const: mat4x4` | Source matrix whose columns are scaled into the destination. † |
| `k` | `float` | Scalar factor multiplying every matrix element. † |

```c
static inline void mat4x4_scale ( mat4x4 M , mat4x4 const a , float k )
```

**Native result:** `void`.

**Call shape [`mat4x4_scale`](../math.lm2#L34022):**

```lm2
math\linear\linmath\mat4x4_scale(input_M input_a input_k)
```

**Implementation in header:** [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:34014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34014)

Source: [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:34014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34014)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:152 (linmath: mat4x4_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:34014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34014)


<a id="method-capi_7dbff20d15e52dc9"></a>
## `mat4x4_scale_aniso`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the matrix a with its first three columns scaled by x, y and z. † |
| `a` | `const: mat4x4` | Source matrix whose columns are scaled into the destination. † |
| `x` | `float` | Scale factor for the X basis column. † |
| `y` | `float` | Scale factor for the Y basis column. † |
| `z` | `float` | Scale factor for the Z basis column. † |

```c
static inline void mat4x4_scale_aniso ( mat4x4 M , mat4x4 const a , float x , float y , float z )
```

**Native result:** `void`.

**Call shape [`mat4x4_scale_aniso`](../math.lm2#L34065):**

```lm2
math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
```

**Implementation in header:** [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:34053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34053)

Source: [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:34053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34053)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:158 (linmath: mat4x4_scale_aniso)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:34053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34053)


<a id="method-capi_73a57e9e7bcc3072"></a>
## `mat4x4_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the difference a - b. † |
| `a` | `const: mat4x4` | Left matrix operand; multiplication forms a times b. † |
| `b` | `const: mat4x4` | Right matrix operand; multiplication forms a times b. † |

```c
static inline void mat4x4_sub ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Native result:** `void`.

**Call shape [`mat4x4_sub`](../math.lm2#L34111):**

```lm2
math\linear\linmath\mat4x4_sub(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

Source: [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:146 (linmath: mat4x4_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)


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

**Call shape [`mat4x4_translate`](../math.lm2#L33922):**

```lm2
math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
```

**Implementation in header:** [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33912)

Source: [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33912)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:185 (linmath: mat4x4_translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33912)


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

**Call shape [`mat4x4_translate_in_place`](../math.lm2#L33908):**

```lm2
math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
```

**Implementation in header:** [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33898)

Source: [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33898)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:192 (linmath: mat4x4_translate_in_place)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33898)


<a id="method-capi_8468552a2a3fa44b"></a>
## `mat4x4_transpose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `M` | `mat4x4` | Destination matrix receiving the transpose of N. † |
| `N` | `const: mat4x4` | Source matrix to copy or transpose. † |

```c
static inline void mat4x4_transpose ( mat4x4 M , mat4x4 const N )
```

**Native result:** `void`.

**Call shape [`mat4x4_transpose`](../math.lm2#L33989):**

```lm2
math\linear\linmath\mat4x4_transpose(input_M input_N)
```

**Implementation in header:** [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

Source: [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:131 (linmath: mat4x4_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)


<a id="method-capi_eb29e7bbed411826"></a>
## `mat4x4o_mul_quat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `R` | `mat4x4` | Destination matrix for the quaternion-rotated orthogonal basis. † |
| `M` | `const: mat4x4` | Orthogonal source matrix whose spatial columns are rotated by q. † |
| `q` | `const: quat` | Quaternion describing the rotation or supplying the value to conjugate. † |

```c
static inline void mat4x4o_mul_quat ( mat4x4 R , mat4x4 const M , quat const q )
```

**Native result:** `void`.

**Call shape [`mat4x4o_mul_quat`](../math.lm2#L34124):**

```lm2
math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
```

**Implementation in header:** [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:34116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34116)

Source: [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:34116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34116)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:532 (linmath: mat4x4o_mul_quat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:34116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34116)


<a id="method-capi_0c6ed2899402f2dd"></a>
## `quat_conj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `quat` | Destination quaternion receiving the conjugate of q. † |
| `q` | `const: quat` | Quaternion describing the rotation or supplying the value to conjugate. † |

```c
static inline void quat_conj ( quat r , quat const q )
```

**Native result:** `void`.

**Call shape [`quat_conj`](../math.lm2#L34215):**

```lm2
math\linear\linmath\quat_conj(input_r input_q)
```

**Implementation in header:** [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34209)

Source: [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34209)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:467 (linmath: quat_conj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34209)


<a id="method-capi_3ac1e07691cec9fe"></a>
## `quat_from_mat4x4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `quat` | Destination quaternion extracted from the rotation part of M. † |
| `M` | `const: mat4x4` | Matrix whose rotational 3-by-3 block is converted to a quaternion. † |

```c
static inline void quat_from_mat4x4 ( quat q , mat4x4 const M )
```

**Native result:** `void`.

**Call shape [`quat_from_mat4x4`](../math.lm2#L34204):**

```lm2
math\linear\linmath\quat_from_mat4x4(input_q input_M)
```

**Implementation in header:** [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34198)

Source: [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34198)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:546 (linmath: quat_from_mat4x4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34198)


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

**Call shape [`quat_identity`](../math.lm2#L34535):**

```lm2
math\linear\linmath\quat_identity(input_q)
```

**Implementation in header:** [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34531)

Source: [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34531)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:449 (linmath: quat_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34531)


<a id="method-capi_820f9701500fc647"></a>
## `quat_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `quat` | Destination quaternion receiving the Hamilton product p times q. † |
| `p` | `const: quat` | Quaternion operand of the ordered Hamilton product p times q. † |
| `q` | `const: quat` | Quaternion operand of the ordered Hamilton product p times q. † |

```c
static inline void quat_mul ( quat r , quat const p , quat const q )
```

**Native result:** `void`.

**Call shape [`quat_mul`](../math.lm2#L34228):**

```lm2
math\linear\linmath\quat_mul(input_r input_p input_q)
```

**Implementation in header:** [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34220)

Source: [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34220)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:454 (linmath: quat_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34220)


<a id="method-capi_2dbf83450b655fa5"></a>
## `quat_mul_vec3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving v rotated by q. † |
| `q` | `const: quat` | Quaternion describing the rotation or supplying the value to conjugate. † |
| `v` | `const: vec3` | Three-dimensional vector to rotate by q. † |

```c
static inline void quat_mul_vec3 ( vec3 r , quat const q , vec3 const v )
```

**Native result:** `void`.

**Call shape [`quat_mul_vec3`](../math.lm2#L34309):**

```lm2
math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
```

**Implementation in header:** [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34301)

Source: [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34301)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:482 (linmath: quat_mul_vec3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34301)


<a id="method-capi_6ddda6f6d81b91bc"></a>
## `quat_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `quat` | Destination quaternion constructed from the axis and angle. † |
| `angle` | `float` | Rotation angle in radians. † |
| `axis` | `const: vec3` | Rotation axis; this implementation normalizes it before constructing the quaternion. † |

```c
static inline void quat_rotate ( quat r , float angle , vec3 const axis )
```

**Native result:** `void`.

**Call shape [`quat_rotate`](../math.lm2#L34193):**

```lm2
math\linear\linmath\quat_rotate(input_r input_angle input_axis)
```

**Implementation in header:** [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34185)

Source: [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:474 (linmath: quat_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34185)

<a id="scenario-linmath-quaternion-turn"></a>
**Turning a direction by a quarter rotation**

Rotate direction (1,0,0) by 90° around the Z axis. A quaternion is four numbers that together represent a spatial rotation. Build it from a unit axis and an angle of π/2 radians, then apply it to the direction.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathQuaternionTurn:
    return: int
    run:
        math\linear\linmath\vec3: axis := [0.0, 0.0, 1.0]
        math\linear\linmath\vec3: direction := [1.0, 0.0, 0.0]
        math\linear\linmath\vec3: turned := [0.0, 0.0, 0.0]
        math\linear\linmath\quat: rotation := [0.0, 0.0, 0.0, 1.0]
        math\linear\linmath\quat_rotate(rotation 1.5707963267948966 axis)
        math\linear\quat_mul_vec3(turned rotation direction)
        Standard\assert(math\fabs(turned[0]) < 1e-6)
        Standard\assert(math\fabs(turned[1] - 1.0) < 1e-6)
        Standard\assert(math\fabs(turned[2]) < 1e-6)
        Standard\puts("turned direction = (0, 1, 0)")
        return: 0
```

The direction becomes (0,1,0), within float rounding error. The input vector remains separate from the result.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7c57a17e3e2a4640"></a>
## `vec2_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise sum a + b. † |
| `a` | `const: vec2` | First vector operand of the componentwise addition. † |
| `b` | `const: vec2` | Second vector operand of the componentwise addition. † |

```c
static inline void vec2_add ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_add`](../math.lm2#L34275):**

```lm2
math\linear\linmath\vec2_add(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)


<a id="method-capi_816ed4ecb7343a99"></a>
## `vec2_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving a copy of src. † |
| `src` | `const: vec2` | Source vector copied component by component. † |

```c
static inline void vec2_dup ( vec2 r , vec2 const src )
```

**Native result:** `void`.

**Call shape [`vec2_dup`](../math.lm2#L34239):**

```lm2
math\linear\linmath\vec2_dup(input_r input_src)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34233) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34233)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34233)


<a id="method-capi_5c0df10b87cda4a9"></a>
## `vec2_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: vec2` | Vector whose Euclidean length is measured or used for normalization. † |

**LMX result type:** `float`.

```c
static inline float vec2_len ( vec2 const v )
```

**Native result:** `float`.

**Call shape [`vec2_len`](../math.lm2#L34566):**

```lm2
math\linear\linmath\vec2_len(input_v)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34561) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34561)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34561)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34561)


<a id="method-capi_6fe99029c7aadc88"></a>
## `vec2_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise maximum of a and b. † |
| `a` | `const: vec2` | First vector operand of the componentwise maximum. † |
| `b` | `const: vec2` | Second vector operand of the componentwise maximum. † |

```c
static inline void vec2_max ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_max`](../math.lm2#L34282):**

```lm2
math\linear\linmath\vec2_max(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)


<a id="method-capi_4526a73f6e67a342"></a>
## `vec2_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise minimum of a and b. † |
| `a` | `const: vec2` | First vector operand of the componentwise minimum. † |
| `b` | `const: vec2` | Second vector operand of the componentwise minimum. † |

```c
static inline void vec2_min ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_min`](../math.lm2#L34289):**

```lm2
math\linear\linmath\vec2_min(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)


<a id="method-capi_bef171615258660d"></a>
## `vec2_mul_inner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: vec2` | First vector operand of the scalar product. † |
| `b` | `const: vec2` | Second vector operand of the scalar product. † |

**LMX result type:** `float`.

```c
static inline float vec2_mul_inner ( vec2 const a , vec2 const b )
```

**Native result:** `float`.

**Call shape [`vec2_mul_inner`](../math.lm2#L34557):**

```lm2
math\linear\linmath\vec2_mul_inner(input_a input_b)
```

<a id="worked-capi_bef171615258660d"></a>
**LMX example · `vec2_mul_inner`**

The motion step is (−3, 2) and the east unit vector is (1, 0). Find the eastward component.

```lm2
float: along := math\linear\linmath\vec2_mul_inner(step east)
int: westward := along < 0.0
```

The projection is −3. The object moved three units west.

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34550) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34550)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34550)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34550)


<a id="method-capi_36efb80671c9a764"></a>
## `vec2_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving v divided by its Euclidean length. † |
| `v` | `const: vec2` | Vector whose Euclidean length is measured or used for normalization. † |

```c
static inline void vec2_norm ( vec2 r , vec2 const v )
```

**Native result:** `void`.

**Call shape [`vec2_norm`](../math.lm2#L34249):**

```lm2
math\linear\linmath\vec2_norm(input_r input_v)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34243) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34243)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34243)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34243)


<a id="method-capi_39048a8e9f420dac"></a>
## `vec2_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving vector v multiplied by scalar s. † |
| `v` | `const: vec2` | Vector whose components are multiplied by s. † |
| `s` | `const: float` | Scalar multiplier applied to every component of v. † |

```c
static inline void vec2_scale ( vec2 r , vec2 const v , float const s )
```

**Native result:** `void`.

**Call shape [`vec2_scale`](../math.lm2#L34262):**

```lm2
math\linear\linmath\vec2_scale(input_r input_v input_s)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34254) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34254)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34254)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34254)


<a id="method-capi_bb351ab02faf5012"></a>
## `vec2_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec2` | Destination vector receiving componentwise difference a - b. † |
| `a` | `const: vec2` | First vector operand of the componentwise subtraction. † |
| `b` | `const: vec2` | Second vector operand of the componentwise subtraction. † |

```c
static inline void vec2_sub ( vec2 r , vec2 const a , vec2 const b )
```

**Native result:** `void`.

**Call shape [`vec2_sub`](../math.lm2#L34296):**

```lm2
math\linear\linmath\vec2_sub(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34267)


<a id="method-capi_8837e9f7a560dfec"></a>
## `vec3_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise sum a + b. † |
| `a` | `const: vec3` | First vector operand of the componentwise addition. † |
| `b` | `const: vec3` | Second vector operand of the componentwise addition. † |

```c
static inline void vec3_add ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_add`](../math.lm2#L34356):**

```lm2
math\linear\linmath\vec3_add(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)


<a id="method-capi_a86acfcb885e9437"></a>
## `vec3_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving a copy of src. † |
| `src` | `const: vec3` | Source vector copied component by component. † |

```c
static inline void vec3_dup ( vec3 r , vec3 const src )
```

**Native result:** `void`.

**Call shape [`vec3_dup`](../math.lm2#L34320):**

```lm2
math\linear\linmath\vec3_dup(input_r input_src)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34314) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34314)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34314)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34314)


<a id="method-capi_42d5cad74d4b3777"></a>
## `vec3_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: vec3` | Vector whose Euclidean length is measured or used for normalization. † |

**LMX result type:** `float`.

```c
static inline float vec3_len ( vec3 const v )
```

**Native result:** `float`.

**Call shape [`vec3_len`](../math.lm2#L34597):**

```lm2
math\linear\linmath\vec3_len(input_v)
```

<a id="worked-capi_42d5cad74d4b3777"></a>
**LMX example · `vec3_len`**

In two seconds an object moves 2, 3 and 6 metres along the three axes. The vector shift stores those components.

```lm2
float: metres := math\linear\linmath\vec3_len(shift)
float: speed := metres / 2.0
```

The displacement is seven metres. Straight-line motion gives an average speed of 3.5 m/s.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34592) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34592)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34592)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34592)


<a id="method-capi_125370c9e087d9bb"></a>
## `vec3_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise maximum of a and b. † |
| `a` | `const: vec3` | First vector operand of the componentwise maximum. † |
| `b` | `const: vec3` | Second vector operand of the componentwise maximum. † |

```c
static inline void vec3_max ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_max`](../math.lm2#L34363):**

```lm2
math\linear\linmath\vec3_max(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)


<a id="method-capi_cc37153428952ed4"></a>
## `vec3_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise minimum of a and b. † |
| `a` | `const: vec3` | First vector operand of the componentwise minimum. † |
| `b` | `const: vec3` | Second vector operand of the componentwise minimum. † |

```c
static inline void vec3_min ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_min`](../math.lm2#L34370):**

```lm2
math\linear\linmath\vec3_min(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)


<a id="method-capi_c2c0d25870ffffef"></a>
## `vec3_mul_cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving cross product of the first three components of a and b. † |
| `a` | `const: vec3` | First vector operand of the cross product. † |
| `b` | `const: vec3` | Second vector operand of the cross product. † |

```c
static inline void vec3_mul_cross ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_mul_cross`](../math.lm2#L34377):**

```lm2
math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

Source: [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:74 (linmath: vec3_mul_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

<a id="scenario-linmath-triangle-normal"></a>
**A triangle area and surface normal**

The triangle has vertices A=(0,0,0), B=(3,0,0), C=(0,4,0). The cross product AB×AC is perpendicular to its plane; half its length is the triangle area. Normalization gives the surface direction.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathTriangleNormal:
    return: int
    run:
        math\linear\linmath\vec3: a := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: b := [3.0, 0.0, 0.0]
        math\linear\linmath\vec3: c := [0.0, 4.0, 0.0]
        math\linear\linmath\vec3: ab := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: ac := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: cross := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: normal := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3_sub(ab b a)
        math\linear\linmath\vec3_sub(ac c a)
        math\linear\vec3_mul_cross(cross ab ac)
        float: area := 0.5 * math\linear\vec3_len(cross)
        Standard\assert(area > 0.0)
        math\linear\linmath\vec3_norm(normal cross)
        Standard\assert(area = 6.0)
        Standard\assert(normal[0] = 0.0)
        Standard\assert(normal[1] = 0.0)
        Standard\assert(normal[2] = 1.0)
        Standard\puts("area = 6; normal = (0, 0, 1)")
        return: 0
```

The area is 6 and the unit normal points along positive Z: (0,0,1). Vertex order determines the normal orientation.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.lm3&lang=en&ref=main#line-1)


<a id="method-capi_02d076ab6e28e8e5"></a>
## `vec3_mul_inner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: vec3` | First vector operand of the scalar product. † |
| `b` | `const: vec3` | Second vector operand of the scalar product. † |

**LMX result type:** `float`.

```c
static inline float vec3_mul_inner ( vec3 const a , vec3 const b )
```

**Native result:** `float`.

**Call shape [`vec3_mul_inner`](../math.lm2#L34588):**

```lm2
math\linear\linmath\vec3_mul_inner(input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34581) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34581)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34581)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34581)


<a id="method-capi_d08e79c165afb3f4"></a>
## `vec3_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving v divided by its Euclidean length. † |
| `v` | `const: vec3` | Vector whose Euclidean length is measured or used for normalization. † |

```c
static inline void vec3_norm ( vec3 r , vec3 const v )
```

**Native result:** `void`.

**Call shape [`vec3_norm`](../math.lm2#L34330):**

```lm2
math\linear\linmath\vec3_norm(input_r input_v)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34324) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34324)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34324)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34324)

<a id="scenario-linmath-unit-direction"></a>
**A direction and one movement step**

An object is at (1,2,3) and its target is (4,6,3). Subtract the coordinates, measure the distance, and normalize the vector to unit length. Scaling by 2 then gives a two-meter movement step.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathUnitDirection:
    return: int
    run:
        math\linear\linmath\vec3: start := [1.0, 2.0, 3.0]
        math\linear\linmath\vec3: target := [4.0, 6.0, 3.0]
        math\linear\linmath\vec3: difference := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: direction := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: step := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3_sub(difference target start)
        float: distance := math\linear\vec3_len(difference)
        Standard\assert(distance > 0.0)
        math\linear\linmath\vec3_norm(direction difference)
        math\linear\linmath\vec3_scale(step direction 2.0)
        Standard\assert(math\fabs(distance - 5.0) < 1e-6)
        Standard\assert(math\fabs(math\linear\vec3_len(direction) - 1.0) < 1e-6)
        Standard\assert(math\fabs(step[0] - 1.2) < 1e-6)
        Standard\assert(math\fabs(step[1] - 1.6) < 1e-6)
        Standard\puts("distance = 5; step = (1.2, 1.6, 0)")
        return: 0
```

The target is 5 units away. The unit direction is (0.6,0.8,0), and the two-meter displacement is (1.2,1.6,0).

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=en&ref=main#line-1)


<a id="method-capi_763aa2eac7af0f53"></a>
## `vec3_reflect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving v - 2 dot(v,n) n. † |
| `v` | `const: vec3` | Incident vector in the reflection formula v - 2 dot(v,n) n. † |
| `n` | `const: vec3` | Surface normal used by the reflection formula; the function does not normalize it. † |

```c
static inline void vec3_reflect ( vec3 r , vec3 const v , vec3 const n )
```

**Native result:** `void`.

**Call shape [`vec3_reflect`](../math.lm2#L34396):**

```lm2
math\linear\linmath\vec3_reflect(input_r input_v input_n)
```

**Implementation in header:** [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34388)

Source: [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34388)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:81 (linmath: vec3_reflect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34388)

<a id="scenario-linmath-reflection"></a>
**Reflecting velocity from a plane**

Velocity (3,−4,0) points toward a horizontal plane whose unit normal is (0,1,0). Reflect the velocity about this normal and check that its length is unchanged.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathReflection:
    return: int
    run:
        math\linear\linmath\vec3: incoming := [3.0, -4.0, 0.0]
        math\linear\linmath\vec3: normal := [0.0, 1.0, 0.0]
        math\linear\linmath\vec3: reflected := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3_reflect(reflected incoming normal)
        Standard\assert(reflected[0] = 3.0)
        Standard\assert(reflected[1] = 4.0)
        Standard\assert(reflected[2] = 0.0)
        Standard\assert(math\linear\vec3_len(reflected) = math\linear\vec3_len(incoming))
        Standard\puts("reflected velocity = (3, 4, 0); speed = 5")
        return: 0
```

The reflected velocity is (3,4,0): the component along the plane is preserved, while the perpendicular component changes sign. Speed remains 5.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.lm3&lang=en&ref=main#line-1)


<a id="method-capi_47a40462dc5b626b"></a>
## `vec3_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving vector v multiplied by scalar s. † |
| `v` | `const: vec3` | Vector whose components are multiplied by s. † |
| `s` | `const: float` | Scalar multiplier applied to every component of v. † |

```c
static inline void vec3_scale ( vec3 r , vec3 const v , float const s )
```

**Native result:** `void`.

**Call shape [`vec3_scale`](../math.lm2#L34343):**

```lm2
math\linear\linmath\vec3_scale(input_r input_v input_s)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)


<a id="method-capi_70258d73d1786e94"></a>
## `vec3_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec3` | Destination vector receiving componentwise difference a - b. † |
| `a` | `const: vec3` | First vector operand of the componentwise subtraction. † |
| `b` | `const: vec3` | Second vector operand of the componentwise subtraction. † |

```c
static inline void vec3_sub ( vec3 r , vec3 const a , vec3 const b )
```

**Native result:** `void`.

**Call shape [`vec3_sub`](../math.lm2#L34384):**

```lm2
math\linear\linmath\vec3_sub(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34348)


<a id="method-capi_1054cdafabdcde67"></a>
## `vec4_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise sum a + b. † |
| `a` | `const: vec4` | First vector operand of the componentwise addition. † |
| `b` | `const: vec4` | Second vector operand of the componentwise addition. † |

```c
static inline void vec4_add ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_add`](../math.lm2#L34476):**

```lm2
math\linear\linmath\vec4_add(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)


<a id="method-capi_592e2f3698f98abf"></a>
## `vec4_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving a copy of src. † |
| `src` | `const: vec4` | Source vector copied component by component. † |

```c
static inline void vec4_dup ( vec4 r , vec4 const src )
```

**Native result:** `void`.

**Call shape [`vec4_dup`](../math.lm2#L34440):**

```lm2
math\linear\linmath\vec4_dup(input_r input_src)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34434) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34434)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34434)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34434)


<a id="method-capi_fb32102f2f826c46"></a>
## `vec4_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: vec4` | Vector whose Euclidean length is measured or used for normalization. † |

**LMX result type:** `float`.

```c
static inline float vec4_len ( vec4 const v )
```

**Native result:** `float`.

**Call shape [`vec4_len`](../math.lm2#L34628):**

```lm2
math\linear\linmath\vec4_len(input_v)
```

<a id="worked-capi_fb32102f2f826c46"></a>
**LMX example · `vec4_len`**

Measure how far the result of `vec4_len` lies from `reference`.

```lm2
float: observed := math\linear\linmath\vec4_len(v)
float: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34623) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34623)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34623)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34623)


<a id="method-capi_c2577f0dc927051e"></a>
## `vec4_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise maximum of a and b. † |
| `a` | `const: vec4` | First vector operand of the componentwise maximum. † |
| `b` | `const: vec4` | Second vector operand of the componentwise maximum. † |

```c
static inline void vec4_max ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_max`](../math.lm2#L34483):**

```lm2
math\linear\linmath\vec4_max(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)


<a id="method-capi_390b861e222afb84"></a>
## `vec4_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise minimum of a and b. † |
| `a` | `const: vec4` | First vector operand of the componentwise minimum. † |
| `b` | `const: vec4` | Second vector operand of the componentwise minimum. † |

```c
static inline void vec4_min ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_min`](../math.lm2#L34490):**

```lm2
math\linear\linmath\vec4_min(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)


<a id="method-capi_2e7fc4260d3a971f"></a>
## `vec4_mul_cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving cross product of the first three components of a and b. † |
| `a` | `const: vec4` | First vector operand of the cross product. † |
| `b` | `const: vec4` | Second vector operand of the cross product. † |

```c
static inline void vec4_mul_cross ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_mul_cross`](../math.lm2#L34497):**

```lm2
math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

Source: [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:89 (linmath: vec4_mul_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)


<a id="method-capi_9b1fb88d351e0ac6"></a>
## `vec4_mul_inner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: vec4` | First vector operand of the scalar product. † |
| `b` | `const: vec4` | Second vector operand of the scalar product. † |

**LMX result type:** `float`.

```c
static inline float vec4_mul_inner ( vec4 const a , vec4 const b )
```

**Native result:** `float`.

**Call shape [`vec4_mul_inner`](../math.lm2#L34619):**

```lm2
math\linear\linmath\vec4_mul_inner(input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34612) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34612)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34612)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34612)


<a id="method-capi_9208b0b639fad5d1"></a>
## `vec4_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving v divided by its Euclidean length. † |
| `v` | `const: vec4` | Vector whose Euclidean length is measured or used for normalization. † |

```c
static inline void vec4_norm ( vec4 r , vec4 const v )
```

**Native result:** `void`.

**Call shape [`vec4_norm`](../math.lm2#L34450):**

```lm2
math\linear\linmath\vec4_norm(input_r input_v)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)


<a id="method-capi_842a6b2a5bc01aa4"></a>
## `vec4_reflect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving v - 2 dot(v,n) n. † |
| `v` | `const: vec4` | Incident vector in the reflection formula v - 2 dot(v,n) n. † |
| `n` | `const: vec4` | Surface normal used by the reflection formula; the function does not normalize it. † |

```c
static inline void vec4_reflect ( vec4 r , vec4 const v , vec4 const n )
```

**Native result:** `void`.

**Call shape [`vec4_reflect`](../math.lm2#L34516):**

```lm2
math\linear\linmath\vec4_reflect(input_r input_v input_n)
```

**Implementation in header:** [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34508)

Source: [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34508)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:97 (linmath: vec4_reflect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34508)


<a id="method-capi_7ad0cbf141e70f42"></a>
## `vec4_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving vector v multiplied by scalar s. † |
| `v` | `const: vec4` | Vector whose components are multiplied by s. † |
| `s` | `const: float` | Scalar multiplier applied to every component of v. † |

```c
static inline void vec4_scale ( vec4 r , vec4 const v , float const s )
```

**Native result:** `void`.

**Call shape [`vec4_scale`](../math.lm2#L34463):**

```lm2
math\linear\linmath\vec4_scale(input_r input_v input_s)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34455) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34455)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34455)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34455)


<a id="method-capi_8633c19e00659e77"></a>
## `vec4_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `vec4` | Destination vector receiving componentwise difference a - b. † |
| `a` | `const: vec4` | First vector operand of the componentwise subtraction. † |
| `b` | `const: vec4` | Second vector operand of the componentwise subtraction. † |

```c
static inline void vec4_sub ( vec4 r , vec4 const a , vec4 const b )
```

**Native result:** `void`.

**Call shape [`vec4_sub`](../math.lm2#L34504):**

```lm2
math\linear\linmath\vec4_sub(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34468)
