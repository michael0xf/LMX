# Linear algebra

Linear algebra — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Named matrix methods operate on an entire matrix. Vector and matrix adapters specify dimensions, element types and result storage in their signatures: `vec3` holds three `float` values, `ivec3` three `int` values, and `dest` identifies the output storage.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8999) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33097) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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
    @float: x
    @float: y
    @float: z
    uint: rows
    uint: inner
    uint: columns
    return: int
    run:
        return: audio\dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

For example, a 2 × 3 matrix multiplied by a 3 × 4 matrix gives a 2 × 4 matrix. The common dimension `inner` is 3. Reserve room for eight numbers in `z`. The method returns a status code.

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498) · [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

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

- [`math\linear\luminance`](../../docs/core_catalog/bindings/math.lm2#L27030)

  averages the color channels into one value

  **Call shape [`glm_luminance`](../../docs/core_catalog/bindings/math.lm2#L27030):**

  ```lm2
  math\linear\cglm\luminance(input_rgb)
  ```

  <a id="worked-capi_16b5adbc4650f446"></a>
  **LMX example · `glm_luminance`**

  Compare pure green with half the luminance of white. Use rgb components 0, 1 and 0.

  ```lm2
  float: brightness := math\linear\cglm\luminance(rgb)
  int: bright := brightness > 0.5
  ```

  The green channel contributes about 0.715, so the test passes.

  **Implementation in header:** [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-21) · [LMX adapter: math.lm2:27024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27024)

  Source: [color.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-14) · [LMX adapter: math.lm2:27024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27024) · [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=en#line-21) · [LMX adapter: math.lm2:27024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27024)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16b5adbc4650f446).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L28024)

  averages the color channels into one value

  **Call shape [`glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L28024):**

  ```lm2
  math\linear\cglm\glms_luminance(input_rgb)
  ```

  **Implementation in header:** [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-23) · [LMX adapter: math.lm2:28018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28018)

  Source: [color.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-16) · [LMX adapter: math.lm2:28018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28018) · [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=en#line-23) · [LMX adapter: math.lm2:28018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28018)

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

- [`math\linear\arch_print`](../../docs/core_catalog/bindings/math.lm2#L9007)

  prints current SIMD path in general

  **Call shape [`glm_arch_print`](../../docs/core_catalog/bindings/math.lm2#L9007):**

  ```lm2
  math\linear\cglm\arch_print(input_ostream)
  ```

  **Implementation in header:** [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-82) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

  Source: [io.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-75) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002) · [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-82) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4369e74c7573a9c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9013)

  prints current SIMD path in general

  **Call shape [`glm_arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9013):**

  ```lm2
  math\linear\cglm\arch_print_name(input_ostream)
  ```

  **Implementation in header:** [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-112) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

  Source: [io.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-105) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002) · [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-112) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ea3957ebcddba47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\clamp`](../../docs/core_catalog/bindings/math.lm2#L10190)

  clamp a number between min and max

  **Call shape [`glm_clamp`](../../docs/core_catalog/bindings/math.lm2#L10190):**

  ```lm2
  math\linear\cglm\clamp(input_val input_minVal input_maxVal)
  ```

  **Implementation in header:** [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-191) · [LMX adapter: math.lm2:10180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10180)

  Source: [util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-182) · [LMX adapter: math.lm2:10180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10180) · [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-191) · [LMX adapter: math.lm2:10180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b9c75118d6b4929).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L10170)

  clamp a number to zero and one

  **Call shape [`glm_clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L10170):**

  ```lm2
  math\linear\cglm\clamp_zo(input_val)
  ```

  **Implementation in header:** [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-202) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164)

  Source: [util.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-195) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164) · [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-202) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb5cb30a5258e6fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\deg`](../../docs/core_catalog/bindings/math.lm2#L9730)

  convert radians to degree

  **Call shape [`glm_deg`](../../docs/core_catalog/bindings/math.lm2#L9730):**

  ```lm2
  math\linear\cglm\deg(input_rad)
  ```

  **Implementation in header:** [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-85) · [LMX adapter: math.lm2:9724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9724)

  Source: [util.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-78) · [LMX adapter: math.lm2:9724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9724) · [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-85) · [LMX adapter: math.lm2:9724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9724)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa2c1a7627ff263c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\eq`](../../docs/core_catalog/bindings/math.lm2#L9254)

  check if two float equal with using EPSILON

  **Call shape [`glm_eq`](../../docs/core_catalog/bindings/math.lm2#L9254):**

  ```lm2
  math\linear\cglm\eq(input_a input_b)
  ```

  **Implementation in header:** [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-323) · [LMX adapter: math.lm2:9246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9246)

  Source: [util.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-315) · [LMX adapter: math.lm2:9246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9246) · [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-323) · [LMX adapter: math.lm2:9246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9246)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea397df27d00e438).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\imax`](../../docs/core_catalog/bindings/math.lm2#L10315)

  find maximum of given two values

  **Result:** largest of the two values

  **Call shape [`glm_imax`](../../docs/core_catalog/bindings/math.lm2#L10315):**

  ```lm2
  math\linear\cglm\imax(input_a input_b)
  ```

  **Implementation in header:** [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-176) · [LMX adapter: math.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10306)

  Source: [util.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-166) · [LMX adapter: math.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10306) · [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-176) · [LMX adapter: math.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3041c9f6ae823a45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\imin`](../../docs/core_catalog/bindings/math.lm2#L10323)

  find minimum of given two values

  **Result:** smallest of the two values

  **Call shape [`glm_imin`](../../docs/core_catalog/bindings/math.lm2#L10323):**

  ```lm2
  math\linear\cglm\imin(input_a input_b)
  ```

  **Implementation in header:** [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-160) · [LMX adapter: math.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10306)

  Source: [util.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-150) · [LMX adapter: math.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10306) · [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-160) · [LMX adapter: math.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08bf4a226025e09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\make_deg`](../../docs/core_catalog/bindings/math.lm2#L24942)

  convert existing radians to degree. this will override radians value

  **Call shape [`glm_make_deg`](../../docs/core_catalog/bindings/math.lm2#L24942):**

  ```lm2
  math\linear\cglm\make_deg(input_rad)
  ```

  **Implementation in header:** [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-107) · [LMX adapter: math.lm2:24937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24937)

  Source: [util.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-100) · [LMX adapter: math.lm2:24937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24937) · [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-107) · [LMX adapter: math.lm2:24937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24937)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e365e07fc78c2c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\make_rad`](../../docs/core_catalog/bindings/math.lm2#L24933)

  convert existing degree to radians. this will override degrees value

  **Call shape [`glm_make_rad`](../../docs/core_catalog/bindings/math.lm2#L24933):**

  ```lm2
  math\linear\cglm\make_rad(input_deg)
  ```

  **Implementation in header:** [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-96) · [LMX adapter: math.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24928)

  Source: [util.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-89) · [LMX adapter: math.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24928) · [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-96) · [LMX adapter: math.lm2:24928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24928)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d35a809b957ef7b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\max`](../../docs/core_catalog/bindings/math.lm2#L9235)

  find maximum of given two values

  **Call shape [`glm_max`](../../docs/core_catalog/bindings/math.lm2#L9235):**

  ```lm2
  math\linear\cglm\max(input_a input_b)
  ```

  **Implementation in header:** [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-144) · [LMX adapter: math.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9227)

  Source: [util.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-136) · [LMX adapter: math.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9227) · [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-144) · [LMX adapter: math.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4655a1a723e649f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\min`](../../docs/core_catalog/bindings/math.lm2#L9242)

  find minimum of given two values

  **Call shape [`glm_min`](../../docs/core_catalog/bindings/math.lm2#L9242):**

  ```lm2
  math\linear\cglm\min(input_a input_b)
  ```

  **Implementation in header:** [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-130) · [LMX adapter: math.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9227)

  Source: [util.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-122) · [LMX adapter: math.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9227) · [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-130) · [LMX adapter: math.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba1f1e5c7bb04976).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\percent`](../../docs/core_catalog/bindings/math.lm2#L9517)

  percentage of current value between start and end value

  **Call shape [`glm_percent`](../../docs/core_catalog/bindings/math.lm2#L9517):**

  ```lm2
  math\linear\cglm\percent(input_from input_to input_current)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  maybe fraction could be alternative name.

  </details>

  **Implementation in header:** [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-338) · [LMX adapter: math.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9507)

  Source: [util.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-327) · [LMX adapter: math.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9507) · [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-338) · [LMX adapter: math.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db998023a8d4af9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\percentc`](../../docs/core_catalog/bindings/math.lm2#L9525)

  clamped percentage of current value between start and end value

  **Call shape [`glm_percentc`](../../docs/core_catalog/bindings/math.lm2#L9525):**

  ```lm2
  math\linear\cglm\percentc(input_from input_to input_current)
  ```

  **Implementation in header:** [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-356) · [LMX adapter: math.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9507)

  Source: [util.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-347) · [LMX adapter: math.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9507) · [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-356) · [LMX adapter: math.lm2:9507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3c8f7775dde7b04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

  <a id="scenario-cglm-bounded-progress"></a>
  **A progress scale with bounded endpoints**

  A sensor has a working range from 20 to 80. Convert readings 10, 35, and 90 to progress fractions. percentc limits each fraction to zero through one, and lerpc maps it to a bar length of 0 through 200 pixels.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CglmBoundedProgress:
      return: int
      run:
          [3]float: readings := [10.0, 35.0, 90.0]
          [3]float: expected := [0.0, 50.0, 200.0]
          int: i := 0
          while: i < 3
              float: fraction := math\linear\percentc(20.0 80.0 readings[i])
              float: pixels := math\linear\lerpc(0.0 200.0 fraction)
              Standard\assert(pixels = expected[i])
              i := i + 1
          Standard\puts("progress bars = 0, 50, 200 pixels")
          return: 0
  ```

  The fractions are 0, 0.25, and 1, producing bar lengths 0, 50, and 200 pixels. Out-of-range readings keep the indicator within its bounds.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-bounded-progress.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-bounded-progress.lm3&lang=en&ref=main#line-1)

- [`math\linear\pow2`](../../docs/core_catalog/bindings/math.lm2#L10237)

  multiplies given parameter with itself = x * x or powf(x, 2)

  **Call shape [`glm_pow2`](../../docs/core_catalog/bindings/math.lm2#L10237):**

  ```lm2
  math\linear\cglm\pow2(input_x)
  ```

  **Implementation in header:** [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-118) · [LMX adapter: math.lm2:10231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10231)

  Source: [util.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-111) · [LMX adapter: math.lm2:10231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10231) · [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-118) · [LMX adapter: math.lm2:10231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10231)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79a6696ba8eccf8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rad`](../../docs/core_catalog/bindings/math.lm2#L9419)

  convert degree to radians

  **Call shape [`glm_rad`](../../docs/core_catalog/bindings/math.lm2#L9419):**

  ```lm2
  math\linear\cglm\rad(input_deg)
  ```

  **Implementation in header:** [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-74) · [LMX adapter: math.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9413)

  Source: [util.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-67) · [LMX adapter: math.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9413) · [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-74) · [LMX adapter: math.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c92b1e964bf1b08f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sign`](../../docs/core_catalog/bindings/math.lm2#L10333)

  get sign of 32 bit integer as +1, -1, 0

  **Call shape [`glm_sign`](../../docs/core_catalog/bindings/math.lm2#L10333):**

  ```lm2
  math\linear\cglm\sign(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero input

  </details>

  **Implementation in header:** [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-50) · [LMX adapter: math.lm2:10327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10327)

  Source: [util.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-41) · [LMX adapter: math.lm2:10327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10327) · [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-50) · [LMX adapter: math.lm2:10327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10327)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6a42943e1541c55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\signf`](../../docs/core_catalog/bindings/math.lm2#L10176)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_signf`](../../docs/core_catalog/bindings/math.lm2#L10176):**

  ```lm2
  math\linear\cglm\signf(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero/NaN input

  </details>

  **Implementation in header:** [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-63) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164)

  Source: [util.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-54) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164) · [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-63) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f804af333bd69550).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\step`](../../docs/core_catalog/bindings/math.lm2#L9446)

  threshold function

  **Result:** returns 0.0 if x < edge, else 1.0

  **Call shape [`glm_step`](../../docs/core_catalog/bindings/math.lm2#L9446):**

  ```lm2
  math\linear\cglm\step(input_edge input_x)
  ```

  <a id="worked-capi_6e36f5d7584ee4b2"></a>
  **LMX example · `glm_step`**

  Compare a signal with a threshold of 0.6.

  ```lm2
  float: threshold := 0.6
  float: level := 0.8
  float: high := math\linear\cglm\step(threshold level)
  ```

  The signal exceeds the threshold, so `high` is 1.

  **Implementation in header:** [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-245) · [LMX adapter: math.lm2:9437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9437)

  Source: [util.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-236) · [LMX adapter: math.lm2:9437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9437) · [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-245) · [LMX adapter: math.lm2:9437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9437)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e36f5d7584ee4b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\swapf`](../../docs/core_catalog/bindings/math.lm2#L10268)

  swap two float values

  **Call shape [`glm_swapf`](../../docs/core_catalog/bindings/math.lm2#L10268):**

  ```lm2
  math\linear\cglm\swapf(input_a input_b)
  ```

  **Implementation in header:** [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-368) · [LMX adapter: math.lm2:10261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10261)

  Source: [util.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-360) · [LMX adapter: math.lm2:10261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10261) · [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-368) · [LMX adapter: math.lm2:10261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10261)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_271834d97495eeef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L33131)

  All print_*() functions have interface similar to fprintf().

  **Call shape [`print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L33131):**

  ```lm2
  math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
  ```

  **C implementation:** [fixstring.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-4)

  Source: [fixstring.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-13) · [LMX adapter: math.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33120) · [fixstring.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-15) · [LMX adapter: math.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33120)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_53fa2f5972d1b2e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_mf16`](../../docs/core_catalog/bindings/math.lm2#L33142)

  **Call shape [`print_mf16`](../../docs/core_catalog/bindings/math.lm2#L33142):**

  ```lm2
  math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
  ```

  **C implementation:** [fixstring.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-20)

  Source: [fixstring.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-16) · [LMX adapter: math.lm2:33136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33136)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_a489ae06ca7ad3c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_qf16`](../../docs/core_catalog/bindings/math.lm2#L33153)

  **Call shape [`print_qf16`](../../docs/core_catalog/bindings/math.lm2#L33153):**

  ```lm2
  math\linear\libfixmatrix\print_qf16(input_stream input_quat)
  ```

  **C implementation:** [fixstring.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-40)

  Source: [fixstring.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-17) · [LMX adapter: math.lm2:33147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33147)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2025b4c3e6e2cbd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_v2d`](../../docs/core_catalog/bindings/math.lm2#L33164)

  **Call shape [`print_v2d`](../../docs/core_catalog/bindings/math.lm2#L33164):**

  ```lm2
  math\linear\libfixmatrix\print_v2d(input_stream input_vector)
  ```

  **C implementation:** [fixstring.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-63)

  Source: [fixstring.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-19) · [LMX adapter: math.lm2:33158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33158)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c621a06c648f2082).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\print_v3d`](../../docs/core_catalog/bindings/math.lm2#L33175)

  **Call shape [`print_v3d`](../../docs/core_catalog/bindings/math.lm2#L33175):**

  ```lm2
  math\linear\libfixmatrix\print_v3d(input_stream input_vector)
  ```

  **C implementation:** [fixstring.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-52)

  Source: [fixstring.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-18) · [LMX adapter: math.lm2:33169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e8fd47bd9eae80d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

[All operator groups](../operators.en.md)
