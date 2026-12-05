# Linear algebra

Linear algebra — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md)

Group: `math\linear`.

Named matrix methods operate on an entire matrix. Vector and matrix adapters specify dimensions, element types and result storage in their signatures: `vec3` holds three `float` values, `ivec3` three `int` values, and `dest` identifies the output storage.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Matrix multiplication through `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm3#L46)

### A shared signature for a prepared matrix call

The `request` argument holds the prepared native arguments for matrix multiplication. The `Prepared` signature describes the call, while `@MatrixNativePrepared\liquidFloatMul` selects its method.

```lmx
PreparedSignatureExample:
    @BridgeData\CallRequest: request
    required: request
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99MatrixSignatures\Prepared: multiply @MatrixNativePrepared\liquidFloatMul
        return: multiply(request := request)
```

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

- `math\linear\glm_luminance` — averages the color channels into one value
- `math\linear\glms_luminance` — averages the color channels into one value

<a id="purpose-utilities"></a>
## Numeric conversions and comparisons

- `math\linear\glm_arch_print` — prints current SIMD path in general
- `math\linear\glm_arch_print_name` — prints current SIMD path in general
- `math\linear\glm_clamp` — clamp a number between min and max
- `math\linear\glm_clamp_zo` — clamp a number to zero and one
- `math\linear\glm_deg` — convert radians to degree
- `math\linear\glm_eq` — check if two float equal with using EPSILON
- `math\linear\glm_imax` — find maximum of given two values
- `math\linear\glm_imin` — find minimum of given two values
- `math\linear\glm_make_deg` — convert existing radians to degree. this will override radians value
- `math\linear\glm_make_rad` — convert existing degree to radians. this will override degrees value
- `math\linear\glm_max` — find maximum of given two values
- `math\linear\glm_min` — find minimum of given two values
- `math\linear\glm_percent` — percentage of current value between start and end value
- `math\linear\glm_percentc` — clamped percentage of current value between start and end value
- `math\linear\glm_pow2` — multiplies given parameter with itself = x * x or powf(x, 2)
- `math\linear\glm_rad` — convert degree to radians
- `math\linear\glm_sign` — get sign of 32 bit integer as +1, -1, 0
- `math\linear\glm_signf` — get sign of 32 bit float as +1, -1, 0
- `math\linear\glm_step`
- `math\linear\glm_swapf` — swap two float values
- `math\linear\print_fix16_t`
- `math\linear\print_mf16`
- `math\linear\print_qf16`
- `math\linear\print_v2d`
- `math\linear\print_v3d`

[All operator groups](../operators.en.md)
