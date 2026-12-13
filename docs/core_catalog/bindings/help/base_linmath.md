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

**Call shape [`mat4x4_add`](../math.lm2#L33933):**

```lm2
math\linear\linmath\mat4x4_add(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)

Source: [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:140 (linmath: mat4x4_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)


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

**Call shape [`mat4x4_arcball`](../math.lm2#L33976):**

```lm2
math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
```

**Implementation in header:** [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:33965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33965)

Source: [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:33965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33965)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:576 (linmath: mat4x4_arcball)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:33965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33965)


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

**Call shape [`mat4x4_col`](../math.lm2#L34237):**

```lm2
math\linear\linmath\mat4x4_col(input_r input_M input_i)
```

**Implementation in header:** [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34229)

Source: [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34229)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:125 (linmath: mat4x4_col)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34229)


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

**Call shape [`mat4x4_dup`](../math.lm2#L33825):**

```lm2
math\linear\linmath\mat4x4_dup(input_M input_N)
```

**Implementation in header:** [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33819)

Source: [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33819)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:113 (linmath: mat4x4_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33819)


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

**Call shape [`mat4x4_from_quat`](../math.lm2#L33987):**

```lm2
math\linear\linmath\mat4x4_from_quat(input_M input_q)
```

**Implementation in header:** [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:33981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33981)

Source: [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:33981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33981)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:502 (linmath: mat4x4_from_quat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-502) · [LMX adapter: math.lm2:33981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33981)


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

**Call shape [`mat4x4_from_vec3_mul_outer`](../math.lm2#L33999):**

```lm2
math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:33992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33992)

Source: [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:33992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33992)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:202 (linmath: mat4x4_from_vec3_mul_outer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:33992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33992)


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

**Call shape [`mat4x4_frustum`](../math.lm2#L33803):**

```lm2
math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
```

**Implementation in header:** [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33792)

Source: [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33792)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:342 (linmath: mat4x4_frustum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33792)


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

**Call shape [`mat4x4_identity`](../math.lm2#L33747):**

```lm2
math\linear\linmath\mat4x4_identity(input_M)
```

**Implementation in header:** [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33743)

Source: [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33743)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:106 (linmath: mat4x4_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33743)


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

**Call shape [`mat4x4_invert`](../math.lm2#L33851):**

```lm2
math\linear\linmath\mat4x4_invert(input_T input_M)
```

**Implementation in header:** [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:33845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33845)

Source: [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:33845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33845)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:278 (linmath: mat4x4_invert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:33845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33845)

<a id="scenario-linmath-transform-roundtrip"></a>
**Translating a point and returning it**

Translate local point (1,2,3) by (10,−2,5) into world space. Write the point in homogeneous coordinates (1,2,3,1), where the final one makes translation apply. Invert the matrix and transform the point back.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathTransformRoundtrip:
    return: int
    run:
        math\linear\linmath\mat4x4: transform inverse
        math\linear\linmath\vec4:
            local := [1.0, 2.0, 3.0, 1.0]
            world := [0.0, 0.0, 0.0, 0.0]
            restored := [0.0, 0.0, 0.0, 0.0]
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

**Call shape [`mat4x4_look_at`](../math.lm2#L34012):**

```lm2
math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
```

**Implementation in header:** [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34004)

Source: [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34004)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:400 (linmath: mat4x4_look_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34004)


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

**Call shape [`mat4x4_mul`](../math.lm2#L33940):**

```lm2
math\linear\linmath\mat4x4_mul(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)

Source: [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:165 (linmath: mat4x4_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)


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

**Call shape [`mat4x4_mul_vec4`](../math.lm2#L34257):**

```lm2
math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
```

**Implementation in header:** [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34249)

Source: [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34249)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:176 (linmath: mat4x4_mul_vec4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34249)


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

**Call shape [`mat4x4_ortho`](../math.lm2#L33814):**

```lm2
math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
```

**Implementation in header:** [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33792)

Source: [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33792)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:358 (linmath: mat4x4_ortho)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33792)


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

**Call shape [`mat4x4_orthonormalize`](../math.lm2#L33841):**

```lm2
math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
```

**Implementation in header:** [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33835)

Source: [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33835)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:319 (linmath: mat4x4_orthonormalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33835)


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

**Call shape [`mat4x4_perspective`](../math.lm2#L33787):**

```lm2
math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
```

**Implementation in header:** [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33777)

Source: [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33777)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:374 (linmath: mat4x4_perspective)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33777)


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

**Call shape [`mat4x4_rotate`](../math.lm2#L33921):**

```lm2
math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
```

**Implementation in header:** [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:33910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33910)

Source: [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:33910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33910)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:208 (linmath: mat4x4_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:33910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33910)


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

**Call shape [`mat4x4_rotate_X`](../math.lm2#L33876):**

```lm2
math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
```

**Implementation in header:** [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)

Source: [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:242 (linmath: mat4x4_rotate_X)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)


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

**Call shape [`mat4x4_rotate_Y`](../math.lm2#L33883):**

```lm2
math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
```

**Implementation in header:** [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)

Source: [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:254 (linmath: mat4x4_rotate_Y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)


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

**Call shape [`mat4x4_rotate_Z`](../math.lm2#L33890):**

```lm2
math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
```

**Implementation in header:** [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)

Source: [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:266 (linmath: mat4x4_rotate_Z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:33868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33868)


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

**Call shape [`mat4x4_row`](../math.lm2#L34244):**

```lm2
math\linear\linmath\mat4x4_row(input_r input_M input_i)
```

**Implementation in header:** [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34229)

Source: [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34229)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:119 (linmath: mat4x4_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34229)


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

**Call shape [`mat4x4_scale`](../math.lm2#L33864):**

```lm2
math\linear\linmath\mat4x4_scale(input_M input_a input_k)
```

**Implementation in header:** [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:33856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33856)

Source: [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:33856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33856)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:152 (linmath: mat4x4_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:33856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33856)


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

**Call shape [`mat4x4_scale_aniso`](../math.lm2#L33905):**

```lm2
math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
```

**Implementation in header:** [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:33895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33895)

Source: [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:33895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33895)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:158 (linmath: mat4x4_scale_aniso)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:33895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33895)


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

**Call shape [`mat4x4_sub`](../math.lm2#L33947):**

```lm2
math\linear\linmath\mat4x4_sub(input_M input_a input_b)
```

**Implementation in header:** [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)

Source: [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:146 (linmath: mat4x4_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:33926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33926)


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

**Call shape [`mat4x4_translate`](../math.lm2#L33772):**

```lm2
math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
```

**Implementation in header:** [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33764)

Source: [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33764)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:185 (linmath: mat4x4_translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33764)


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

**Call shape [`mat4x4_translate_in_place`](../math.lm2#L33760):**

```lm2
math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
```

**Implementation in header:** [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33752)

Source: [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33752)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:192 (linmath: mat4x4_translate_in_place)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33752)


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

**Call shape [`mat4x4_transpose`](../math.lm2#L33831):**

```lm2
math\linear\linmath\mat4x4_transpose(input_M input_N)
```

**Implementation in header:** [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33819)

Source: [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33819)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:131 (linmath: mat4x4_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33819)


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

**Call shape [`mat4x4o_mul_quat`](../math.lm2#L33960):**

```lm2
math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
```

**Implementation in header:** [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:33952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33952)

Source: [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:33952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33952)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:532 (linmath: mat4x4o_mul_quat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-532) · [LMX adapter: math.lm2:33952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33952)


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

**Call shape [`quat_conj`](../math.lm2#L34047):**

```lm2
math\linear\linmath\quat_conj(input_r input_q)
```

**Implementation in header:** [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34041)

Source: [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34041)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:467 (linmath: quat_conj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-467) · [LMX adapter: math.lm2:34041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34041)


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

**Call shape [`quat_from_mat4x4`](../math.lm2#L34036):**

```lm2
math\linear\linmath\quat_from_mat4x4(input_q input_M)
```

**Implementation in header:** [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34030)

Source: [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34030)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:546 (linmath: quat_from_mat4x4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-546) · [LMX adapter: math.lm2:34030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34030)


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

**Call shape [`quat_identity`](../math.lm2#L34363):**

```lm2
math\linear\linmath\quat_identity(input_q)
```

**Implementation in header:** [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34359)

Source: [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34359)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:449 (linmath: quat_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-449) · [LMX adapter: math.lm2:34359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34359)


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

**Call shape [`quat_mul`](../math.lm2#L34059):**

```lm2
math\linear\linmath\quat_mul(input_r input_p input_q)
```

**Implementation in header:** [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34052)

Source: [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34052)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:454 (linmath: quat_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-454) · [LMX adapter: math.lm2:34052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34052)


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

**Call shape [`quat_mul_vec3`](../math.lm2#L34139):**

```lm2
math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
```

**Implementation in header:** [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34131)

Source: [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34131)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:482 (linmath: quat_mul_vec3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-482) · [LMX adapter: math.lm2:34131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34131)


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

**Call shape [`quat_rotate`](../math.lm2#L34025):**

```lm2
math\linear\linmath\quat_rotate(input_r input_angle input_axis)
```

**Implementation in header:** [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34017)

Source: [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34017)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Quaternion](https://en.wikipedia.org/wiki/Quaternion) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:474 (linmath: quat_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-474) · [LMX adapter: math.lm2:34017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34017)

<a id="scenario-linmath-quaternion-turn"></a>
**Turning a direction by a quarter rotation**

Rotate direction (1,0,0) by 90° around the Z axis. A quaternion is four numbers that together represent a spatial rotation. Build it from a unit axis and an angle of π/2 radians, then apply it to the direction.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathQuaternionTurn:
    return: int
    run:
        math\linear\linmath\vec3:
            axis := [0.0, 0.0, 1.0]
            direction := [1.0, 0.0, 0.0]
            turned := [0.0, 0.0, 0.0]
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

**Call shape [`vec2_add`](../math.lm2#L34105):**

```lm2
math\linear\linmath\vec2_add(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)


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

**Call shape [`vec2_dup`](../math.lm2#L34070):**

```lm2
math\linear\linmath\vec2_dup(input_r input_src)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064)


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

**Call shape [`vec2_len`](../math.lm2#L34395):**

```lm2
math\linear\linmath\vec2_len(input_v)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390)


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

**Call shape [`vec2_max`](../math.lm2#L34112):**

```lm2
math\linear\linmath\vec2_max(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)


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

**Call shape [`vec2_min`](../math.lm2#L34119):**

```lm2
math\linear\linmath\vec2_min(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)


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

**Call shape [`vec2_mul_inner`](../math.lm2#L34386):**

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

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380)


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

**Call shape [`vec2_norm`](../math.lm2#L34080):**

```lm2
math\linear\linmath\vec2_norm(input_r input_v)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074)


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

**Call shape [`vec2_scale`](../math.lm2#L34093):**

```lm2
math\linear\linmath\vec2_scale(input_r input_v input_s)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085)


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

**Call shape [`vec2_sub`](../math.lm2#L34126):**

```lm2
math\linear\linmath\vec2_sub(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:70 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

Source: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)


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

**Call shape [`vec3_add`](../math.lm2#L34185):**

```lm2
math\linear\linmath\vec3_add(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)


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

**Call shape [`vec3_dup`](../math.lm2#L34150):**

```lm2
math\linear\linmath\vec3_dup(input_r input_src)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144)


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

**Call shape [`vec3_len`](../math.lm2#L34427):**

```lm2
math\linear\linmath\vec3_len(input_v)
```

<a id="worked-capi_42d5cad74d4b3777"></a>
**LMX example · `vec3_len`**

In two seconds an object moves 2, 3 and 6 metres along the three axes. The vector shift stores those components.

```lm2
float: metres := math\linear\linmath\vec3_len(shift), speed := metres / 2.0
```

The displacement is seven metres. Straight-line motion gives an average speed of 3.5 m/s.

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422)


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

**Call shape [`vec3_max`](../math.lm2#L34192):**

```lm2
math\linear\linmath\vec3_max(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)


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

**Call shape [`vec3_min`](../math.lm2#L34199):**

```lm2
math\linear\linmath\vec3_min(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)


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

**Call shape [`vec3_mul_cross`](../math.lm2#L34206):**

```lm2
math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

Source: [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:74 (linmath: vec3_mul_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

<a id="scenario-linmath-triangle-normal"></a>
**A triangle area and surface normal**

The triangle has vertices A=(0,0,0), B=(3,0,0), C=(0,4,0). The cross product AB×AC is perpendicular to its plane; half its length is the triangle area. Normalization gives the surface direction.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathTriangleNormal:
    return: int
    run:
        math\linear\linmath\vec3:
            a := [0.0, 0.0, 0.0]
            b := [3.0, 0.0, 0.0]
            c := [0.0, 4.0, 0.0]
            ab := [0.0, 0.0, 0.0]
            ac := [0.0, 0.0, 0.0]
            cross := [0.0, 0.0, 0.0]
            normal := [0.0, 0.0, 0.0]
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

**Call shape [`vec3_mul_inner`](../math.lm2#L34418):**

```lm2
math\linear\linmath\vec3_mul_inner(input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412)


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

**Call shape [`vec3_norm`](../math.lm2#L34160):**

```lm2
math\linear\linmath\vec3_norm(input_r input_v)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154)

<a id="scenario-linmath-unit-direction"></a>
**A direction and one movement step**

An object is at (1,2,3) and its target is (4,6,3). Subtract the coordinates, measure the distance, and normalize the vector to unit length. Scaling by 2 then gives a two-meter movement step.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathUnitDirection:
    return: int
    run:
        math\linear\linmath\vec3:
            start := [1.0, 2.0, 3.0]
            target := [4.0, 6.0, 3.0]
            difference := [0.0, 0.0, 0.0]
            direction := [0.0, 0.0, 0.0]
            step := [0.0, 0.0, 0.0]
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

**Call shape [`vec3_reflect`](../math.lm2#L34224):**

```lm2
math\linear\linmath\vec3_reflect(input_r input_v input_n)
```

**Implementation in header:** [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34217)

Source: [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34217)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:81 (linmath: vec3_reflect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34217)

<a id="scenario-linmath-reflection"></a>
**Reflecting velocity from a plane**

Velocity (3,−4,0) points toward a horizontal plane whose unit normal is (0,1,0). Reflect the velocity about this normal and check that its length is unchanged.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathReflection:
    return: int
    run:
        math\linear\linmath\vec3:
            incoming := [3.0, -4.0, 0.0]
            normal := [0.0, 1.0, 0.0]
            reflected := [0.0, 0.0, 0.0]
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

**Call shape [`vec3_scale`](../math.lm2#L34173):**

```lm2
math\linear\linmath\vec3_scale(input_r input_v input_s)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165)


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

**Call shape [`vec3_sub`](../math.lm2#L34213):**

```lm2
math\linear\linmath\vec3_sub(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:71 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

Source: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)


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

**Call shape [`vec4_add`](../math.lm2#L34303):**

```lm2
math\linear\linmath\vec4_add(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)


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

**Call shape [`vec4_dup`](../math.lm2#L34268):**

```lm2
math\linear\linmath\vec4_dup(input_r input_src)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262)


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

**Call shape [`vec4_len`](../math.lm2#L34459):**

```lm2
math\linear\linmath\vec4_len(input_v)
```

<a id="worked-capi_fb32102f2f826c46"></a>
**LMX example · `vec4_len`**

Measure how far the result of `vec4_len` lies from `reference`.

```lm2
float: observed := math\linear\linmath\vec4_len(v), difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454)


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

**Call shape [`vec4_max`](../math.lm2#L34310):**

```lm2
math\linear\linmath\vec4_max(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)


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

**Call shape [`vec4_min`](../math.lm2#L34317):**

```lm2
math\linear\linmath\vec4_min(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)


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

**Call shape [`vec4_mul_cross`](../math.lm2#L34324):**

```lm2
math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

Source: [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:89 (linmath: vec4_mul_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)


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

**Call shape [`vec4_mul_inner`](../math.lm2#L34450):**

```lm2
math\linear\linmath\vec4_mul_inner(input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)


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

**Call shape [`vec4_norm`](../math.lm2#L34278):**

```lm2
math\linear\linmath\vec4_norm(input_r input_v)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272)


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

**Call shape [`vec4_reflect`](../math.lm2#L34342):**

```lm2
math\linear\linmath\vec4_reflect(input_r input_v input_n)
```

**Implementation in header:** [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

Source: [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:97 (linmath: vec4_reflect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)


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

**Call shape [`vec4_scale`](../math.lm2#L34291):**

```lm2
math\linear\linmath\vec4_scale(input_r input_v input_s)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283)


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

**Call shape [`vec4_sub`](../math.lm2#L34331):**

```lm2
math\linear\linmath\vec4_sub(input_r input_a input_b)
```

**Implementation in header:** [linmath.h:72 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

Source: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)
