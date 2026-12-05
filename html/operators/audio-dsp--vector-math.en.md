# Vector and matrix calculations

Vector and matrix calculations — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_x`, `_n` | Two input vectors of length `_n`; a `dotprod` object retains coefficients `_v` and applies them to `_x`. |
| `_y` | Destination for the single real or complex dot-product result. |
| `_select` | Selects the dot-product implementation. |

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25283) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25295) — Create vector dot product object
- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25308) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25321) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25333) — Execute dot product on an input array
- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25347) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25359)
- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25373)
- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25387) — Run dot product without creating object.
- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25402)
- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25417) — Select runtime execution method.
- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25430) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25442) — Create vector dot product object
- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25455) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25468) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25480) — Execute dot product on an input array
- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25494) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25506)
- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25520)
- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25534) — Run dot product without creating object.
- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25549)
- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25564) — Select runtime execution method.
- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25577) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25589) — Create vector dot product object
- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25602) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25615) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25627) — Execute dot product on an input array
- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25641) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25653)
- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25667)
- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25681) — Run dot product without creating object.
- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25696)
- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25711) — Select runtime execution method.
- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36762) — compute binary dot-product between two integers
- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36775) — compute binary dot products on 16-bit words
- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36788) — compute binary dot products on 32-bit words
- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36801) — compute binary dot products on 8-bit words
- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38697)
- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38710)


<a id="family-dsp-vector"></a>
### Vector operations

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Input vector and the selected operation’s second input/output; `_n` specifies component count. |
| `_z` | Output vector for binary operations with a separate destination. |
| `_c`, `_a`, `_b` | Scalar multiplier, offset or bounds. |
| `_theta` | Complex-sample rotation angle in radians. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36901) — compare two values (e.g. qsort), single-precision float
- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38919) — Compute absolute value of each element: y[i] = \|x[i]\|
- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38933) — Add each element pointwise: z[i] = x[i] + y[i]
- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38948) — Add scalar to each element: y[i] = x[i] + c
- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38963) — Compute angle of each element: theta[i] = arg{ x[i] }
- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38977) — Compute complex phase rotation: x[i] = exp{j theta[i]}
- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38991) — Initialize vector with scalar: x[i] = c (scalar)
- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39005) — Multiply each element pointwise: z[i] = x[i] * y[i]
- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39020) — Multiply each element with scalar: y[i] = x[i] * c
- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39035) — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39048) — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39062) — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39076) — Compute sum of squares: sum{ \|x\|^2 }
- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39089) — Compute absolute value of each element: y[i] = \|x[i]\|
- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39103) — Add each element pointwise: z[i] = x[i] + y[i]
- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39118) — Add scalar to each element: y[i] = x[i] + c
- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39133) — Compute angle of each element: theta[i] = arg{ x[i] }
- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39147) — Compute complex phase rotation: x[i] = exp{j theta[i]}
- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39161) — Initialize vector with scalar: x[i] = c (scalar)
- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39175) — Multiply each element pointwise: z[i] = x[i] * y[i]
- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39190) — Multiply each element with scalar: y[i] = x[i] * c
- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39205) — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39218) — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39232) — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39246) — Compute sum of squares: sum{ \|x\|^2 }


<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Level, source position, format and prepared message argument list. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39259) — append a log message to the logger with variable arguments


<a id="family-dsp-matrix-real"></a>
### Dense real matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39291) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39307) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39327) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39343) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39357) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39371) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39386) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39399) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39413) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39428) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39442) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39457) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39471) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39487) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39504) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39521) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39541) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39556) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39571) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39585) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39601) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39617) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39633) — Print array as matrix to stdout
- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39647) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39663) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39679) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39695) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39709) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39724) — Generate the all-zeros matrix of size \(n\)
- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39738) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39754) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39774) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39790) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39804) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39818) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39833) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39846) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39860) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39875) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39889) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39904) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39918) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39934) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39951) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39968) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L39988) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40003) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40018) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40032) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40048) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40064) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40080) — Print array as matrix to stdout
- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40094) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40110) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40126) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40142) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40156) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40171) — Generate the all-zeros matrix of size \(n\)
- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40632) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40648) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40668) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40684) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40698) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40712) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40727) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40740) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40754) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40769) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40783) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40798) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40812) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40828) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40845) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40862) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40882) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40897) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40912) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40926) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40942) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40958) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40974) — Print array as matrix to stdout
- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40988) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41004) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41020) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41036) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41050) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L41065) — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-matrix-complex"></a>
### Dense complex matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40185) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40201) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40221) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40237) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40251) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40265) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40280) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40293) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40307) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40322) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40336) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40351) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40365) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40381) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40398) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40415) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40435) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40450) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40465) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40479) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40495) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40511) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40527) — Print array as matrix to stdout
- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40541) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40557) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40573) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40589) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40603) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L40618) — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_p`, `_poly`, `_k` | Coefficients in ascending powers; `_k` is their count and degree is `_k−1`. Fitting writes the result here. |
| `_x`, `_y`, `_n`, `_x0` | For fit/interpolation, `_n` points and values; `_x0` is the evaluation point. For `val`, `_x` is one argument value. |
| `_w`, `_roots` | Barycentric weights or output array of `_k−1` roots. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Polynomial factors with specified orders and the result coefficient array. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44212) — Find the complex roots of a polynomial.
- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44226) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44254) — Perform least-squares polynomial fit on data set
- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44270) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44285) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44314) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44330) — Evaluate polynomial _p at value _x
- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44344) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44416) — Find the complex roots of a polynomial.
- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44430) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44458) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44474) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44489) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44518) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44534) — Evaluate polynomial _p at value _x
- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44548) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44620) — Find the complex roots of a polynomial.
- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44634) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44662) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44678) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44693) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44722) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44738) — Evaluate polynomial _p at value _x
- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44752) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44824) — Find the complex roots of a polynomial.
- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44838) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44866) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44882) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44897) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44926) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44942) — Evaluate polynomial _p at value _x
- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44956) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.


<a id="family-dsp-smatrix"></a>
### Sparse matrices

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Row/column counts; in element access, `_m`, `_n` specify row and column indices. |
| `_v` | Value to store in a sparse-matrix element. |
| `_x`, `_y`, `_z`, `_A` | Selected operation’s matrices/vectors: `_z` is the binary matrix-operation result, `_y` the matrix–vector product output. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48941) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48953) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48966) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48980) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L48994) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49006) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49018) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49032) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49047) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49061) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49075) — multiply sparse binary matrix by floating-point matrix
- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49093) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49117) — Zero all elements and clear memory
- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49129) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49144) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49158) — Multiply sparse matrix by vector
- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49172) — multiply sparse binary matrix by floating-point vector
- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49186) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49198) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49211) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49225) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49239) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49251) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49263) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49277) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49292) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49306) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49320) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49344) — Zero all elements and clear memory
- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49356) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49371) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49385) — Multiply sparse matrix by vector
- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49399) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49411) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49424) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49438) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49452) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49464) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49476) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49490) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49505) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49519) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49533) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49557) — Zero all elements and clear memory
- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49569) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49584) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49598) — Multiply sparse matrix by vector


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
