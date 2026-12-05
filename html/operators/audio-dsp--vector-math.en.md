# Vector and matrix calculations

Vector and matrix calculations — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

A dot product reduces a pair of vectors to one value; vector arithmetic retains a set of elements; matrix multiplication sums products over the shared dimension. The selected family specifies dimensions and real or complex types.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

<a id="purpose-vector-math"></a>
## Vector and matrix calculations


<a id="family-dsp-dotprod"></a>
### Dot products

- `audio\dsp\dotprod_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\dotprod_cccf_create` — Create vector dot product object
- `audio\dsp\dotprod_cccf_create_rev` — Create vector dot product object with time-reversed coefficients
- `audio\dsp\dotprod_cccf_destroy` — Destroy dotprod object, freeing all internal memory
- `audio\dsp\dotprod_cccf_execute` — Execute dot product on an input array
- `audio\dsp\dotprod_cccf_print` — Print dotprod object internals to standard output
- `audio\dsp\dotprod_cccf_recreate`
- `audio\dsp\dotprod_cccf_recreate_rev`
- `audio\dsp\dotprod_cccf_run` — Run dot product without creating object.
- `audio\dsp\dotprod_cccf_run4`
- `audio\dsp\dotprod_cccf_runtime_select` — Select runtime execution method.
- `audio\dsp\dotprod_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\dotprod_crcf_create` — Create vector dot product object
- `audio\dsp\dotprod_crcf_create_rev` — Create vector dot product object with time-reversed coefficients
- `audio\dsp\dotprod_crcf_destroy` — Destroy dotprod object, freeing all internal memory
- `audio\dsp\dotprod_crcf_execute` — Execute dot product on an input array
- `audio\dsp\dotprod_crcf_print` — Print dotprod object internals to standard output
- `audio\dsp\dotprod_crcf_recreate`
- `audio\dsp\dotprod_crcf_recreate_rev`
- `audio\dsp\dotprod_crcf_run` — Run dot product without creating object.
- `audio\dsp\dotprod_crcf_run4`
- `audio\dsp\dotprod_crcf_runtime_select` — Select runtime execution method.
- `audio\dsp\dotprod_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\dotprod_rrrf_create` — Create vector dot product object
- `audio\dsp\dotprod_rrrf_create_rev` — Create vector dot product object with time-reversed coefficients
- `audio\dsp\dotprod_rrrf_destroy` — Destroy dotprod object, freeing all internal memory
- `audio\dsp\dotprod_rrrf_execute` — Execute dot product on an input array
- `audio\dsp\dotprod_rrrf_print` — Print dotprod object internals to standard output
- `audio\dsp\dotprod_rrrf_recreate`
- `audio\dsp\dotprod_rrrf_recreate_rev`
- `audio\dsp\dotprod_rrrf_run` — Run dot product without creating object.
- `audio\dsp\dotprod_rrrf_run4`
- `audio\dsp\dotprod_rrrf_runtime_select` — Select runtime execution method.
- `audio\dsp\liquid_bdotprod` — compute binary dot-product between two integers
- `audio\dsp\liquid_bdotprod_uint16` — compute binary dot products on 16-bit words
- `audio\dsp\liquid_bdotprod_uint32` — compute binary dot products on 32-bit words
- `audio\dsp\liquid_bdotprod_uint8` — compute binary dot products on 8-bit words
- `audio\dsp\liquid_sumsqcf`
- `audio\dsp\liquid_sumsqf`


<a id="family-dsp-vector"></a>
### Vector operations

- `audio\dsp\liquid_compare_float` — compare two values (e.g. qsort), single-precision float
- `audio\dsp\liquid_vectorcf_abs` — Compute absolute value of each element: y[i] = \|x[i]\|
- `audio\dsp\liquid_vectorcf_add` — Add each element pointwise: z[i] = x[i] + y[i]
- `audio\dsp\liquid_vectorcf_addscalar` — Add scalar to each element: y[i] = x[i] + c
- `audio\dsp\liquid_vectorcf_carg` — Compute angle of each element: theta[i] = arg{ x[i] }
- `audio\dsp\liquid_vectorcf_cexpj` — Compute complex phase rotation: x[i] = exp{j theta[i]}
- `audio\dsp\liquid_vectorcf_init` — Initialize vector with scalar: x[i] = c (scalar)
- `audio\dsp\liquid_vectorcf_mul` — Multiply each element pointwise: z[i] = x[i] * y[i]
- `audio\dsp\liquid_vectorcf_mulscalar` — Multiply each element with scalar: y[i] = x[i] * c
- `audio\dsp\liquid_vectorcf_norm` — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- `audio\dsp\liquid_vectorcf_normalize` — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- `audio\dsp\liquid_vectorcf_pnorm` — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- `audio\dsp\liquid_vectorcf_sumsq` — Compute sum of squares: sum{ \|x\|^2 }
- `audio\dsp\liquid_vectorf_abs` — Compute absolute value of each element: y[i] = \|x[i]\|
- `audio\dsp\liquid_vectorf_add` — Add each element pointwise: z[i] = x[i] + y[i]
- `audio\dsp\liquid_vectorf_addscalar` — Add scalar to each element: y[i] = x[i] + c
- `audio\dsp\liquid_vectorf_carg` — Compute angle of each element: theta[i] = arg{ x[i] }
- `audio\dsp\liquid_vectorf_cexpj` — Compute complex phase rotation: x[i] = exp{j theta[i]}
- `audio\dsp\liquid_vectorf_init` — Initialize vector with scalar: x[i] = c (scalar)
- `audio\dsp\liquid_vectorf_mul` — Multiply each element pointwise: z[i] = x[i] * y[i]
- `audio\dsp\liquid_vectorf_mulscalar` — Multiply each element with scalar: y[i] = x[i] * c
- `audio\dsp\liquid_vectorf_norm` — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- `audio\dsp\liquid_vectorf_normalize` — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- `audio\dsp\liquid_vectorf_pnorm` — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- `audio\dsp\liquid_vectorf_sumsq` — Compute sum of squares: sum{ \|x\|^2 }


<a id="family-audio-log"></a>
### Diagnostics

- `audio\dsp\liquid_vlog` — append a log message to the logger with variable arguments


<a id="family-dsp-matrix-real"></a>
### Dense real matrices

- `audio\dsp\matrix_add` — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- `audio\dsp\matrix_aug` — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- `audio\dsp\matrix_cgsolve` — Solve linear system of equations using conjugate gradient method.
- `audio\dsp\matrix_chol` — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- `audio\dsp\matrix_det` — Compute the determinant of a square matrix \(\vec{X}\)
- `audio\dsp\matrix_div` — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- `audio\dsp\matrix_eye` — Generate the identity square matrix of size \(n\)
- `audio\dsp\matrix_gjelim` — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- `audio\dsp\matrix_gramschmidt` — Perform orthonormalization using the Gram-Schmidt algorithm
- `audio\dsp\matrix_hermitian` — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrix_hermitian_mul` — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrix_inv` — Compute the inverse of a square matrix \(\vec{X}\)
- `audio\dsp\matrix_linsolve` — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- `audio\dsp\matrix_ludecomp_crout` — Perform L/U/P decomposition using Crout's method
- `audio\dsp\matrix_ludecomp_doolittle` — Perform L/U/P decomposition, Doolittle's method
- `audio\dsp\matrix_mul` — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- `audio\dsp\matrix_mul_hermitian` — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- `audio\dsp\matrix_mul_transpose` — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- `audio\dsp\matrix_ones` — Generate the all-ones matrix of size \(n\)
- `audio\dsp\matrix_pdiv` — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrix_pivot` — Pivot on element \(\vec{X}_{i,j}\)
- `audio\dsp\matrix_pmul` — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrix_print` — Print array as matrix to stdout
- `audio\dsp\matrix_qrdecomp_gramschmidt` — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- `audio\dsp\matrix_sub` — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrix_swaprows` — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- `audio\dsp\matrix_trans` — Compute the in-place transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrix_transpose_mul` — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrix_zeros` — Generate the all-zeros matrix of size \(n\)
- `audio\dsp\matrixc_add` — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- `audio\dsp\matrixc_aug` — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- `audio\dsp\matrixc_cgsolve` — Solve linear system of equations using conjugate gradient method.
- `audio\dsp\matrixc_chol` — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- `audio\dsp\matrixc_det` — Compute the determinant of a square matrix \(\vec{X}\)
- `audio\dsp\matrixc_div` — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- `audio\dsp\matrixc_eye` — Generate the identity square matrix of size \(n\)
- `audio\dsp\matrixc_gjelim` — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- `audio\dsp\matrixc_gramschmidt` — Perform orthonormalization using the Gram-Schmidt algorithm
- `audio\dsp\matrixc_hermitian` — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrixc_hermitian_mul` — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrixc_inv` — Compute the inverse of a square matrix \(\vec{X}\)
- `audio\dsp\matrixc_linsolve` — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- `audio\dsp\matrixc_ludecomp_crout` — Perform L/U/P decomposition using Crout's method
- `audio\dsp\matrixc_ludecomp_doolittle` — Perform L/U/P decomposition, Doolittle's method
- `audio\dsp\matrixc_mul` — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- `audio\dsp\matrixc_mul_hermitian` — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- `audio\dsp\matrixc_mul_transpose` — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- `audio\dsp\matrixc_ones` — Generate the all-ones matrix of size \(n\)
- `audio\dsp\matrixc_pdiv` — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixc_pivot` — Pivot on element \(\vec{X}_{i,j}\)
- `audio\dsp\matrixc_pmul` — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixc_print` — Print array as matrix to stdout
- `audio\dsp\matrixc_qrdecomp_gramschmidt` — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- `audio\dsp\matrixc_sub` — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixc_swaprows` — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- `audio\dsp\matrixc_trans` — Compute the in-place transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrixc_transpose_mul` — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrixc_zeros` — Generate the all-zeros matrix of size \(n\)
- `audio\dsp\matrixf_add` — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- `audio\dsp\matrixf_aug` — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- `audio\dsp\matrixf_cgsolve` — Solve linear system of equations using conjugate gradient method.
- `audio\dsp\matrixf_chol` — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- `audio\dsp\matrixf_det` — Compute the determinant of a square matrix \(\vec{X}\)
- `audio\dsp\matrixf_div` — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- `audio\dsp\matrixf_eye` — Generate the identity square matrix of size \(n\)
- `audio\dsp\matrixf_gjelim` — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- `audio\dsp\matrixf_gramschmidt` — Perform orthonormalization using the Gram-Schmidt algorithm
- `audio\dsp\matrixf_hermitian` — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrixf_hermitian_mul` — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrixf_inv` — Compute the inverse of a square matrix \(\vec{X}\)
- `audio\dsp\matrixf_linsolve` — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- `audio\dsp\matrixf_ludecomp_crout` — Perform L/U/P decomposition using Crout's method
- `audio\dsp\matrixf_ludecomp_doolittle` — Perform L/U/P decomposition, Doolittle's method
- `audio\dsp\matrixf_mul` — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- `audio\dsp\matrixf_mul_hermitian` — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- `audio\dsp\matrixf_mul_transpose` — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- `audio\dsp\matrixf_ones` — Generate the all-ones matrix of size \(n\)
- `audio\dsp\matrixf_pdiv` — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixf_pivot` — Pivot on element \(\vec{X}_{i,j}\)
- `audio\dsp\matrixf_pmul` — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixf_print` — Print array as matrix to stdout
- `audio\dsp\matrixf_qrdecomp_gramschmidt` — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- `audio\dsp\matrixf_sub` — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixf_swaprows` — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- `audio\dsp\matrixf_trans` — Compute the in-place transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrixf_transpose_mul` — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrixf_zeros` — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-matrix-complex"></a>
### Dense complex matrices

- `audio\dsp\matrixcf_add` — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- `audio\dsp\matrixcf_aug` — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- `audio\dsp\matrixcf_cgsolve` — Solve linear system of equations using conjugate gradient method.
- `audio\dsp\matrixcf_chol` — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- `audio\dsp\matrixcf_det` — Compute the determinant of a square matrix \(\vec{X}\)
- `audio\dsp\matrixcf_div` — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- `audio\dsp\matrixcf_eye` — Generate the identity square matrix of size \(n\)
- `audio\dsp\matrixcf_gjelim` — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- `audio\dsp\matrixcf_gramschmidt` — Perform orthonormalization using the Gram-Schmidt algorithm
- `audio\dsp\matrixcf_hermitian` — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrixcf_hermitian_mul` — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrixcf_inv` — Compute the inverse of a square matrix \(\vec{X}\)
- `audio\dsp\matrixcf_linsolve` — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- `audio\dsp\matrixcf_ludecomp_crout` — Perform L/U/P decomposition using Crout's method
- `audio\dsp\matrixcf_ludecomp_doolittle` — Perform L/U/P decomposition, Doolittle's method
- `audio\dsp\matrixcf_mul` — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- `audio\dsp\matrixcf_mul_hermitian` — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- `audio\dsp\matrixcf_mul_transpose` — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- `audio\dsp\matrixcf_ones` — Generate the all-ones matrix of size \(n\)
- `audio\dsp\matrixcf_pdiv` — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixcf_pivot` — Pivot on element \(\vec{X}_{i,j}\)
- `audio\dsp\matrixcf_pmul` — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixcf_print` — Print array as matrix to stdout
- `audio\dsp\matrixcf_qrdecomp_gramschmidt` — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- `audio\dsp\matrixcf_sub` — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- `audio\dsp\matrixcf_swaprows` — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- `audio\dsp\matrixcf_trans` — Compute the in-place transpose of the matrix \(\vec{X}\)
- `audio\dsp\matrixcf_transpose_mul` — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- `audio\dsp\matrixcf_zeros` — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-polynomial"></a>
### Polynomials

- `audio\dsp\poly_findroots` — Find the complex roots of a polynomial.
- `audio\dsp\poly_findroots_bairstow` — Find the complex roots of the polynomial using Bairstow's method.
- `audio\dsp\poly_fit` — Perform least-squares polynomial fit on data set
- `audio\dsp\poly_fit_lagrange` — Perform Lagrange polynomial exact fit on data set
- `audio\dsp\poly_fit_lagrange_barycentric` — Compute Lagrange polynomial fit in the barycentric form.
- `audio\dsp\poly_mul` — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- `audio\dsp\poly_val` — Evaluate polynomial _p at value _x
- `audio\dsp\poly_val_lagrange_barycentric` — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- `audio\dsp\polyc_findroots` — Find the complex roots of a polynomial.
- `audio\dsp\polyc_findroots_bairstow` — Find the complex roots of the polynomial using Bairstow's method.
- `audio\dsp\polyc_fit` — Perform least-squares polynomial fit on data set
- `audio\dsp\polyc_fit_lagrange` — Perform Lagrange polynomial exact fit on data set
- `audio\dsp\polyc_fit_lagrange_barycentric` — Compute Lagrange polynomial fit in the barycentric form.
- `audio\dsp\polyc_mul` — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- `audio\dsp\polyc_val` — Evaluate polynomial _p at value _x
- `audio\dsp\polyc_val_lagrange_barycentric` — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- `audio\dsp\polycf_findroots` — Find the complex roots of a polynomial.
- `audio\dsp\polycf_findroots_bairstow` — Find the complex roots of the polynomial using Bairstow's method.
- `audio\dsp\polycf_fit` — Perform least-squares polynomial fit on data set
- `audio\dsp\polycf_fit_lagrange` — Perform Lagrange polynomial exact fit on data set
- `audio\dsp\polycf_fit_lagrange_barycentric` — Compute Lagrange polynomial fit in the barycentric form.
- `audio\dsp\polycf_mul` — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- `audio\dsp\polycf_val` — Evaluate polynomial _p at value _x
- `audio\dsp\polycf_val_lagrange_barycentric` — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- `audio\dsp\polyf_findroots` — Find the complex roots of a polynomial.
- `audio\dsp\polyf_findroots_bairstow` — Find the complex roots of the polynomial using Bairstow's method.
- `audio\dsp\polyf_fit` — Perform least-squares polynomial fit on data set
- `audio\dsp\polyf_fit_lagrange` — Perform Lagrange polynomial exact fit on data set
- `audio\dsp\polyf_fit_lagrange_barycentric` — Compute Lagrange polynomial fit in the barycentric form.
- `audio\dsp\polyf_mul` — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- `audio\dsp\polyf_val` — Evaluate polynomial _p at value _x
- `audio\dsp\polyf_val_lagrange_barycentric` — Perform Lagrange polynomial interpolation using the barycentric form of the weights.


<a id="family-dsp-smatrix"></a>
### Sparse matrices

- `audio\dsp\smatrixb_clear` — Zero all elements and retain allocated memory
- `audio\dsp\smatrixb_create` — Create \(M \times N\) sparse matrix, initialized with zeros
- `audio\dsp\smatrixb_create_array` — Create \(M \times N\) sparse matrix, initialized on array
- `audio\dsp\smatrixb_delete` — Delete an element at index, freeing memory
- `audio\dsp\smatrixb_destroy` — Destroy object, freeing all internal memory
- `audio\dsp\smatrixb_eye` — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- `audio\dsp\smatrixb_get` — Get the value from matrix at specified row and column
- `audio\dsp\smatrixb_insert` — Insert an element at index, allocating memory as necessary
- `audio\dsp\smatrixb_isset` — Determine if value has been set (allocated memory)
- `audio\dsp\smatrixb_mul` — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- `audio\dsp\smatrixb_mulf` — multiply sparse binary matrix by floating-point matrix
- `audio\dsp\smatrixb_print` — Print sparse matrix in compact form to stdout
- `audio\dsp\smatrixb_reset` — Zero all elements and clear memory
- `audio\dsp\smatrixb_set` — Set the value in matrix at specified row and column, allocating memory if needed
- `audio\dsp\smatrixb_size` — Get size of sparse matrix (number of rows and columns)
- `audio\dsp\smatrixb_vmul` — Multiply sparse matrix by vector
- `audio\dsp\smatrixb_vmulf` — multiply sparse binary matrix by floating-point vector
- `audio\dsp\smatrixf_clear` — Zero all elements and retain allocated memory
- `audio\dsp\smatrixf_create` — Create \(M \times N\) sparse matrix, initialized with zeros
- `audio\dsp\smatrixf_create_array` — Create \(M \times N\) sparse matrix, initialized on array
- `audio\dsp\smatrixf_delete` — Delete an element at index, freeing memory
- `audio\dsp\smatrixf_destroy` — Destroy object, freeing all internal memory
- `audio\dsp\smatrixf_eye` — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- `audio\dsp\smatrixf_get` — Get the value from matrix at specified row and column
- `audio\dsp\smatrixf_insert` — Insert an element at index, allocating memory as necessary
- `audio\dsp\smatrixf_isset` — Determine if value has been set (allocated memory)
- `audio\dsp\smatrixf_mul` — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- `audio\dsp\smatrixf_print` — Print sparse matrix in compact form to stdout
- `audio\dsp\smatrixf_reset` — Zero all elements and clear memory
- `audio\dsp\smatrixf_set` — Set the value in matrix at specified row and column, allocating memory if needed
- `audio\dsp\smatrixf_size` — Get size of sparse matrix (number of rows and columns)
- `audio\dsp\smatrixf_vmul` — Multiply sparse matrix by vector
- `audio\dsp\smatrixi_clear` — Zero all elements and retain allocated memory
- `audio\dsp\smatrixi_create` — Create \(M \times N\) sparse matrix, initialized with zeros
- `audio\dsp\smatrixi_create_array` — Create \(M \times N\) sparse matrix, initialized on array
- `audio\dsp\smatrixi_delete` — Delete an element at index, freeing memory
- `audio\dsp\smatrixi_destroy` — Destroy object, freeing all internal memory
- `audio\dsp\smatrixi_eye` — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- `audio\dsp\smatrixi_get` — Get the value from matrix at specified row and column
- `audio\dsp\smatrixi_insert` — Insert an element at index, allocating memory as necessary
- `audio\dsp\smatrixi_isset` — Determine if value has been set (allocated memory)
- `audio\dsp\smatrixi_mul` — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- `audio\dsp\smatrixi_print` — Print sparse matrix in compact form to stdout
- `audio\dsp\smatrixi_reset` — Zero all elements and clear memory
- `audio\dsp\smatrixi_set` — Set the value in matrix at specified row and column, allocating memory if needed
- `audio\dsp\smatrixi_size` — Get size of sparse matrix (number of rows and columns)
- `audio\dsp\smatrixi_vmul` — Multiply sparse matrix by vector


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
