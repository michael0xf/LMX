# Linear algebra

Linear algebra — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Named matrix methods operate on an entire matrix. Vector and matrix adapters specify dimensions, element types and result storage in their signatures: `vec3` holds three `float` values, `ivec3` three `int` values, and `dest` identifies the output storage.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Multiplying two matrices

This uses liquid-dsp's `matrixf_mul`. The caller prepares three native `float` buffers and keeps them alive until the call returns.

| Arguments | Meaning |
| --- | --- |
| `x` | Input matrix with `rows × inner` elements. |
| `y` | Input matrix with `inner × columns` elements. |
| `z` | Separate writable storage for `rows × columns` result elements. |
| `rows`, `inner`, `columns` | Matrix dimensions in elements; the call uses the same shared dimension for both inputs. |

```lm2
MatrixProduct:
    @float: x y z
    uint: rows inner columns
    return: int
    run:
        return: audio.dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

For example, a 2 × 3 matrix multiplied by a 3 × 4 matrix gives a 2 × 4 matrix. The common dimension `inner` is 3. Reserve room for eight numbers in `z`. The method returns a status code.

[`audio.dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20090) · [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

## Matrix methods

These methods operate on the whole matrix. Their dimensions, result profiles and numerical parameters are described in the matrix contracts.

| Method | Action |
| --- | --- |
| `math.linear\inv(A)` | Inverse of a square nonsingular matrix. |
| `math.linear\transpose(A)` | Transpose without complex conjugation. |
| `math.linear\adjoint(A)` | Conjugate transpose. |
| `math.linear\det(A)` | Determinant of a square matrix. |
| `math.linear\slogdet(A)` | Determinant sign or phase and log absolute value: sign and logAbsDet. |
| `math.linear\trace(A)` | Sum of main-diagonal elements. |
| `math.linear\rank(A)` | Algebraic or numerical matrix rank. |
| `math.linear\norm(A)` | Matrix norm; Frobenius by default. |
| `math.linear\cond(A)` | Condition number; order := 2 by default. |
| `math.linear\lu(A)` | LU factorization with the profile-defined permutations. |
| `math.linear\qr(A)` | QR factorization. |
| `math.linear\cholesky(A)` | Cholesky factorization of a positive-definite matrix. |
| `math.linear\eig(A)` | Eigenvalues and selected eigenvectors. |
| `math.linear\svd(A)` | Singular value decomposition. |
| `math.linear\schur(A)` | Schur decomposition. |
| `math.linear\pinv(A)` | Pseudoinverse. |
| `math.linear\nullspace(A)` | Basis of the matrix null space. |
| `math.linear\leastSquares(A, B)` | Least-squares solution. |
| `math.linear\kron(A, B)` | Kronecker product. |
| `math.linear\exp(A)` | Matrix exponential. |
| `math.linear\log(A)` | Matrix logarithm. |
| `math.linear\sqrt(A)` | Matrix square root. |
| `math.linear\sin(A)` | Matrix sine. |
| `math.linear\cos(A)` | Matrix cosine. |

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

- [`math.linear\luminance`](../../docs/core_catalog/bindings/math.lm2#L25940)

  averages the color channels into one value

  **Call shape [`glm_luminance`](../../docs/core_catalog/bindings/math.lm2#L25940):**

  ```lm2
  math.linear\cglm\luminance(input_rgb)
  ```

  <a id="worked-capi_16b5adbc4650f446"></a>
  **LMX example · `glm_luminance`**

  Compare pure green with half the luminance of white. Use rgb components 0, 1 and 0.

  ```lm2
  brightness :float math.linear\cglm\luminance(rgb)
  bright :int (brightness > 0.5)
  ```

  The green channel contributes about 0.715, so the test passes.

  **Implementation in header:** [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-21) · [LMX adapter: math.lm2:25934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25934)

  Source: [color.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-14) · [LMX adapter: math.lm2:25934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25934) · [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-21) · [LMX adapter: math.lm2:25934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25934)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16b5adbc4650f446).

  <a id="reading-method-capi_16b5adbc4650f446"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L26902)

  averages the color channels into one value

  **Call shape [`glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L26902):**

  ```lm2
  math.linear\cglm\glms_luminance(input_rgb)
  ```

  **Implementation in header:** [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-23) · [LMX adapter: math.lm2:26896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26896)

  Source: [color.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-16) · [LMX adapter: math.lm2:26896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26896) · [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-23) · [LMX adapter: math.lm2:26896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26896)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1674b50997c9926).

  <a id="reading-method-capi_a1674b50997c9926"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="purpose-utilities"></a>
## Numeric conversions and comparisons

| Arguments | Meaning and use |
| --- | --- |
| `rad`, `deg` | An angle in radians or degrees for unit conversion. |
| `a`, `b`, `val`, `x` | Scalar values for comparison, rounding and other numeric operations. |
| `from`, `to`, `current`, `minVal`, `maxVal`, `edge`, `value` | Interval bounds, the current value or the operation’s threshold. |
| `vector`, `matrix`, `quat`, `stream`, `ostream`, `width`, `decimals` | Object and output stream; for Q16.16, `width` sets field width and `decimals` the decimal places. |

- [`math.linear\arch_print`](../../docs/core_catalog/bindings/math.lm2#L8605)

  prints current SIMD path in general

  **Call shape [`glm_arch_print`](../../docs/core_catalog/bindings/math.lm2#L8605):**

  ```lm2
  math.linear\cglm\arch_print(input_ostream)
  ```

  **Implementation in header:** [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-82) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8600)

  Source: [io.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-75) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8600) · [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-82) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4369e74c7573a9c1).

  <a id="reading-method-capi_4369e74c7573a9c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L8611)

  prints current SIMD path in general

  **Call shape [`glm_arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L8611):**

  ```lm2
  math.linear\cglm\arch_print_name(input_ostream)
  ```

  **Implementation in header:** [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-112) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8600)

  Source: [io.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-105) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8600) · [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-112) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ea3957ebcddba47).

  <a id="reading-method-capi_7ea3957ebcddba47"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\clamp`](../../docs/core_catalog/bindings/math.lm2#L9725)

  clamp a number between min and max

  **Call shape [`glm_clamp`](../../docs/core_catalog/bindings/math.lm2#L9725):**

  ```lm2
  math.linear\cglm\clamp(input_val input_minVal input_maxVal)
  ```

  **Implementation in header:** [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-191) · [LMX adapter: math.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9717)

  Source: [util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-182) · [LMX adapter: math.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9717) · [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-191) · [LMX adapter: math.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9717)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b9c75118d6b4929).

  <a id="reading-method-capi_6b9c75118d6b4929"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L9707)

  clamp a number to zero and one

  **Call shape [`glm_clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L9707):**

  ```lm2
  math.linear\cglm\clamp_zo(input_val)
  ```

  **Implementation in header:** [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-202) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9701)

  Source: [util.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-195) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9701) · [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-202) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb5cb30a5258e6fa).

  <a id="reading-method-capi_eb5cb30a5258e6fa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\deg`](../../docs/core_catalog/bindings/math.lm2#L9283)

  convert radians to degree

  **Call shape [`glm_deg`](../../docs/core_catalog/bindings/math.lm2#L9283):**

  ```lm2
  math.linear\cglm\deg(input_rad)
  ```

  **Implementation in header:** [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-85) · [LMX adapter: math.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9277)

  Source: [util.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-78) · [LMX adapter: math.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9277) · [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-85) · [LMX adapter: math.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa2c1a7627ff263c).

  <a id="reading-method-capi_aa2c1a7627ff263c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\eq`](../../docs/core_catalog/bindings/math.lm2#L8830)

  check if two float equal with using EPSILON

  **Call shape [`glm_eq`](../../docs/core_catalog/bindings/math.lm2#L8830):**

  ```lm2
  math.linear\cglm\eq(input_a input_b)
  ```

  **Implementation in header:** [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-323) · [LMX adapter: math.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8823)

  Source: [util.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-315) · [LMX adapter: math.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8823) · [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-323) · [LMX adapter: math.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8823)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea397df27d00e438).

  <a id="reading-method-capi_ea397df27d00e438"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\imax`](../../docs/core_catalog/bindings/math.lm2#L9825)

  find maximum of given two values

  **Result:** largest of the two values

  **Call shape [`glm_imax`](../../docs/core_catalog/bindings/math.lm2#L9825):**

  ```lm2
  math.linear\cglm\imax(input_a input_b)
  ```

  **Implementation in header:** [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-176) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9817)

  Source: [util.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-166) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9817) · [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-176) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9817)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3041c9f6ae823a45).

  <a id="reading-method-capi_3041c9f6ae823a45"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\imin`](../../docs/core_catalog/bindings/math.lm2#L9833)

  find minimum of given two values

  **Result:** smallest of the two values

  **Call shape [`glm_imin`](../../docs/core_catalog/bindings/math.lm2#L9833):**

  ```lm2
  math.linear\cglm\imin(input_a input_b)
  ```

  **Implementation in header:** [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-160) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9817)

  Source: [util.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-150) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9817) · [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-160) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9817)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08bf4a226025e09).

  <a id="reading-method-capi_c08bf4a226025e09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\make_deg`](../../docs/core_catalog/bindings/math.lm2#L23998)

  convert existing radians to degree. this will override radians value

  **Call shape [`glm_make_deg`](../../docs/core_catalog/bindings/math.lm2#L23998):**

  ```lm2
  math.linear\cglm\make_deg(input_rad)
  ```

  **Implementation in header:** [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-107) · [LMX adapter: math.lm2:23993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23993)

  Source: [util.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-100) · [LMX adapter: math.lm2:23993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23993) · [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-107) · [LMX adapter: math.lm2:23993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23993)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e365e07fc78c2c1).

  <a id="reading-method-capi_1e365e07fc78c2c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\make_rad`](../../docs/core_catalog/bindings/math.lm2#L23989)

  convert existing degree to radians. this will override degrees value

  **Call shape [`glm_make_rad`](../../docs/core_catalog/bindings/math.lm2#L23989):**

  ```lm2
  math.linear\cglm\make_rad(input_deg)
  ```

  **Implementation in header:** [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-96) · [LMX adapter: math.lm2:23984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23984)

  Source: [util.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-89) · [LMX adapter: math.lm2:23984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23984) · [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-96) · [LMX adapter: math.lm2:23984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23984)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d35a809b957ef7b7).

  <a id="reading-method-capi_d35a809b957ef7b7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\max`](../../docs/core_catalog/bindings/math.lm2#L8812)

  find maximum of given two values

  **Call shape [`glm_max`](../../docs/core_catalog/bindings/math.lm2#L8812):**

  ```lm2
  math.linear\cglm\max(input_a input_b)
  ```

  **Implementation in header:** [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-144) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8805)

  Source: [util.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-136) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8805) · [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-144) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8805)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4655a1a723e649f8).

  <a id="reading-method-capi_4655a1a723e649f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\min`](../../docs/core_catalog/bindings/math.lm2#L8819)

  find minimum of given two values

  **Call shape [`glm_min`](../../docs/core_catalog/bindings/math.lm2#L8819):**

  ```lm2
  math.linear\cglm\min(input_a input_b)
  ```

  **Implementation in header:** [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-130) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8805)

  Source: [util.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-122) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8805) · [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-130) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8805)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba1f1e5c7bb04976).

  <a id="reading-method-capi_ba1f1e5c7bb04976"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\percent`](../../docs/core_catalog/bindings/math.lm2#L9081)

  percentage of current value between start and end value

  **Call shape [`glm_percent`](../../docs/core_catalog/bindings/math.lm2#L9081):**

  ```lm2
  math.linear\cglm\percent(input_from input_to input_current)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  maybe fraction could be alternative name.

  </details>

  **Implementation in header:** [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-338) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9073)

  Source: [util.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-327) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9073) · [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-338) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9073)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db998023a8d4af9b).

  <a id="reading-method-capi_db998023a8d4af9b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\percentc`](../../docs/core_catalog/bindings/math.lm2#L9089)

  clamped percentage of current value between start and end value

  **Call shape [`glm_percentc`](../../docs/core_catalog/bindings/math.lm2#L9089):**

  ```lm2
  math.linear\cglm\percentc(input_from input_to input_current)
  ```

  **Implementation in header:** [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-356) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9073)

  Source: [util.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-347) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9073) · [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-356) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9073)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3c8f7775dde7b04).

  <a id="reading-method-capi_b3c8f7775dde7b04"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

  <a id="scenario-cglm-bounded-progress"></a>
  **A progress scale with bounded endpoints**

  A sensor has a working range from 20 to 80. Convert readings 10, 35, and 90 to progress fractions. percentc limits each fraction to zero through one, and lerpc maps it to a bar length of 0 through 200 pixels.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CglmBoundedProgress:
      return: int
      run:
          [3]float:
              readings := [10.0, 35.0, 90.0]
              expected := [0.0, 50.0, 200.0]
          i :int 0
          while: i < 3
              float:
                  fraction := math.linear\percentc(20.0 80.0 readings[i])
                  pixels := math.linear\lerpc(0.0 200.0 fraction)
              standard.assert(pixels = expected[i])
              i := i + 1
          standard.puts("progress bars = 0, 50, 200 pixels")
          return: 0
  ```

  The fractions are 0, 0.25, and 1, producing bar lengths 0, 50, and 200 pixels. Out-of-range readings keep the indicator within its bounds.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-bounded-progress.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-bounded-progress.lm3&lang=en&ref=main#line-1)

- [`math.linear\pow2`](../../docs/core_catalog/bindings/math.lm2#L9772)

  multiplies given parameter with itself = x * x or powf(x, 2)

  **Call shape [`glm_pow2`](../../docs/core_catalog/bindings/math.lm2#L9772):**

  ```lm2
  math.linear\cglm\pow2(input_x)
  ```

  **Implementation in header:** [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-118) · [LMX adapter: math.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9766)

  Source: [util.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-111) · [LMX adapter: math.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9766) · [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-118) · [LMX adapter: math.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9766)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79a6696ba8eccf8f).

  <a id="reading-method-capi_79a6696ba8eccf8f"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\rad`](../../docs/core_catalog/bindings/math.lm2#L8991)

  convert degree to radians

  **Call shape [`glm_rad`](../../docs/core_catalog/bindings/math.lm2#L8991):**

  ```lm2
  math.linear\cglm\rad(input_deg)
  ```

  **Implementation in header:** [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-74) · [LMX adapter: math.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8985)

  Source: [util.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-67) · [LMX adapter: math.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8985) · [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-74) · [LMX adapter: math.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8985)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c92b1e964bf1b08f).

  <a id="reading-method-capi_c92b1e964bf1b08f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\sign`](../../docs/core_catalog/bindings/math.lm2#L9843)

  get sign of 32 bit integer as +1, -1, 0

  **Call shape [`glm_sign`](../../docs/core_catalog/bindings/math.lm2#L9843):**

  ```lm2
  math.linear\cglm\sign(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero input

  </details>

  **Implementation in header:** [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-50) · [LMX adapter: math.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9837)

  Source: [util.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-41) · [LMX adapter: math.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9837) · [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-50) · [LMX adapter: math.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6a42943e1541c55).

  <a id="reading-method-capi_e6a42943e1541c55"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\signf`](../../docs/core_catalog/bindings/math.lm2#L9713)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_signf`](../../docs/core_catalog/bindings/math.lm2#L9713):**

  ```lm2
  math.linear\cglm\signf(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero/NaN input

  </details>

  **Implementation in header:** [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-63) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9701)

  Source: [util.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-54) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9701) · [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-63) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f804af333bd69550).

  <a id="reading-method-capi_f804af333bd69550"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\step`](../../docs/core_catalog/bindings/math.lm2#L9015)

  threshold function

  **Result:** returns 0.0 if x < edge, else 1.0

  **Call shape [`glm_step`](../../docs/core_catalog/bindings/math.lm2#L9015):**

  ```lm2
  math.linear\cglm\step(input_edge input_x)
  ```

  <a id="worked-capi_6e36f5d7584ee4b2"></a>
  **LMX example · `glm_step`**

  Compare a signal with a threshold of 0.6.

  ```lm2
  float:
      threshold := 0.6
      level := 0.8
      high := math.linear\cglm\step(threshold level)
  ```

  The signal exceeds the threshold, so `high` is 1.

  **Implementation in header:** [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-245) · [LMX adapter: math.lm2:9007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9007)

  Source: [util.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-236) · [LMX adapter: math.lm2:9007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9007) · [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-245) · [LMX adapter: math.lm2:9007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9007)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e36f5d7584ee4b2).

  <a id="reading-method-capi_6e36f5d7584ee4b2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\swapf`](../../docs/core_catalog/bindings/math.lm2#L9799)

  swap two float values

  **Call shape [`glm_swapf`](../../docs/core_catalog/bindings/math.lm2#L9799):**

  ```lm2
  math.linear\cglm\swapf(input_a input_b)
  ```

  **Implementation in header:** [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-368) · [LMX adapter: math.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9793)

  Source: [util.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-360) · [LMX adapter: math.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9793) · [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-368) · [LMX adapter: math.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9793)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_271834d97495eeef).

  <a id="reading-method-capi_271834d97495eeef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L32333)

  All print_*() functions have interface similar to fprintf().

  **Call shape [`print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L32333):**

  ```lm2
  math.linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
  ```

  **C implementation:** [fixstring.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-4)

  Source: [fixstring.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-13) · [LMX adapter: math.lm2:32323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32323) · [fixstring.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-15) · [LMX adapter: math.lm2:32323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32323)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_53fa2f5972d1b2e0).

  <a id="reading-method-capi_53fa2f5972d1b2e0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\print_mf16`](../../docs/core_catalog/bindings/math.lm2#L32344)

  **Call shape [`print_mf16`](../../docs/core_catalog/bindings/math.lm2#L32344):**

  ```lm2
  math.linear\libfixmatrix\print_mf16(input_stream input_matrix)
  ```

  **C implementation:** [fixstring.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-20)

  Source: [fixstring.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-16) · [LMX adapter: math.lm2:32338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32338)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_a489ae06ca7ad3c9).

  <a id="reading-method-capi_a489ae06ca7ad3c9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\print_qf16`](../../docs/core_catalog/bindings/math.lm2#L32355)

  **Call shape [`print_qf16`](../../docs/core_catalog/bindings/math.lm2#L32355):**

  ```lm2
  math.linear\libfixmatrix\print_qf16(input_stream input_quat)
  ```

  **C implementation:** [fixstring.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-40)

  Source: [fixstring.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-17) · [LMX adapter: math.lm2:32349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32349)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2025b4c3e6e2cbd4).

  <a id="reading-method-capi_2025b4c3e6e2cbd4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\print_v2d`](../../docs/core_catalog/bindings/math.lm2#L32366)

  **Call shape [`print_v2d`](../../docs/core_catalog/bindings/math.lm2#L32366):**

  ```lm2
  math.linear\libfixmatrix\print_v2d(input_stream input_vector)
  ```

  **C implementation:** [fixstring.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-63)

  Source: [fixstring.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-19) · [LMX adapter: math.lm2:32360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32360)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c621a06c648f2082).

  <a id="reading-method-capi_c621a06c648f2082"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\print_v3d`](../../docs/core_catalog/bindings/math.lm2#L32377)

  **Call shape [`print_v3d`](../../docs/core_catalog/bindings/math.lm2#L32377):**

  ```lm2
  math.linear\libfixmatrix\print_v3d(input_stream input_vector)
  ```

  **C implementation:** [fixstring.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-52)

  Source: [fixstring.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-18) · [LMX adapter: math.lm2:32371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e8fd47bd9eae80d1).

  <a id="reading-method-capi_e8fd47bd9eae80d1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md)
