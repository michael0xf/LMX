# Vector and matrix calculations

Vector and matrix calculations — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A dot product reduces a pair of vectors to one value; vector arithmetic retains a set of elements; matrix multiplication sums products over the shared dimension. The selected family specifies dimensions and real or complex types.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Matrix multiplication through `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm2#L42)

### A shared signature for a prepared matrix call

The `request` argument holds the prepared native arguments for matrix multiplication. The `Prepared` signature describes the call, while `@MatrixNativePrepared\liquidFloatMul` selects its method.

```lmx
PreparedSignatureExample:
    @BridgeData\CallRequest: request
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

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15959) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L12714) — Create vector dot product object
- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L12719) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15964) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9611) — Execute dot product on an input array
- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15969) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L9879)
- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L9884)
- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L12589) — Run dot product without creating object.
- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L12594)
- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L19770) — Select runtime execution method.
- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15974) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L11338) — Create vector dot product object
- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L11343) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15979) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9616) — Execute dot product on an input array
- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15984) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8876)
- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L8881)
- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L11257) — Run dot product without creating object.
- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L11262)
- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L19775) — Select runtime execution method.
- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15989) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11348) — Create vector dot product object
- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L11353) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15994) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8593) — Execute dot product on an input array
- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L15999) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L8886)
- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L8891)
- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L11202) — Run dot product without creating object.
- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L11207)
- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L19780) — Select runtime execution method.
- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L21009) — compute binary dot-product between two integers
- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L20280) — compute binary dot products on 16-bit words
- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L20307) — compute binary dot products on 32-bit words
- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L20319) — compute binary dot products on 8-bit words
- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L12724)
- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L11358)


<a id="family-dsp-vector"></a>
### Vector operations

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Input vector and the selected operation’s second input/output; `_n` specifies component count. |
| `_z` | Output vector for binary operations with a separate destination. |
| `_c`, `_a`, `_b` | Scalar multiplier, offset or bounds. |
| `_theta` | Complex-sample rotation angle in radians. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L20067) — compare two values (e.g. qsort), single-precision float
- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L12911) — Compute absolute value of each element: y[i] = \|x[i]\|
- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L12625) — Add each element pointwise: z[i] = x[i] + y[i]
- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L12863) — Add scalar to each element: y[i] = x[i] + c
- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L12899) — Compute angle of each element: theta[i] = arg{ x[i] }
- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L11844) — Compute complex phase rotation: x[i] = exp{j theta[i]}
- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9759) — Initialize vector with scalar: x[i] = c (scalar)
- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L12630) — Multiply each element pointwise: z[i] = x[i] * y[i]
- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L12868) — Multiply each element with scalar: y[i] = x[i] * c
- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L12740) — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L13119) — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L12768) — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L12745) — Compute sum of squares: sum{ \|x\|^2 }
- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L11636) — Compute absolute value of each element: y[i] = \|x[i]\|
- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L11238) — Add each element pointwise: z[i] = x[i] + y[i]
- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L11469) — Add scalar to each element: y[i] = x[i] + c
- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L11607) — Compute angle of each element: theta[i] = arg{ x[i] }
- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L11595) — Compute complex phase rotation: x[i] = exp{j theta[i]}
- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/audio.lm2#L5137) — Initialize vector with scalar: x[i] = c (scalar)
- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L11243) — Multiply each element pointwise: z[i] = x[i] * y[i]
- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L11474) — Multiply each element with scalar: y[i] = x[i] * c
- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L11390) — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L11641) — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L11455) — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L11395) — Compute sum of squares: sum{ \|x\|^2 }


<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Level, source position, format and prepared message argument list. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L7213) — append a log message to the logger with variable arguments


<a id="family-dsp-matrix-real"></a>
### Dense real matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L10960) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L12175) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L11656) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L11549) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L11967) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L10925) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L11400) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L11972) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12204) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L11977) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L12222) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L11982) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L11661) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L12076) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L12081) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L12180) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L12258) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L12276) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L11987) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L10965) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L12341) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L10970) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L11992) — Print array as matrix to stdout
- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12123) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L10975) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L12360) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L11997) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L12240) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L12002) — Generate the all-zeros matrix of size \(n\)
- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L12522) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L13238) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L12959) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L13024) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L13144) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L12467) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L12750) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L13149) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13318) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13154) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L13336) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L13159) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L12964) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L13269) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L13274) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L13243) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13372) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L13390) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L13164) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L12527) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L13410) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L12532) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L13169) — Print array as matrix to stdout
- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13299) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L12537) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L13429) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L13174) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L13354) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L13179) — Generate the all-zeros matrix of size \(n\)
- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L10980) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L12185) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L11666) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L11554) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L12007) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L10930) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L11405) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L12012) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12209) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L12017) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L12227) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L12022) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L11671) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L12086) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L12091) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L12190) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L12263) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L12281) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L12027) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L10985) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L12346) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L10990) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L12032) — Print array as matrix to stdout
- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L12128) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L10995) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L12365) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L12037) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L12245) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L12042) — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-matrix-complex"></a>
### Dense complex matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L12542) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L13248) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L12969) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L13029) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L13184) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L12472) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L12755) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L13189) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13323) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13194) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L13341) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L13199) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L12974) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L13279) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L13284) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L13253) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L13377) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L13395) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L13204) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L12547) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L13415) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L12552) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L13209) — Print array as matrix to stdout
- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L13304) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L12557) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L13434) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L13214) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L13359) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L13219) — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_p`, `_poly`, `_k` | Coefficients in ascending powers; `_k` is their count and degree is `_k−1`. Fitting writes the result here. |
| `_x`, `_y`, `_n`, `_x0` | For fit/interpolation, `_n` points and values; `_x0` is the evaluation point. For `val`, `_x` is one argument value. |
| `_w`, `_roots` | Barycentric weights or output array of `_k−1` roots. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Polynomial factors with specified orders and the result coefficient array. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L11827) — Find the complex roots of a polynomial.
- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L11800) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L11136) — Perform least-squares polynomial fit on data set
- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L11220) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L11619) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L11714) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L11418) — Evaluate polynomial _p at value _x
- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L10945) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L13068) — Find the complex roots of a polynomial.
- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L13041) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L12392) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L12607) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L13102) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L12989) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L12881) — Evaluate polynomial _p at value _x
- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L12487) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L13073) — Find the complex roots of a polynomial.
- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L13051) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L12397) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L12612) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L13107) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L12994) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L12886) — Evaluate polynomial _p at value _x
- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L12492) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L11832) — Find the complex roots of a polynomial.
- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L11810) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L11141) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L11225) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L11624) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L11719) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L11443) — Evaluate polynomial _p at value _x
- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L11010) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.


<a id="family-dsp-smatrix"></a>
### Sparse matrices

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Row/column counts; in element access, `_m`, `_n` specify row and column indices. |
| `_v` | Value to store in a sparse-matrix element. |
| `_x`, `_y`, `_z`, `_A` | Selected operation’s matrices/vectors: `_z` is the binary matrix-operation result, `_y` the matrix–vector product output. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L18824) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L20635) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L11945) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L10685) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18829) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L18834) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L10690) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L10880) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L10695) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L19970) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L8777) — multiply sparse binary matrix by floating-point matrix
- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L18839) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L18849) — Zero all elements and clear memory
- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L10885) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L8477) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L8638) — Multiply sparse matrix by vector
- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L8643) — multiply sparse binary matrix by floating-point vector
- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L18854) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L20640) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L11950) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L10700) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18859) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L18864) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L10705) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L10797) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L10710) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L19975) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L18869) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18879) — Zero all elements and clear memory
- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L10802) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L8482) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L8648) — Multiply sparse matrix by vector
- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L18884) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L20645) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L11955) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L10715) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18889) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L18894) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L10720) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L10861) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L10725) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L19980) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L18899) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L18909) — Zero all elements and clear memory
- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L10866) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L8487) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L8653) — Multiply sparse matrix by vector


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
