# base:cmpfit — method reference

Pinned source version: `1.5`. License: LicenseRef-Markwardt-and-MINPACK.

<a id="example"></a>
## LMX example · `mpfit`

Fitting one parameter to one observation requires a function that computes the difference from the model. Supply a null C callback as `residual`. The remaining pointers are also null in this case.

```lm2
MissingResidualFunction:
    math\fit\cmpfit\mp_func: residual
    @double: parameters
    @math\fit\cmpfit\mp_par: limits
    @math\fit\cmpfit\mp_config: options
    @: userData
    @math\fit\cmpfit\mp_result: report
    return: int
    run:
        int: samples := 1
        int: parameterCount := 1
        return: math\fit\cmpfit\mpfit(residual samples parameterCount parameters limits options userData report)
```

The code `MP_ERR_FUNC` (−17) identifies the missing callback before fitting starts.

[`mpfit`](#method-capi_093ab4309a828439)

## Practical examples

- [Fitting a calibration line](#scenario-more_science_fit_calibration_line)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_093ab4309a828439"></a>
## `mpfit`

External function prototype declarations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `funct` | `mp_func` | Residual function called with the parameter vector and output residuals, with optional derivative columns and user data. † |
| `m` | `int` | Number of residual values (observations) used in the least-squares fit. † |
| `npar` | `int` | Number of entries in `pars`. † |
| `xall` | `@double` | All parameter values: the initial estimate on entry and the fitted values on return. † |
| `pars` | `@mp_par` | Per-parameter constraints and differentiation settings, including fixed values, bounds and finite-difference steps. † |
| `config` | `@mp_config` | Solver controls such as convergence tolerances, iteration/evaluation limits and step factors. † |
| `private_data` | `@` | Application-defined context associated with this operation or object. † |
| `result` | `@mp_result` | Fit report receiving status, residual norms and iteration counts, with optional residual, uncertainty and covariance arrays. † |

**LMX result type:** `int`.

```c
extern int mpfit ( mp_func funct , int m , int npar , double * xall , mp_par * pars , mp_config * config , void * private_data , mp_result * result )
```

**Native result:** `int`.

**Call shape [`mpfit`](../math.lm2#L2910):**

```lm2
math\fit\cmpfit\mpfit(input_funct input_m input_npar input_xall input_pars input_config input_private_data input_result)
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

**C implementation:** [mpfit.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=en#line-272)

Source: [mpfit.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.c&lang=en#line-62) · [mpfit.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.h&lang=en#line-171) · [LMX adapter: math.lm2:2886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2886) · [mpfit.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmpfit%2Fmpfit.h&lang=en#line-172) · [LMX adapter: math.lm2:2886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2886)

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
        math\fit\cmpfit\mp_result: result
        Standard\memset(@result 0 sizeof(result))
        int: status := math\fit\mpfit(CmpfitNative\calibrationResidual() 4 2 @parameters[0] 0 0 0 @result)
        Standard\assert(status >= CmpfitNative\chiConverged() && status <= CmpfitNative\directionConverged())
        Standard\assert(math\fabs(parameters[0] - 1) < 1e-9 && math\fabs(parameters[1] - 2) < 1e-9)
        Standard\assert(result\bestnorm < 1e-18)
        Standard\puts("fitted calibration: y = 1 + 2*x")
        return: 0
```

Least squares finds y=1+2x. Check both parameters within 10⁻⁹, a converged status, and a sum of squared residuals below 10⁻¹⁸.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fit_calibration_line.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fit_calibration_line.lm3&lang=en&ref=main#line-1)
