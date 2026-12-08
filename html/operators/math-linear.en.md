# Linear algebra

Linear algebra — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Named matrix methods operate on an entire matrix. Vector and matrix adapters specify dimensions, element types and result storage in their signatures: `vec3` holds three `float` values, `ivec3` three `int` values, and `dest` identifies the output storage.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33366) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21330) · [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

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

- [`math\linear\luminance`](../../docs/core_catalog/bindings/math.lm2#L27185)

  averages the color channels into one value

  **Call shape [`glm_luminance`](../../docs/core_catalog/bindings/math.lm2#L27185):**

  ```lm2
  math\linear\cglm\luminance(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-21)

  Source: [color.h:14](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/color.h#L14) · [color.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/color.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16b5adbc4650f446).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L28169)

  averages the color channels into one value

  **Call shape [`glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L28169):**

  ```lm2
  math\linear\cglm\glms_luminance(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-23)

  Source: [color.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/color.h#L16) · [color.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/color.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1674b50997c9926).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="purpose-utilities"></a>
## Numeric conversions and comparisons

| Arguments | Meaning and use |
| --- | --- |
| `rad`, `deg` | An angle in radians or degrees for unit conversion. |
| `a`, `b`, `val`, `x` | Scalar values for comparison, rounding and other numeric operations. |
| `from`, `to`, `current`, `minVal`, `maxVal`, `edge`, `value` | Interval bounds, the current value or the operation’s threshold. |
| `vector`, `matrix`, `quat`, `stream`, `ostream`, `width`, `decimals` | Object and output stream; for Q16.16, `width` sets field width and `decimals` the decimal places. |

- [`math\linear\arch_print`](../../docs/core_catalog/bindings/math.lm2#L8998)

  prints current SIMD path in general

  **Call shape [`glm_arch_print`](../../docs/core_catalog/bindings/math.lm2#L8998):**

  ```lm2
  math\linear\cglm\arch_print(input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-82)

  Source: [io.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L75) · [io.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4369e74c7573a9c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9004)

  prints current SIMD path in general

  **Call shape [`glm_arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9004):**

  ```lm2
  math\linear\cglm\arch_print_name(input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-112)

  Source: [io.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L105) · [io.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ea3957ebcddba47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\clamp`](../../docs/core_catalog/bindings/math.lm2#L10172)

  clamp a number between min and max

  **Call shape [`glm_clamp`](../../docs/core_catalog/bindings/math.lm2#L10172):**

  ```lm2
  math\linear\cglm\clamp(input_val input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-191)

  Source: [util.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L182) · [util.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b9c75118d6b4929).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L10152)

  clamp a number to zero and one

  **Call shape [`glm_clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L10152):**

  ```lm2
  math\linear\cglm\clamp_zo(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-202)

  Source: [util.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L195) · [util.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb5cb30a5258e6fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\deg`](../../docs/core_catalog/bindings/math.lm2#L9712)

  convert radians to degree

  **Call shape [`glm_deg`](../../docs/core_catalog/bindings/math.lm2#L9712):**

  ```lm2
  math\linear\cglm\deg(input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-85)

  Source: [util.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L78) · [util.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa2c1a7627ff263c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\eq`](../../docs/core_catalog/bindings/math.lm2#L9236)

  check if two float equal with using EPSILON

  **Call shape [`glm_eq`](../../docs/core_catalog/bindings/math.lm2#L9236):**

  ```lm2
  math\linear\cglm\eq(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-323)

  Source: [util.h:315](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L315) · [util.h:323](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea397df27d00e438).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\imax`](../../docs/core_catalog/bindings/math.lm2#L10296)

  find maximum of given two values

  **Result:** largest of the two values

  **Call shape [`glm_imax`](../../docs/core_catalog/bindings/math.lm2#L10296):**

  ```lm2
  math\linear\cglm\imax(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-176)

  Source: [util.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L166) · [util.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3041c9f6ae823a45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\imin`](../../docs/core_catalog/bindings/math.lm2#L10304)

  find minimum of given two values

  **Result:** smallest of the two values

  **Call shape [`glm_imin`](../../docs/core_catalog/bindings/math.lm2#L10304):**

  ```lm2
  math\linear\cglm\imin(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-160)

  Source: [util.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L150) · [util.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08bf4a226025e09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\make_deg`](../../docs/core_catalog/bindings/math.lm2#L25053)

  convert existing radians to degree. this will override radians value

  **Call shape [`glm_make_deg`](../../docs/core_catalog/bindings/math.lm2#L25053):**

  ```lm2
  math\linear\cglm\make_deg(input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-107)

  Source: [util.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L100) · [util.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e365e07fc78c2c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\make_rad`](../../docs/core_catalog/bindings/math.lm2#L25044)

  convert existing degree to radians. this will override degrees value

  **Call shape [`glm_make_rad`](../../docs/core_catalog/bindings/math.lm2#L25044):**

  ```lm2
  math\linear\cglm\make_rad(input_deg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-96)

  Source: [util.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L89) · [util.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d35a809b957ef7b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\max`](../../docs/core_catalog/bindings/math.lm2#L9217)

  find maximum of given two values

  **Call shape [`glm_max`](../../docs/core_catalog/bindings/math.lm2#L9217):**

  ```lm2
  math\linear\cglm\max(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-144)

  Source: [util.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L136) · [util.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4655a1a723e649f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\min`](../../docs/core_catalog/bindings/math.lm2#L9224)

  find minimum of given two values

  **Call shape [`glm_min`](../../docs/core_catalog/bindings/math.lm2#L9224):**

  ```lm2
  math\linear\cglm\min(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-130)

  Source: [util.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L122) · [util.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba1f1e5c7bb04976).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\percent`](../../docs/core_catalog/bindings/math.lm2#L9499)

  percentage of current value between start and end value

  **Call shape [`glm_percent`](../../docs/core_catalog/bindings/math.lm2#L9499):**

  ```lm2
  math\linear\cglm\percent(input_from input_to input_current)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-338)

  Source: [util.h:327](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L327) · [util.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db998023a8d4af9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\percentc`](../../docs/core_catalog/bindings/math.lm2#L9507)

  clamped percentage of current value between start and end value

  **Call shape [`glm_percentc`](../../docs/core_catalog/bindings/math.lm2#L9507):**

  ```lm2
  math\linear\cglm\percentc(input_from input_to input_current)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-356)

  Source: [util.h:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L347) · [util.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3c8f7775dde7b04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\pow2`](../../docs/core_catalog/bindings/math.lm2#L10219)

  multiplies given parameter with itself = x * x or powf(x, 2)

  **Call shape [`glm_pow2`](../../docs/core_catalog/bindings/math.lm2#L10219):**

  ```lm2
  math\linear\cglm\pow2(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-118)

  Source: [util.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L111) · [util.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79a6696ba8eccf8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rad`](../../docs/core_catalog/bindings/math.lm2#L9401)

  convert degree to radians

  **Call shape [`glm_rad`](../../docs/core_catalog/bindings/math.lm2#L9401):**

  ```lm2
  math\linear\cglm\rad(input_deg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-74)

  Source: [util.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L67) · [util.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c92b1e964bf1b08f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sign`](../../docs/core_catalog/bindings/math.lm2#L10314)

  get sign of 32 bit integer as +1, -1, 0

  **Call shape [`glm_sign`](../../docs/core_catalog/bindings/math.lm2#L10314):**

  ```lm2
  math\linear\cglm\sign(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-50)

  Source: [util.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L41) · [util.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6a42943e1541c55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\signf`](../../docs/core_catalog/bindings/math.lm2#L10158)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_signf`](../../docs/core_catalog/bindings/math.lm2#L10158):**

  ```lm2
  math\linear\cglm\signf(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-63)

  Source: [util.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L54) · [util.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f804af333bd69550).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\step`](../../docs/core_catalog/bindings/math.lm2#L9428)

  threshold function

  **Result:** returns 0.0 if x < edge, else 1.0

  **Call shape [`glm_step`](../../docs/core_catalog/bindings/math.lm2#L9428):**

  ```lm2
  math\linear\cglm\step(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-245)

  Source: [util.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L236) · [util.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e36f5d7584ee4b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\swapf`](../../docs/core_catalog/bindings/math.lm2#L10250)

  swap two float values

  **Call shape [`glm_swapf`](../../docs/core_catalog/bindings/math.lm2#L10250):**

  ```lm2
  math\linear\cglm\swapf(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-368)

  Source: [util.h:360](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L360) · [util.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_271834d97495eeef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L33450)

  All print_*() functions have interface similar to fprintf().

  **Call shape [`print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L33450):**

  ```lm2
  math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixstring.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-4)

  Source: [fixstring.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L13) · [fixstring.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_53fa2f5972d1b2e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_mf16`](../../docs/core_catalog/bindings/math.lm2#L33461)

  **Call shape [`print_mf16`](../../docs/core_catalog/bindings/math.lm2#L33461):**

  ```lm2
  math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixstring.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-20)

  Source: [fixstring.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_a489ae06ca7ad3c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_qf16`](../../docs/core_catalog/bindings/math.lm2#L33472)

  **Call shape [`print_qf16`](../../docs/core_catalog/bindings/math.lm2#L33472):**

  ```lm2
  math\linear\libfixmatrix\print_qf16(input_stream input_quat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixstring.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-40)

  Source: [fixstring.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2025b4c3e6e2cbd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_v2d`](../../docs/core_catalog/bindings/math.lm2#L33483)

  **Call shape [`print_v2d`](../../docs/core_catalog/bindings/math.lm2#L33483):**

  ```lm2
  math\linear\libfixmatrix\print_v2d(input_stream input_vector)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixstring.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-63)

  Source: [fixstring.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c621a06c648f2082).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_v3d`](../../docs/core_catalog/bindings/math.lm2#L33494)

  **Call shape [`print_v3d`](../../docs/core_catalog/bindings/math.lm2#L33494):**

  ```lm2
  math\linear\libfixmatrix\print_v3d(input_stream input_vector)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixstring.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-52)

  Source: [fixstring.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e8fd47bd9eae80d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

[All operator groups](../operators.en.md)
