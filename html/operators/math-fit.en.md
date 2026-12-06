# Curve fitting

Curve fitting — the CMinpack and CMPFIT libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\fit`.

Provide an initial estimate and a residual method for parameter fitting. `lmdif` and `lmder` solve nonlinear least-squares problems; `hybrd` and `hybrj` find a system's root. Jacobian variants receive that matrix from the application.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMPFIT | [Help](../../docs/core_catalog/bindings/base_cmpfit.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2649) | Levenberg-Marquardt fitting of residual functions with parameter bounds and fit diagnostics. |
| CMinpack | [Help](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L1836) | MINPACK nonlinear least-squares and root-finding routines, including a scaled norm that avoids unnecessary floating-point overflow and underflow. |

## Contents

- [Parameter fitting and system roots](#purpose-fit)
- [Parameters and workspace](#purpose-configuration)

<a id="purpose-fit"></a>
## Parameter fitting and system roots

| Arguments | Meaning and use |
| --- | --- |
| `n`, `m`, `x` | Parameter count, function/residual count and parameter array: initial estimate on input, solution on output. |
| `fvec`, `fjac`, `ldfjac` | Function/residual values and Jacobian; `ldfjac` is the Jacobian storage’s leading dimension. |
| `p` | User data passed to function/Jacobian callbacks. |
| `tol`, `xtol`, `ftol`, `gtol`, `maxfev` | Stopping tolerances and function-evaluation limit. |
| `diag`, `mode`, `factor` | Parameter scales, scale-selection mode and initial step-region size. |
| `wa`, `wa1`, `wa2`, `wa3`, `wa4`, `lwa`, `ipvt`, `qtf` | Work arrays, their available length and factorization results; capacity depends on the solver and n/m. |
| `nfev`, `njev`, `nprint` | Output function/Jacobian counters and diagnostic-callback interval. |

- [`math\fit\lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2324)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmstr1(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0bc0c6425b59a728).

- [`math\fit\lmstr`](../../docs/core_catalog/bindings/math.lm2#L2292)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmstr(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_b23100bb9a977a8d).

- [`math\fit\hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2236)

  **Call shape:**

  ```lm2
  math\fit\cminpack\hybrj1(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; wa := input_wa; lwa := input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_7369ca7ac0515fd8).

- [`math\fit\hybrj`](../../docs/core_catalog/bindings/math.lm2#L2208)

  **Call shape:**

  ```lm2
  math\fit\cminpack\hybrj(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xtol := input_xtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_8171e2837f370054).

- [`math\fit\hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2068)

  **Call shape:**

  ```lm2
  math\fit\cminpack\hybrd1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; wa := input_wa; lwa := input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_2ba09feffb6cabc4).

- [`math\fit\hybrd`](../../docs/core_catalog/bindings/math.lm2#L2044)

  **Call shape:**

  ```lm2
  math\fit\cminpack\hybrd(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; xtol := input_xtol; maxfev := input_maxfev; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_ac25b6f8d8f3096c).

- [`math\fit\lmder`](../../docs/core_catalog/bindings/math.lm2#L2156)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmder(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_145d7be088dce97c).

- [`math\fit\lmder1`](../../docs/core_catalog/bindings/math.lm2#L2100)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmder1(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_426e4f1dc54bb345).

- [`math\fit\lmdif`](../../docs/core_catalog/bindings/math.lm2#L1928)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmdif(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_ebba22cf594ca118).

- [`math\fit\lmdif1`](../../docs/core_catalog/bindings/math.lm2#L1956)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmdif1(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; iwa := input_iwa; wa := input_wa; lwa := input_lwa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_cedcb3f6954005a6).

- [`math\fit\mpfit`](../../docs/core_catalog/bindings/math.lm2#L2672)

  External function prototype declarations

  **Call shape:**

  ```lm2
  math\fit\cmpfit\mpfit(funct := input_funct; m := input_m; npar := input_npar; xall := input_xall; pars := input_pars; config := input_config; private_data := input_private_data; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpfit.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cmpfit/mpfit.c#L62) · [mpfit.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cmpfit/mpfit.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cmpfit.md#method-capi_093ab4309a828439).

<a id="example-capi_093ab4309a828439"></a>
### Call template: `math\fit\mpfit`

Check the explicit missing-callback error before a fit can start.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.mp_func: funct
        int: m
        int: npar
        @double: xall
        @c.mp_par: pars
        @c.mp_config: config
        @: private_data
        @c.mp_result: result
        return: int
        run:
            return: math\fit\mpfit(funct := funct; m := m; npar := npar; xall := xall; pars := pars; config := config; private_data := private_data; result := result)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `funct` | `0` — A native null callback; this deliberately exercises MP_ERR_FUNC. |
| `m` | `1` — One residual slot, unused because callback validation fails first. |
| `npar` | `1` — One parameter slot, unused because callback validation fails first. |
| `xall` | `0` — Native null, unused on this early error path. |
| `pars` | `0` — Native null parameter constraints. |
| `config` | `0` — Native null configuration selects defaults. |
| `private_data` | `0` — Native null user data. |
| `result` | `0` — Native null result output. |

Conditions of this example:

- Admit an optional native null function pointer; do not substitute an asynchronous Message handler for a C return-value callback.

The check expects the native result: `-17`.

[LMX example](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L82) · [LMX test](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L102)

Test execution status: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Parameters and workspace

Workspace size depends on the number of parameters and residuals. Tolerances define stopping conditions, and a completion code describes the fit's outcome.

| Arguments | Meaning and use |
| --- | --- |
| `m`, `n`, `x`, `fvec` | Problem dimensions, evaluation point and function values. |
| `fjac`, `ldfjac`, `r`, `ldr` | Jacobian/triangular factor and each storage’s leading dimension. |
| `diag`, `delta`, `par` | Scaling, allowed step radius and Levenberg–Marquardt parameter. |
| `wa`, `wa1`, `wa2`, `sdiag`, `qtb`, `ipvt` | Work buffers, diagonal/transformed right-hand vector and column permutation. |
| `tol`, `epsfcn`, `p` | Tolerance, estimated relative function error and callback user data. |

- [`math\fit\chkder`](../../docs/core_catalog/bindings/math.lm2#L2388)

  **Call shape:**

  ```lm2
  math\fit\cminpack\chkder(m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xp := input_xp; fvecp := input_fvecp; mode := input_mode; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_7774c65c31c0e1dd).

- [`math\fit\covar`](../../docs/core_catalog/bindings/math.lm2#L2596)

  **Call shape:**

  ```lm2
  math\fit\cminpack\covar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_124d7695c502971c).

- [`math\fit\covar1`](../../docs/core_catalog/bindings/math.lm2#L2412)

  **Call shape:**

  ```lm2
  math\fit\cminpack\covar1(m := input_m; n := input_n; fsumsq := input_fsumsq; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_87fc9bbdeb00a280).

- [`math\fit\dogleg`](../../docs/core_catalog/bindings/math.lm2#L2361)

  **Call shape:**

  ```lm2
  math\fit\cminpack\dogleg(n := input_n; r := input_r; lr := input_lr; diag := input_diag; qtb := input_qtb; delta := input_delta; x := input_x; wa1 := input_wa1; wa2 := input_wa2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_cdfb1223f9c4875b).

- [`math\fit\dpmpar`](../../docs/core_catalog/bindings/math.lm2#L1844)

  **Call shape:**

  ```lm2
  math\fit\cminpack\dpmpar(i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_aa549ecdc1e6355d).

- [`math\fit\enorm`](../../docs/core_catalog/bindings/math.lm2#L2336)

  **Call shape:**

  ```lm2
  math\fit\cminpack\enorm(n := input_n; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a3b86c2a6774e584).

- [`math\fit\fdjac1`](../../docs/core_catalog/bindings/math.lm2#L1988)

  **Call shape:**

  ```lm2
  math\fit\cminpack\fdjac1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; wa1 := input_wa1; wa2 := input_wa2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0938c6c6897a4a61).

- [`math\fit\fdjac2`](../../docs/core_catalog/bindings/math.lm2#L1872)

  **Call shape:**

  ```lm2
  math\fit\cminpack\fdjac2(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; epsfcn := input_epsfcn; wa := input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_6597ddabd45c6292).

- [`math\fit\lmpar`](../../docs/core_catalog/bindings/math.lm2#L2552)

  **Call shape:**

  ```lm2
  math\fit\cminpack\lmpar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; delta := input_delta; par := input_par; x := input_x; sdiag := input_sdiag; wa1 := input_wa1; wa2 := input_wa2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_18d5e629fc8b1c52).

- [`math\fit\qform`](../../docs/core_catalog/bindings/math.lm2#L2498)

  **Call shape:**

  ```lm2
  math\fit\cminpack\qform(m := input_m; n := input_n; q := input_q; ldq := input_ldq; wa := input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_c2c36b97ffc4f9f5).

- [`math\fit\qrfac`](../../docs/core_catalog/bindings/math.lm2#L2481)

  **Call shape:**

  ```lm2
  math\fit\cminpack\qrfac(m := input_m; n := input_n; a := input_a; lda := input_lda; pivot := input_pivot; ipvt := input_ipvt; lipvt := input_lipvt; rdiag := input_rdiag; acnorm := input_acnorm; wa := input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a50d792843e5bdbb).

- [`math\fit\qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2577)

  **Call shape:**

  ```lm2
  math\fit\cminpack\qrsolv(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; x := input_x; sdiag := input_sdiag; wa := input_wa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_1c4b0c1a60bf29d9).

- [`math\fit\r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2431)

  **Call shape:**

  ```lm2
  math\fit\cminpack\r1mpyq(m := input_m; n := input_n; a := input_a; lda := input_lda; v := input_v; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_51818d7d8ba22d95).

- [`math\fit\r1updt`](../../docs/core_catalog/bindings/math.lm2#L2454)

  **Call shape:**

  ```lm2
  math\fit\cminpack\r1updt(m := input_m; n := input_n; s := input_s; ls := input_ls; u := input_u; v := input_v; w := input_w; sing := input_sing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_714df8fa0032c0f6).

- [`math\fit\rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2521)

  **Call shape:**

  ```lm2
  math\fit\cminpack\rwupdt(n := input_n; r := input_r; ldr := input_ldr; w := input_w; b := input_b; alpha := input_alpha; cos := input_cos; sin := input_sin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0ae54311ed6ae7be).

<a id="example-capi_a3b86c2a6774e584"></a>
### Call template: `math\fit\enorm`

Measure the Euclidean norm of the double-precision residual vector [3,4].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: n
        c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b: x
        return: double
        run:
            return: math\fit\enorm(n := n; x := x)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `n` | `2` — Number of vector elements. |
| `x` | An admitted contiguous array of two native doubles, 3.0 and 4.0. |

Conditions of this example:

- Use the double-precision CMINPACK profile matching the catalog declaration.
- The input vector is borrowed read-only for the duration of the call.

The check expects the native result: `5.0`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L66)

Test execution status: `NOT_RUN`.
