# Curve fitting

Curve fitting — the CMinpack and CMPFIT libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.fit`.

Provide an initial estimate and a residual method for parameter fitting. `lmdif` and `lmder` solve nonlinear least-squares problems; `hybrd` and `hybrj` find a system's root. Jacobian variants receive that matrix from the application.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMPFIT | [Help](../../docs/core_catalog/bindings/base_cmpfit.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_cmpfit.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2820) | Levenberg-Marquardt fitting of residual functions with parameter bounds and fit diagnostics. |
| CMinpack | [Help](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L2019) | MINPACK nonlinear least-squares and root-finding routines, including a scaled norm that avoids unnecessary floating-point overflow and underflow. |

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

- [`math.fit\lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2471)

  **Call shape [`lmstr1`](../../docs/core_catalog/bindings/math.lm2#L2471):**

  ```lm2
  math.fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
  ```

  Source: [cminpack.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-294) · [LMX adapter: math.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2446)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0bc0c6425b59a728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:294 (cminpack: lmstr1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-294) · [LMX adapter: math.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2446)

- [`math.fit\lmstr`](../../docs/core_catalog/bindings/math.lm2#L2517)

  **Call shape [`lmstr`](../../docs/core_catalog/bindings/math.lm2#L2517):**

  ```lm2
  math.fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Source: [cminpack.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-302) · [LMX adapter: math.lm2:2476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2476)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_b23100bb9a977a8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:302 (cminpack: lmstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-302) · [LMX adapter: math.lm2:2476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2476)

- [`math.fit\hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2394)

  **Call shape [`hybrj1`](../../docs/core_catalog/bindings/math.lm2#L2394):**

  ```lm2
  math.fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
  ```

  Source: [cminpack.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-233) · [LMX adapter: math.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2372)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_7369ca7ac0515fd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:233 (cminpack: hybrj1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-233) · [LMX adapter: math.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2372)

- [`math.fit\hybrj`](../../docs/core_catalog/bindings/math.lm2#L2441)

  **Call shape [`hybrj`](../../docs/core_catalog/bindings/math.lm2#L2441):**

  ```lm2
  math.fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Source: [cminpack.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-241) · [LMX adapter: math.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2399)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_8171e2837f370054).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:241 (cminpack: hybrj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-241) · [LMX adapter: math.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2399)

- [`math.fit\hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2291)

  **Call shape [`hybrd1`](../../docs/core_catalog/bindings/math.lm2#L2291):**

  ```lm2
  math.fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
  ```

  <a id="worked-capi_2ba09feffb6cabc4"></a>
  **LMX example · `hybrd1`**

  Compare the result of `hybrd1` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := math.fit\cminpack\hybrd1(fcn_nn p n x fvec tol wa lwa)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  Source: [cminpack.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-215) · [LMX adapter: math.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2273)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_2ba09feffb6cabc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:215 (cminpack: hybrd1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-215) · [LMX adapter: math.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2273)

  <a id="scenario-more_science_nonlinear_square_root"></a>
  **A root of a nonlinear equation**

  Find the positive root of x²−2=0 with MINPACK’s hybrid method. Initial guess 1 selects the desired branch; one variable requires eight workspace elements.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_cminpack.lm2"

  NonlinearSquareRoot:
      return: int
      run:
          [1]double:
              x := [1]
              residual
          [8]double: work
          int: status := math.fit\hybrd1(CminpackNative\squareRootResidual() 0 1 @x[0] @residual[0] 1e-10 @work[0] 8)
          Standard\assert(status = 1)
          Standard\assert(math.fabs(x[0] - math.sqrt(2.0)) < 1e-10)
          Standard\assert(math.fabs(residual[0]) < 1e-12)
          Standard\puts("root of x^2 - 2 = sqrt(2); residual < 1e-12")
          return: 0
  ```

  The result is √2 with absolute error below 10⁻¹⁰. Check convergence and a residual below 10⁻¹².

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.lm3&lang=en&ref=main#line-1)

- [`math.fit\hybrd`](../../docs/core_catalog/bindings/math.lm2#L2268)

  **Call shape [`hybrd`](../../docs/core_catalog/bindings/math.lm2#L2268):**

  ```lm2
  math.fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Source: [cminpack.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-223) · [LMX adapter: math.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2223)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_ac25b6f8d8f3096c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:223 (cminpack: hybrd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-223) · [LMX adapter: math.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2223)

- [`math.fit\lmder`](../../docs/core_catalog/bindings/math.lm2#L2367)

  **Call shape [`lmder`](../../docs/core_catalog/bindings/math.lm2#L2367):**

  ```lm2
  math.fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Source: [cminpack.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-282) · [LMX adapter: math.lm2:2326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2326)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_145d7be088dce97c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:282 (cminpack: lmder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-282) · [LMX adapter: math.lm2:2326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2326)

- [`math.fit\lmder1`](../../docs/core_catalog/bindings/math.lm2#L2321)

  **Call shape [`lmder1`](../../docs/core_catalog/bindings/math.lm2#L2321):**

  ```lm2
  math.fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
  ```

  Source: [cminpack.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-273) · [LMX adapter: math.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2296)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_426e4f1dc54bb345).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:273 (cminpack: lmder1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-273) · [LMX adapter: math.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2296)

- [`math.fit\lmdif`](../../docs/core_catalog/bindings/math.lm2#L2163)

  **Call shape [`lmdif`](../../docs/core_catalog/bindings/math.lm2#L2163):**

  ```lm2
  math.fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
  ```

  Source: [cminpack.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-261) · [LMX adapter: math.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2120)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_ebba22cf594ca118).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:261 (cminpack: lmdif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-261) · [LMX adapter: math.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2120)

- [`math.fit\lmdif1`](../../docs/core_catalog/bindings/math.lm2#L2189)

  **Call shape [`lmdif1`](../../docs/core_catalog/bindings/math.lm2#L2189):**

  ```lm2
  math.fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
  ```

  Source: [cminpack.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-252) · [LMX adapter: math.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2168)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_cedcb3f6954005a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:252 (cminpack: lmdif1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-252) · [LMX adapter: math.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2168)

- [`math.fit\mpfit`](../../docs/core_catalog/bindings/math.lm2#L2846)

  External function prototype declarations

  **Call shape [`mpfit`](../../docs/core_catalog/bindings/math.lm2#L2846):**

  ```lm2
  math.fit\cmpfit\mpfit(input_funct input_m input_npar input_xall input_pars input_config input_private_data input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **********

  subroutine mpfit

  the purpose of mpfit is to minimize the sum of the squares of
  m nonlinear functions in n variables by a modification of
  the levenberg-marquardt algorithm. the user must provide a
  subroutine which calculates the functions. the jacobian is
  then calculated by a finite-difference approximation.

  mp_funct funct - function to be minimized
  int m          - number of data points
  int npar       - number of fit parameters
  double *xall   - array of n initial parameter values
  upon return, contains adjusted parameter values
  mp_par *pars   - array of npar structures specifying constraints;
  or 0 (null pointer) for unconstrained fitting
  [ see README and mpfit.h for definition & use of mp_par]
  mp_config *config - pointer to structure which specifies the
  configuration of mpfit(); or 0 (null pointer)
  if the default configuration is to be used.

  See README and mpfit.h for definition and use
  of config.
  void *private  - any private user data which is to be passed directly
  to funct without modification by mpfit().
  mp_result *result - pointer to structure, which upon return, contains
  the results of the fit. The user should zero this
  structure. If any of the array values are to be
  returned, the user should allocate storage for them
  and assign the corresponding pointer in *result.

  Upon return, *result will be updated, and
  any of the non-null arrays will be filled.

  FORTRAN DOCUMENTATION BELOW

  the subroutine statement is

  subroutine lmdif(fcn,m,n,x,fvec,ftol,xtol,gtol,maxfev,epsfcn,
  diag,mode,factor,nprint,info,nfev,fjac,
  ldfjac,ipvt,qtf,wa1,wa2,wa3,wa4)

  where

  fcn is the name of the user-supplied subroutine which
  calculates the functions. fcn must be declared
  in an external statement in the user calling
  program, and should be written as follows.

  subroutine fcn(m,n,x,fvec,iflag)
  integer m,n,iflag
  double precision x(n),fvec(m)
  ----------
  calculate the functions at x and
  return this vector in fvec.
  ----------
  return
  end

  the value of iflag should not be changed by fcn unless
  the user wants to terminate execution of lmdif.
  in this case set iflag to a negative integer.

  m is a positive integer input variable set to the number
  of functions.

  n is a positive integer input variable set to the number
  of variables. n must not exceed m.

  x is an array of length n. on input x must contain
  an initial estimate of the solution vector. on output x
  contains the final estimate of the solution vector.

  fvec is an output array of length m which contains
  the functions evaluated at the output x.

  ftol is a nonnegative input variable. termination
  occurs when both the actual and predicted relative
  reductions in the sum of squares are at most ftol.
  therefore, ftol measures the relative error desired
  in the sum of squares.

  xtol is a nonnegative input variable. termination
  occurs when the relative error between two consecutive
  iterates is at most xtol. therefore, xtol measures the
  relative error desired in the approximate solution.

  gtol is a nonnegative input variable. termination
  occurs when the cosine of the angle between fvec and
  any column of the jacobian is at most gtol in absolute
  value. therefore, gtol measures the orthogonality
  desired between the function vector and the columns
  of the jacobian.

  maxfev is a positive integer input variable. termination
  occurs when the number of calls to fcn is at least
  maxfev by the end of an iteration.

  epsfcn is an input variable used in determining a suitable
  step length for the forward-difference approximation. this
  approximation assumes that the relative errors in the
  functions are of the order of epsfcn. if epsfcn is less
  than the machine precision, it is assumed that the relative
  errors in the functions are of the order of the machine
  precision.

  diag is an array of length n. if mode = 1 (see
  below), diag is internally set. if mode = 2, diag
  must contain positive entries that serve as
  multiplicative scale factors for the variables.

  mode is an integer input variable. if mode = 1, the
  variables will be scaled internally. if mode = 2,
  the scaling is specified by the input diag. other
  values of mode are equivalent to mode = 1.

  factor is a positive input variable used in determining the
  initial step bound. this bound is set to the product of
  factor and the euclidean norm of diag*x if nonzero, or else
  to factor itself. in most cases factor should lie in the
  interval (.1,100.). 100. is a generally recommended value.

  nprint is an integer input variable that enables controlled
  printing of iterates if it is positive. in this case,
  fcn is called with iflag = 0 at the beginning of the first
  iteration and every nprint iterations thereafter and
  immediately prior to return, with x and fvec available
  for printing. if nprint is not positive, no special calls
  of fcn with iflag = 0 are made.

  info is an integer output variable. if the user has
  terminated execution, info is set to the (negative)
  value of iflag. see description of fcn. otherwise,
  info is set as follows.

  info = 0  improper input parameters.

  info = 1  both actual and predicted relative reductions
  in the sum of squares are at most ftol.

  info = 2  relative error between two consecutive iterates
  is at most xtol.

  info = 3  conditions for info = 1 and info = 2 both hold.

  info = 4  the cosine of the angle between fvec and any
  column of the jacobian is at most gtol in
  absolute value.

  info = 5  number of calls to fcn has reached or
  exceeded maxfev.

  info = 6  ftol is too small. no further reduction in
  the sum of squares is possible.

  info = 7  xtol is too small. no further improvement in
  the approximate solution x is possible.

  info = 8  gtol is too small. fvec is orthogonal to the
  columns of the jacobian to machine precision.

  nfev is an integer output variable set to the number of
  calls to fcn.

  fjac is an output m by n array. the upper n by n submatrix
  of fjac contains an upper triangular matrix r with
  diagonal elements of nonincreasing magnitude such that

  t     t	   t
  p *(jac *jac)*p = r *r,

  where p is a permutation matrix and jac is the final
  calculated jacobian. column j of p is column ipvt(j)
  (see below) of the identity matrix. the lower trapezoidal
  part of fjac contains information generated during
  the computation of r.

  ldfjac is a positive integer input variable not less than m
  which specifies the leading dimension of the array fjac.

  ipvt is an integer output array of length n. ipvt
  defines a permutation matrix p such that jac*p = q*r,
  where jac is the final calculated jacobian, q is
  orthogonal (not stored), and r is upper triangular
  with diagonal elements of nonincreasing magnitude.
  column j of p is column ipvt(j) of the identity matrix.

  qtf is an output array of length n which contains
  the first n elements of the vector (q transpose)*fvec.

  wa1, wa2, and wa3 are work arrays of length n.

  wa4 is a work array of length m.

  subprograms called

  user-supplied ...... fcn

  minpack-supplied ... dpmpar,enorm,fdjac2,lmpar,qrfac

  fortran-supplied ... dabs,dmax1,dmin1,dsqrt,mod

  argonne national laboratory. minpack project. march 1980.
  burton s. garbow, kenneth e. hillstrom, jorge j. more

  **********

  </details>

  **C implementation:** [mpfit.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=en#line-272)

  Source: [mpfit.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=en#line-62) · [mpfit.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.h&lang=en#line-171) · [LMX adapter: math.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_cmpfit.md#method-capi_093ab4309a828439).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Author's source: cmpfit](https://pages.physics.wisc.edu/~craigm/idl/cmpfit.html)

  <a id="scenario-more_science_fit_calibration_line"></a>
  **Fitting a calibration line**

  Fit intercept and slope to (0,1), (1,3), (2,5), and (3,7), starting from zero parameters. The residual callback returns model minus measurement at each point.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_cmpfit.lm2"

  FitCalibrationLine:
      return: int
      run:
          [2]double: parameters := [0, 0]
          math.fit\cmpfit\mp_result: result
          Standard\memset(@result 0 sizeof(result))
          int: status := math.fit\mpfit(CmpfitNative\calibrationResidual() 4 2 @parameters[0] 0 0 0 @result)
          Standard\assert(status >= CmpfitNative\chiConverged() && status <= CmpfitNative\directionConverged())
          Standard\assert(math.fabs(parameters[0] - 1) < 1e-9 && math.fabs(parameters[1] - 2) < 1e-9)
          Standard\assert(result\bestnorm < 1e-18)
          Standard\puts("fitted calibration: y = 1 + 2*x")
          return: 0
  ```

  Least squares finds y=1+2x. Check both parameters within 10⁻⁹, a converged status, and a sum of squared residuals below 10⁻¹⁸.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fit_calibration_line.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fit_calibration_line.lm3&lang=en&ref=main#line-1)

<a id="example-capi_093ab4309a828439"></a>
### LMX example · `mpfit`

Fitting one parameter to one observation requires a function that computes the difference from the model. Supply a null C callback as `residual`. The remaining pointers are also null in this case.

```lm2
MissingResidualFunction:
    math.fit\cmpfit\mp_func: residual
    @double: parameters
    @math.fit\cmpfit\mp_par: limits
    @math.fit\cmpfit\mp_config: options
    @: userData
    @math.fit\cmpfit\mp_result: report
    return: int
    run:
        int: samples := 1, parameterCount := 1
        return: math.fit\cmpfit\mpfit(residual samples parameterCount parameters limits options userData report)
```

The code `MP_ERR_FUNC` (−17) identifies the missing callback before fitting starts.

[`mpfit`](../../docs/core_catalog/bindings/help/base_cmpfit.md#method-capi_093ab4309a828439) · [Reference inputs](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L95) · [Call check](../../docs/core_catalog/bindings/base_cmpfit.help.lm2#L115)

**Practical examples**

- [Fitting a calibration line](../../docs/core_catalog/bindings/help/base_cmpfit.md#scenario-more_science_fit_calibration_line)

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

- [`math.fit\chkder`](../../docs/core_catalog/bindings/math.lm2#L2577)

  **Call shape [`chkder`](../../docs/core_catalog/bindings/math.lm2#L2577):**

  ```lm2
  math.fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
  ```

  **C implementation:** [chkder.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fchkder.c&lang=en#line-11)

  Source: [cminpack.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-311) · [LMX adapter: math.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2556)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_7774c65c31c0e1dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:311 (cminpack: chkder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-311) · [LMX adapter: math.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2556)

- [`math.fit\covar`](../../docs/core_catalog/bindings/math.lm2#L2767)

  **Call shape [`covar`](../../docs/core_catalog/bindings/math.lm2#L2767):**

  ```lm2
  math.fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
  ```

  **C implementation:** [covar.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar.c&lang=en#line-6)

  Source: [cminpack.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-343) · [LMX adapter: math.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2753)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_124d7695c502971c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:343 (cminpack: covar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-343) · [LMX adapter: math.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2753)

- [`math.fit\covar1`](../../docs/core_catalog/bindings/math.lm2#L2600)

  **Call shape [`covar1`](../../docs/core_catalog/bindings/math.lm2#L2600):**

  ```lm2
  math.fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
  ```

  **C implementation:** [covar1.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar1.c&lang=en#line-12)

  Source: [cminpack.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-354) · [LMX adapter: math.lm2:2582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2582)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_87fc9bbdeb00a280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:354 (cminpack: covar1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-354) · [LMX adapter: math.lm2:2582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2582)

- [`math.fit\dogleg`](../../docs/core_catalog/bindings/math.lm2#L2551)

  **Call shape [`dogleg`](../../docs/core_catalog/bindings/math.lm2#L2551):**

  ```lm2
  math.fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
  ```

  **C implementation:** [dogleg.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdogleg.c&lang=en#line-13)

  Source: [cminpack.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-359) · [LMX adapter: math.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2534)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_cdfb1223f9c4875b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:359 (cminpack: dogleg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-359) · [LMX adapter: math.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2534)

- [`math.fit\dpmpar`](../../docs/core_catalog/bindings/math.lm2#L2088)

  **Call shape [`dpmpar`](../../docs/core_catalog/bindings/math.lm2#L2088):**

  ```lm2
  math.fit\cminpack\dpmpar(input_i)
  ```

  <a id="worked-capi_aa549ecdc1e6355d"></a>
  **LMX example · `dpmpar`**

  Find the gap from one to the next larger machine number.

  ```lm2
  int: parameter := 1
  double: epsilon := math.fit\cminpack\dpmpar(parameter)
  ```

  For standard double precision it is about 2.22 × 10⁻¹⁶.

  **C implementation:** [dpmpar.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdpmpar.c&lang=en#line-9)

  Source: [cminpack.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-316) · [LMX adapter: math.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2082)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_aa549ecdc1e6355d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:316 (cminpack: dpmpar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-316) · [LMX adapter: math.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2082)

- [`math.fit\enorm`](../../docs/core_catalog/bindings/math.lm2#L2529)

  **Call shape [`enorm`](../../docs/core_catalog/bindings/math.lm2#L2529):**

  ```lm2
  math.fit\cminpack\enorm(input_n input_x)
  ```

  **C implementation:** [enorm.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fenorm.c&lang=en#line-98)

  Source: [cminpack.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-319) · [LMX adapter: math.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a3b86c2a6774e584).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:319 (cminpack: enorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-319) · [LMX adapter: math.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2522)

- [`math.fit\fdjac1`](../../docs/core_catalog/bindings/math.lm2#L2218)

  **Call shape [`fdjac1`](../../docs/core_catalog/bindings/math.lm2#L2218):**

  ```lm2
  math.fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
  ```

  Source: [cminpack.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-334) · [LMX adapter: math.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2194)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0938c6c6897a4a61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:334 (cminpack: fdjac1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-334) · [LMX adapter: math.lm2:2194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2194)

- [`math.fit\fdjac2`](../../docs/core_catalog/bindings/math.lm2#L2115)

  **Call shape [`fdjac2`](../../docs/core_catalog/bindings/math.lm2#L2115):**

  ```lm2
  math.fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
  ```

  Source: [cminpack.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-325) · [LMX adapter: math.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2093)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_6597ddabd45c6292).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:325 (cminpack: fdjac2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-325) · [LMX adapter: math.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2093)

- [`math.fit\lmpar`](../../docs/core_catalog/bindings/math.lm2#L2725)

  **Call shape [`lmpar`](../../docs/core_catalog/bindings/math.lm2#L2725):**

  ```lm2
  math.fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
  ```

  **C implementation:** [lmpar.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Flmpar.c&lang=en#line-11)

  Source: [cminpack.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-380) · [LMX adapter: math.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2702)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_18d5e629fc8b1c52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:380 (cminpack: lmpar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-380) · [LMX adapter: math.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2702)

- [`math.fit\qform`](../../docs/core_catalog/bindings/math.lm2#L2677)

  **Call shape [`qform`](../../docs/core_catalog/bindings/math.lm2#L2677):**

  ```lm2
  math.fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
  ```

  **C implementation:** [qform.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqform.c&lang=en#line-10)

  Source: [cminpack.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-371) · [LMX adapter: math.lm2:2666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2666)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_c2c36b97ffc4f9f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:371 (cminpack: qform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-371) · [LMX adapter: math.lm2:2666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2666)

- [`math.fit\qrfac`](../../docs/core_catalog/bindings/math.lm2#L2661)

  **Call shape [`qrfac`](../../docs/core_catalog/bindings/math.lm2#L2661):**

  ```lm2
  math.fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
  ```

  **C implementation:** [qrfac.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrfac.c&lang=en#line-12)

  Source: [cminpack.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-363) · [LMX adapter: math.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a50d792843e5bdbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:363 (cminpack: qrfac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-363) · [LMX adapter: math.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2643)

- [`math.fit\qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2748)

  **Call shape [`qrsolv`](../../docs/core_catalog/bindings/math.lm2#L2748):**

  ```lm2
  math.fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
  ```

  **C implementation:** [qrsolv.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrsolv.c&lang=en#line-6)

  Source: [cminpack.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-367) · [LMX adapter: math.lm2:2730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2730)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_1c4b0c1a60bf29d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:367 (cminpack: qrsolv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-367) · [LMX adapter: math.lm2:2730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2730)

- [`math.fit\r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2617)

  **Call shape [`r1mpyq`](../../docs/core_catalog/bindings/math.lm2#L2617):**

  ```lm2
  math.fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
  ```

  **C implementation:** [r1mpyq.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1mpyq.c&lang=en#line-11)

  Source: [cminpack.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-377) · [LMX adapter: math.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2605)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_51818d7d8ba22d95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:377 (cminpack: r1mpyq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-377) · [LMX adapter: math.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2605)

- [`math.fit\r1updt`](../../docs/core_catalog/bindings/math.lm2#L2638)

  **Call shape [`r1updt`](../../docs/core_catalog/bindings/math.lm2#L2638):**

  ```lm2
  math.fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
  ```

  **C implementation:** [r1updt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1updt.c&lang=en#line-11)

  Source: [cminpack.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-374) · [LMX adapter: math.lm2:2622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2622)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_714df8fa0032c0f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:374 (cminpack: r1updt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-374) · [LMX adapter: math.lm2:2622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2622)

- [`math.fit\rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2697)

  **Call shape [`rwupdt`](../../docs/core_catalog/bindings/math.lm2#L2697):**

  ```lm2
  math.fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
  ```

  **C implementation:** [rwupdt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Frwupdt.c&lang=en#line-11)

  Source: [cminpack.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-385) · [LMX adapter: math.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2682)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_0ae54311ed6ae7be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:385 (cminpack: rwupdt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-385) · [LMX adapter: math.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2682)

<a id="example-capi_a3b86c2a6774e584"></a>
### LMX example · `enorm`

Two model residuals are 3 and 4. Store them in a contiguous array of doubles and find the vector length.

```lm2
ResidualLength:
    const: @double: residuals
    return: double
    run:
        int: count := 2
        return: math.fit\cminpack\enorm(count residuals)
```

The squared residuals sum to 25, giving Euclidean norm 5.

[`enorm`](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#method-capi_a3b86c2a6774e584) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L60) · [Call check](../../docs/core_catalog/bindings/numeric_extra_cminpack.help.lm2#L75)

**Practical examples**

- [A root of a nonlinear equation](../../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#scenario-more_science_nonlinear_square_root)
