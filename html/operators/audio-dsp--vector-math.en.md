# Vector and matrix calculations

Vector and matrix calculations — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A dot product reduces a pair of vectors to one value; vector arithmetic retains a set of elements; matrix multiplication sums products over the shared dimension. The selected family specifies dimensions and real or complex types.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Matrix multiplication through `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm2#L43)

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

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46344) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46345) — Create vector dot product object
- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L46346) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46347) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46348) — Execute dot product on an input array
- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46349) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46350)
- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L46351)
- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L46352) — Run dot product without creating object.
- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L46353)
- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L46354) — Select runtime execution method.
- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46355) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46356) — Create vector dot product object
- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L46357) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46358) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46359) — Execute dot product on an input array
- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46360) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46361)
- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L46362)
- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L46363) — Run dot product without creating object.
- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L46364)
- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L46365) — Select runtime execution method.
- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46366) — Copy object including all internal objects and state
- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46367) — Create vector dot product object
- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L46368) — Create vector dot product object with time-reversed coefficients
- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46369) — Destroy dotprod object, freeing all internal memory
- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46370) — Execute dot product on an input array
- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46371) — Print dotprod object internals to standard output
- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46372)
- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L46373)
- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L46374) — Run dot product without creating object.
- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L46375)
- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L46376) — Select runtime execution method.
- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L47215) — compute binary dot-product between two integers
- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L47216) — compute binary dot products on 16-bit words
- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L47217) — compute binary dot products on 32-bit words
- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L47218) — compute binary dot products on 8-bit words
- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L47359)
- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L47360)


<a id="family-dsp-vector"></a>
### Vector operations

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Input vector and the selected operation’s second input/output; `_n` specifies component count. |
| `_z` | Output vector for binary operations with a separate destination. |
| `_c`, `_a`, `_b` | Scalar multiplier, offset or bounds. |
| `_theta` | Complex-sample rotation angle in radians. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L47226) — compare two values (e.g. qsort), single-precision float
- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L47376) — Compute absolute value of each element: y[i] = \|x[i]\|
- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L47377) — Add each element pointwise: z[i] = x[i] + y[i]
- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L47378) — Add scalar to each element: y[i] = x[i] + c
- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L47379) — Compute angle of each element: theta[i] = arg{ x[i] }
- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L47380) — Compute complex phase rotation: x[i] = exp{j theta[i]}
- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/audio.lm2#L47381) — Initialize vector with scalar: x[i] = c (scalar)
- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47382) — Multiply each element pointwise: z[i] = x[i] * y[i]
- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L47383) — Multiply each element with scalar: y[i] = x[i] * c
- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L47384) — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L47385) — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L47386) — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L47387) — Compute sum of squares: sum{ \|x\|^2 }
- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L47388) — Compute absolute value of each element: y[i] = \|x[i]\|
- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L47389) — Add each element pointwise: z[i] = x[i] + y[i]
- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L47390) — Add scalar to each element: y[i] = x[i] + c
- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L47391) — Compute angle of each element: theta[i] = arg{ x[i] }
- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L47392) — Compute complex phase rotation: x[i] = exp{j theta[i]}
- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/audio.lm2#L47393) — Initialize vector with scalar: x[i] = c (scalar)
- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47394) — Multiply each element pointwise: z[i] = x[i] * y[i]
- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L47395) — Multiply each element with scalar: y[i] = x[i] * c
- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L47396) — Compute l-2 norm: sqrt{ sum{ \|x\|^2 } }
- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L47397) — Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)
- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/audio.lm2#L47398) — Compute l-p norm: { sum{ \|x\|^p } }^(1/p)
- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/audio.lm2#L47399) — Compute sum of squares: sum{ \|x\|^2 }


<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Level, source position, format and prepared message argument list. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L47400) — append a log message to the logger with variable arguments


<a id="family-dsp-matrix-real"></a>
### Dense real matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L47402) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L47403) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47404) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L47405) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L47406) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L47407) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L47408) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47409) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47410) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47411) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47412) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L47413) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47414) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47415) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47416) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L47417) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47418) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47419) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L47420) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47421) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47422) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47423) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L47424) — Print array as matrix to stdout
- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47425) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L47426) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47427) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L47428) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47429) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47430) — Generate the all-zeros matrix of size \(n\)
- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L47431) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L47432) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47433) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L47434) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L47435) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L47436) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L47437) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47438) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47439) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47440) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47441) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L47442) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47443) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47444) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47445) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L47446) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47447) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47448) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L47449) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47450) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47451) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47452) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L47453) — Print array as matrix to stdout
- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47454) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L47455) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47456) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L47457) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47458) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47459) — Generate the all-zeros matrix of size \(n\)
- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L47489) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L47490) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47491) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L47492) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L47493) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L47494) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L47495) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47496) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47497) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47498) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47499) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L47500) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47501) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47502) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47503) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47504) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47505) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47506) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L47507) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47508) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47509) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47510) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L47511) — Print array as matrix to stdout
- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47512) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L47513) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47514) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L47515) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47516) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47517) — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-matrix-complex"></a>
### Dense complex matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L47460) — Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\).
- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L47461) — Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\)
- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L47462) — Solve linear system of equations using conjugate gradient method.
- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L47463) — Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)
- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L47464) — Compute the determinant of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L47465) — Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)
- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L47466) — Generate the identity square matrix of size \(n\)
- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L47467) — Perform Gauss-Jordan elimination on matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47468) — Perform orthonormalization using the Gram-Schmidt algorithm
- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47469) — Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L47470) — Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L47471) — Compute the inverse of a square matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L47472) — Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)
- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L47473) — Perform L/U/P decomposition using Crout's method
- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L47474) — Perform L/U/P decomposition, Doolittle's method
- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47475) — Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\).
- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L47476) — Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L47477) — Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L47478) — Generate the all-ones matrix of size \(n\)
- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L47479) — Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L47480) — Pivot on element \(\vec{X}_{i,j}\)
- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L47481) — Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47482) — Print array as matrix to stdout
- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L47483) — Compute QR decomposition using the Gram–Schmidt algorithm: `A = Q R`.
- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L47484) — Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)
- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L47485) — Swap rows _r1 and _r2 of matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L47486) — Compute the in-place transpose of the matrix \(\vec{X}\)
- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L47487) — Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix.
- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47488) — Generate the all-zeros matrix of size \(n\)


<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_p`, `_poly`, `_k` | Coefficients in ascending powers; `_k` is their count and degree is `_k−1`. Fitting writes the result here. |
| `_x`, `_y`, `_n`, `_x0` | For fit/interpolation, `_n` points and values; `_x0` is the evaluation point. For `val`, `_x` is one argument value. |
| `_w`, `_roots` | Barycentric weights or output array of `_k−1` roots. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Polynomial factors with specified orders and the result coefficient array. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47760) — Find the complex roots of a polynomial.
- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47761) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L47763) — Perform least-squares polynomial fit on data set
- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47764) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47765) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L47767) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L47768) — Evaluate polynomial _p at value _x
- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47769) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47774) — Find the complex roots of a polynomial.
- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47775) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L47777) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47778) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47779) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L47781) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L47782) — Evaluate polynomial _p at value _x
- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47783) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47788) — Find the complex roots of a polynomial.
- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47789) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L47791) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47792) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47793) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47795) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L47796) — Evaluate polynomial _p at value _x
- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47797) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.
- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L47802) — Find the complex roots of a polynomial.
- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/audio.lm2#L47803) — Find the complex roots of the polynomial using Bairstow's method.
- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L47805) — Perform least-squares polynomial fit on data set
- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L47806) — Perform Lagrange polynomial exact fit on data set
- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47807) — Compute Lagrange polynomial fit in the barycentric form.
- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L47809) — Multiply polynomials `a` and `b`; the result has `length(a) + length(b) - 1` coefficients.
- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L47810) — Evaluate polynomial _p at value _x
- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L47811) — Perform Lagrange polynomial interpolation using the barycentric form of the weights.


<a id="family-dsp-smatrix"></a>
### Sparse matrices

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Row/column counts; in element access, `_m`, `_n` specify row and column indices. |
| `_v` | Value to store in a sparse-matrix element. |
| `_x`, `_y`, `_z`, `_A` | Selected operation’s matrices/vectors: `_z` is the binary matrix-operation result, `_y` the matrix–vector product output. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L48117) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L48118) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L48119) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L48120) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48121) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L48122) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L48123) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L48124) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L48125) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L48126) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L48127) — multiply sparse binary matrix by floating-point matrix
- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L48128) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L48130) — Zero all elements and clear memory
- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L48131) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L48132) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L48133) — Multiply sparse matrix by vector
- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L48134) — multiply sparse binary matrix by floating-point vector
- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L48135) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L48136) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L48137) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L48138) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48139) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L48140) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L48141) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L48142) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L48143) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L48144) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L48145) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48147) — Zero all elements and clear memory
- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L48148) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L48149) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L48150) — Multiply sparse matrix by vector
- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L48151) — Zero all elements and retain allocated memory
- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L48152) — Create \(M \times N\) sparse matrix, initialized with zeros
- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L48153) — Create \(M \times N\) sparse matrix, initialized on array
- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L48154) — Delete an element at index, freeing memory
- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48155) — Destroy object, freeing all internal memory
- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L48156) — Initialize to identity matrix; set all diagonal elements to 1, all others to 0.
- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L48157) — Get the value from matrix at specified row and column
- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L48158) — Insert an element at index, allocating memory as necessary
- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L48159) — Determine if value has been set (allocated memory)
- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L48160) — Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)
- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L48161) — Print sparse matrix in compact form to stdout
- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L48163) — Zero all elements and clear memory
- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L48164) — Set the value in matrix at specified row and column, allocating memory if needed
- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L48165) — Get size of sparse matrix (number of rows and columns)
- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L48166) — Multiply sparse matrix by vector


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
