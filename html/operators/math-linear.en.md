# Linear algebra

[All operator groups](../operators.en.md)

Group: `math\linear`.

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

## Libraries and sections

The operation lists are on the following pages; every entry retains the same group prefix.

| Section | Operations |
| --- | ---: |
| [linmath](math-linear--base-linmath.en.md) | 64 |
| [cglm — cglm/aabb2d.h … cglm/call/clipspace/persp_lh_no.h](math-linear--extras-cglm--01.en.md) | 240 |
| [cglm — cglm/call/clipspace/persp_lh_zo.h … cglm/call/mat2.h](math-linear--extras-cglm--02.en.md) | 246 |
| [cglm — cglm/call/mat2x3.h … cglm/call/vec2.h](math-linear--extras-cglm--03.en.md) | 203 |
| [cglm — cglm/call/vec3.h … cglm/clipspace/persp_lh_zo.h](math-linear--extras-cglm--04.en.md) | 247 |
| [cglm — cglm/clipspace/persp_rh_no.h … cglm/ivec4.h](math-linear--extras-cglm--05.en.md) | 250 |
| [cglm — cglm/mat2.h … cglm/struct/clipspace/ortho_lh_no.h](math-linear--extras-cglm--06.en.md) | 248 |
| [cglm — cglm/struct/clipspace/ortho_lh_zo.h … cglm/struct/ivec3.h](math-linear--extras-cglm--07.en.md) | 224 |
| [cglm — cglm/struct/ivec4.h … cglm/struct/vec2-ext.h](math-linear--extras-cglm--08.en.md) | 211 |
| [cglm — cglm/struct/vec2.h … cglm/util.h](math-linear--extras-cglm--09.en.md) | 230 |
| [cglm — cglm/vec2-ext.h … cglm/vec4.h](math-linear--extras-cglm--10.en.md) | 234 |
| [libfixmatrix](math-linear--numeric-extra-libfixmatrix.en.md) | 53 |

[All operator groups](../operators.en.md)
