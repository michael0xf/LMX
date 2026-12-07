# Linear algebra

Linear algebra — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Named matrix methods operate on an entire matrix. Vector and matrix adapters specify dimensions, element types and result storage in their signatures: `vec3` holds three `float` values, `ivec3` three `int` values, and `dest` identifies the output storage.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L7752) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L30890) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Native matrix multiplication template

This uses liquid-dsp's `matrixf_mul`. The caller prepares three native `float` buffers and keeps them alive until the call returns.

| Arguments | Meaning |
| --- | --- |
| `x` | Input matrix with `rows × inner` elements. |
| `y` | Input matrix with `inner × columns` elements. |
| `z` | Separate writable storage for `rows × columns` result elements. |
| `rows`, `inner`, `columns` | Matrix dimensions in elements; the call uses the same shared dimension for both inputs. |

```lm2
MatrixProduct:
    @float: x
    @float: y
    @float: z
    unsigned: rows
    unsigned: inner
    unsigned: columns
    return: int
    run:
        return: audio\dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

The template forwards pointers and dimensions directly into the adapter DATA and returns its native `int`; it does not allocate these buffers. Execution status: `NOT_RUN`.

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L27108) · [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

## Matrix methods

These methods operate on the whole matrix. Their dimensions, result profiles and numerical parameters are described in the matrix contracts.

| Method | Action |
| --- | --- |
| `math\linear\inv(A)` | Inverse of a square nonsingular matrix. |
| `math\linear\transpose(A)` | Transpose without complex conjugation. |
| `math\linear\adjoint(A)` | Conjugate transpose. |
| `math\linear\det(A)` | Determinant of a square matrix. |
| `math\linear\slogdet(A)` | Determinant sign or phase and log absolute value: sign and logAbsDet. |
| `math\linear\trace(A)` | Sum of main-diagonal elements. |
| `math\linear\rank(A)` | Algebraic or numerical matrix rank. |
| `math\linear\norm(A)` | Matrix norm; Frobenius by default. |
| `math\linear\cond(A)` | Condition number; order := 2 by default. |
| `math\linear\lu(A)` | LU factorization with the profile-defined permutations. |
| `math\linear\qr(A)` | QR factorization. |
| `math\linear\cholesky(A)` | Cholesky factorization of a positive-definite matrix. |
| `math\linear\eig(A)` | Eigenvalues and selected eigenvectors. |
| `math\linear\svd(A)` | Singular value decomposition. |
| `math\linear\schur(A)` | Schur decomposition. |
| `math\linear\pinv(A)` | Pseudoinverse. |
| `math\linear\nullspace(A)` | Basis of the matrix null space. |
| `math\linear\leastSquares(A, B)` | Least-squares solution. |
| `math\linear\kron(A, B)` | Kronecker product. |
| `math\linear\exp(A)` | Matrix exponential. |
| `math\linear\log(A)` | Matrix logarithm. |
| `math\linear\sqrt(A)` | Matrix square root. |
| `math\linear\sin(A)` | Matrix sine. |
| `math\linear\cos(A)` | Matrix cosine. |

[Matrix contracts](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Worked examples](../LMX_semantics.en.md#matrix-depth-example)

[Basic Array and matrix forms](math.en.md#base-array-operations).

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Vectors — 1](math-linear--vectors-01.en.md) | 300 |
| [Vectors — 2](math-linear--vectors-02.en.md) | 300 |
| [Vectors — 3](math-linear--vectors-03.en.md) | 300 |
| [Vectors — 4](math-linear--vectors-04.en.md) | 207 |
| [Matrices and linear systems — 1](math-linear--matrices-01.en.md) | 300 |
| [Matrices and linear systems — 2](math-linear--matrices-02.en.md) | 54 |
| [Quaternions](math-linear--quaternions.en.md) | 188 |
| [Translation, rotation and scale](math-linear--transforms.en.md) | 172 |
| [Cameras and projections — 1](math-linear--projection-01.en.md) | 300 |
| [Cameras and projections — 2](math-linear--projection-02.en.md) | 122 |
| [Bounds, intersections and visibility](math-linear--bounds.en.md) | 103 |
| [Curves and interpolation](math-linear--interpolation.en.md) | 77 |

## Contents

- [Color calculations](#purpose-colors)
- [Numeric conversions and comparisons](#purpose-utilities)

<a id="purpose-colors"></a>
## Color calculations

**Arguments:** `rgb` — Three RGB components; the function returns scalar luminance.

- [`math\linear\luminance`](../../docs/core_catalog/bindings/math.lm2#L13016)

  averages the color channels into one value

  **Call shape [`glm_luminance`](../../docs/core_catalog/bindings/math.lm2#L13016):**

  ```lm2
  math\linear\cglm\luminance(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [color.h:14](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/color.h#L14) · [color.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/color.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16b5adbc4650f446).

- [`math\linear\glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L13964)

  averages the color channels into one value

  **Call shape [`glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L13964):**

  ```lm2
  math\linear\cglm\glms_luminance(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [color.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/color.h#L16) · [color.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/color.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1674b50997c9926).

<a id="purpose-utilities"></a>
## Numeric conversions and comparisons

| Arguments | Meaning and use |
| --- | --- |
| `rad`, `deg` | An angle in radians or degrees for unit conversion. |
| `a`, `b`, `val`, `x` | Scalar values for comparison, rounding and other numeric operations. |
| `from`, `to`, `current`, `minVal`, `maxVal`, `edge`, `value` | Interval bounds, the current value or the operation’s threshold. |
| `vector`, `matrix`, `quat`, `stream`, `ostream`, `width`, `decimals` | Object and output stream; for Q16.16, `width` sets field width and `decimals` the decimal places. |

- [`math\linear\arch_print`](../../docs/core_catalog/bindings/math.lm2#L9499)

  prints current SIMD path in general

  **Call shape [`glm_arch_print`](../../docs/core_catalog/bindings/math.lm2#L9499):**

  ```lm2
  math\linear\cglm\arch_print(input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L75) · [io.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4369e74c7573a9c1).

- [`math\linear\arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9505)

  prints current SIMD path in general

  **Call shape [`glm_arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9505):**

  ```lm2
  math\linear\cglm\arch_print_name(input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L105) · [io.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ea3957ebcddba47).

- [`math\linear\clamp`](../../docs/core_catalog/bindings/math.lm2#L16673)

  clamp a number between min and max

  **Call shape [`glm_clamp`](../../docs/core_catalog/bindings/math.lm2#L16673):**

  ```lm2
  math\linear\cglm\clamp(input_val input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L182) · [util.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b9c75118d6b4929).

- [`math\linear\clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L16653)

  clamp a number to zero and one

  **Call shape [`glm_clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L16653):**

  ```lm2
  math\linear\cglm\clamp_zo(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L195) · [util.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb5cb30a5258e6fa).

- [`math\linear\deg`](../../docs/core_catalog/bindings/math.lm2#L16224)

  convert radians to degree

  **Call shape [`glm_deg`](../../docs/core_catalog/bindings/math.lm2#L16224):**

  ```lm2
  math\linear\cglm\deg(input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L78) · [util.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa2c1a7627ff263c).

- [`math\linear\eq`](../../docs/core_catalog/bindings/math.lm2#L15748)

  check if two float equal with using EPSILON

  **Call shape [`glm_eq`](../../docs/core_catalog/bindings/math.lm2#L15748):**

  ```lm2
  math\linear\cglm\eq(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:315](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L315) · [util.h:323](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea397df27d00e438).

- [`math\linear\imax`](../../docs/core_catalog/bindings/math.lm2#L16749)

  find maximum of given two values

  **Result:** largest of the two values

  **Call shape [`glm_imax`](../../docs/core_catalog/bindings/math.lm2#L16749):**

  ```lm2
  math\linear\cglm\imax(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L166) · [util.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3041c9f6ae823a45).

- [`math\linear\imin`](../../docs/core_catalog/bindings/math.lm2#L16757)

  find minimum of given two values

  **Result:** smallest of the two values

  **Call shape [`glm_imin`](../../docs/core_catalog/bindings/math.lm2#L16757):**

  ```lm2
  math\linear\cglm\imin(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L150) · [util.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08bf4a226025e09).

- [`math\linear\make_deg`](../../docs/core_catalog/bindings/math.lm2#L27823)

  convert existing radians to degree. this will override radians value

  **Call shape [`glm_make_deg`](../../docs/core_catalog/bindings/math.lm2#L27823):**

  ```lm2
  math\linear\cglm\make_deg(input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L100) · [util.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e365e07fc78c2c1).

- [`math\linear\make_rad`](../../docs/core_catalog/bindings/math.lm2#L27814)

  convert existing degree to radians. this will override degrees value

  **Call shape [`glm_make_rad`](../../docs/core_catalog/bindings/math.lm2#L27814):**

  ```lm2
  math\linear\cglm\make_rad(input_deg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L89) · [util.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d35a809b957ef7b7).

- [`math\linear\max`](../../docs/core_catalog/bindings/math.lm2#L15729)

  find maximum of given two values

  **Call shape [`glm_max`](../../docs/core_catalog/bindings/math.lm2#L15729):**

  ```lm2
  math\linear\cglm\max(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L136) · [util.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4655a1a723e649f8).

- [`math\linear\min`](../../docs/core_catalog/bindings/math.lm2#L15736)

  find minimum of given two values

  **Call shape [`glm_min`](../../docs/core_catalog/bindings/math.lm2#L15736):**

  ```lm2
  math\linear\cglm\min(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L122) · [util.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba1f1e5c7bb04976).

- [`math\linear\percent`](../../docs/core_catalog/bindings/math.lm2#L16011)

  percentage of current value between start and end value

  **Call shape [`glm_percent`](../../docs/core_catalog/bindings/math.lm2#L16011):**

  ```lm2
  math\linear\cglm\percent(input_from input_to input_current)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:327](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L327) · [util.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db998023a8d4af9b).

- [`math\linear\percentc`](../../docs/core_catalog/bindings/math.lm2#L16019)

  clamped percentage of current value between start and end value

  **Call shape [`glm_percentc`](../../docs/core_catalog/bindings/math.lm2#L16019):**

  ```lm2
  math\linear\cglm\percentc(input_from input_to input_current)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L347) · [util.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3c8f7775dde7b04).

- [`math\linear\pow2`](../../docs/core_catalog/bindings/math.lm2#L16720)

  multiplies given parameter with itself = x * x or powf(x, 2)

  **Call shape [`glm_pow2`](../../docs/core_catalog/bindings/math.lm2#L16720):**

  ```lm2
  math\linear\cglm\pow2(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L111) · [util.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79a6696ba8eccf8f).

- [`math\linear\rad`](../../docs/core_catalog/bindings/math.lm2#L15913)

  convert degree to radians

  **Call shape [`glm_rad`](../../docs/core_catalog/bindings/math.lm2#L15913):**

  ```lm2
  math\linear\cglm\rad(input_deg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L67) · [util.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c92b1e964bf1b08f).

- [`math\linear\sign`](../../docs/core_catalog/bindings/math.lm2#L16767)

  get sign of 32 bit integer as +1, -1, 0

  **Call shape [`glm_sign`](../../docs/core_catalog/bindings/math.lm2#L16767):**

  ```lm2
  math\linear\cglm\sign(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L41) · [util.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6a42943e1541c55).

- [`math\linear\signf`](../../docs/core_catalog/bindings/math.lm2#L16659)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_signf`](../../docs/core_catalog/bindings/math.lm2#L16659):**

  ```lm2
  math\linear\cglm\signf(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L54) · [util.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f804af333bd69550).

- [`math\linear\step`](../../docs/core_catalog/bindings/math.lm2#L15940)

  threshold function

  **Result:** returns 0.0 if x < edge, else 1.0

  **Call shape [`glm_step`](../../docs/core_catalog/bindings/math.lm2#L15940):**

  ```lm2
  math\linear\cglm\step(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L236) · [util.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e36f5d7584ee4b2).

- [`math\linear\swapf`](../../docs/core_catalog/bindings/math.lm2#L9517)

  swap two float values

  **Call shape [`glm_swapf`](../../docs/core_catalog/bindings/math.lm2#L9517):**

  ```lm2
  math\linear\cglm\swapf(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [util.h:360](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L360) · [util.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_271834d97495eeef).

- [`math\linear\print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L31026)

  All print_*() functions have interface similar to fprintf().

  **Call shape [`print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L31026):**

  ```lm2
  math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixstring.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L13) · [fixstring.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_53fa2f5972d1b2e0).

- [`math\linear\print_mf16`](../../docs/core_catalog/bindings/math.lm2#L31037)

  **Call shape [`print_mf16`](../../docs/core_catalog/bindings/math.lm2#L31037):**

  ```lm2
  math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixstring.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_a489ae06ca7ad3c9).

- [`math\linear\print_qf16`](../../docs/core_catalog/bindings/math.lm2#L31048)

  **Call shape [`print_qf16`](../../docs/core_catalog/bindings/math.lm2#L31048):**

  ```lm2
  math\linear\libfixmatrix\print_qf16(input_stream input_quat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixstring.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2025b4c3e6e2cbd4).

- [`math\linear\print_v2d`](../../docs/core_catalog/bindings/math.lm2#L31059)

  **Call shape [`print_v2d`](../../docs/core_catalog/bindings/math.lm2#L31059):**

  ```lm2
  math\linear\libfixmatrix\print_v2d(input_stream input_vector)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixstring.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c621a06c648f2082).

- [`math\linear\print_v3d`](../../docs/core_catalog/bindings/math.lm2#L31070)

  **Call shape [`print_v3d`](../../docs/core_catalog/bindings/math.lm2#L31070):**

  ```lm2
  math\linear\libfixmatrix\print_v3d(input_stream input_vector)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixstring.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e8fd47bd9eae80d1).

[All operator groups](../operators.en.md)
