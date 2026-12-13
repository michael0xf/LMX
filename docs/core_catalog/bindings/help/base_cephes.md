# base:cephes — method reference

Pinned source version: `Netlib Cephes double suite (release 2.8-era sources; primary archives verified 2026-11-25)`. License: LicenseRef-Cephes-Netlib.

<a id="example"></a>
## LMX example · `lmx_cephes_erf`

Find the probability below the centre of a standard normal distribution. At the centre the argument of the error function is zero.

```lm2
NormalMidpoint:
    return: double
    run:
        double: offset := 0.0
        double: errorFunction := math\cephes\erf(offset)
        return: (errorFunction + 1.0) / 2.0
```

The error function returns 0. Rescaling gives 0.5, as half the probability lies below the centre.

[`lmx_cephes_erf`](#method-capi_24f08cafb8396540)

## Practical examples

- [The first node of a radial profile](#scenario-cephes-bessel-radial-node)
- [The probability of accepting a batch](#scenario-cephes-binomial-inspection)
- [A sensor calibration polynomial](#scenario-cephes-calibration-polynomial)
- [Counting permutations with the gamma function](#scenario-cephes-gamma-factorial)
- [A cutoff for the highest five percent](#scenario-cephes-normal-quantile)
- [Measurements within tolerance](#scenario-cephes-normal-tolerance)
- [The probability of exceeding capacity](#scenario-cephes-poisson-capacity)
- [A small relative change without cancellation](#scenario-cephes-small-relative-change)

## Function examples

[`lmx_cephes_beta`](#worked-capi_3d4cb6851988156f) · [`lmx_cephes_cabs`](#worked-capi_c97bb84f7b8a882e) · [`lmx_cephes_cbrt`](#worked-capi_86d2aa733a3ead84) · [`lmx_cephes_cosdg`](#worked-capi_3b1a44b875dcf302)

[`lmx_cephes_exp10`](#worked-capi_97202826a3bde671) · [`lmx_cephes_exp2`](#worked-capi_c88e9af4ff5e26f6) · [`lmx_cephes_gamma`](#worked-capi_6bf54a6c5d8fab87) · [`lmx_cephes_hypot`](#worked-capi_20a89ab2d387434d)

[`lmx_cephes_isfinite`](#worked-capi_df723c3806466f09) · [`lmx_cephes_ldexp`](#worked-capi_5a478906bb005183) · [`lmx_cephes_log10`](#worked-capi_edf5bff2e4c2e8d0) · [`lmx_cephes_log2`](#worked-capi_8e816e1b7f7cfe00)

[`lmx_cephes_mtherr`](#worked-capi_2a187df77e099022) · [`lmx_cephes_ndtr`](#worked-capi_b6c2d7ef91645c69) · [`lmx_cephes_ndtri`](#worked-capi_f95e398fdfa64a9a) · [`lmx_cephes_p1evl`](#worked-capi_a055bd6490b30c33)

[`lmx_cephes_powi`](#worked-capi_3e15da4c096424a9) · [`lmx_cephes_radian`](#worked-capi_b34f901217b6203d) · [`lmx_cephes_sindg`](#worked-capi_e5fb67267e74e3fb) · [`lmx_cephes_sqrt`](#worked-capi_ea061486af6a4996)

[`lmx_cephes_struve`](#worked-capi_e6aa6da07e327a33) · [`lmx_cephes_tandg`](#worked-capi_7997c922227d0171)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_d0f76abc823ccaa5"></a>
## `lmx_cephes_acos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Value whose inverse cosine is returned in radians. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_acos ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_acos`](../math.lm2#L253):**

```lm2
math\cephes\acos(input_x)
```

**C implementation:** [asin.c:306 (acos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=en#line-306)

Source: [lmx_cephes.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-12) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_35a9f3429093c77c"></a>
## `lmx_cephes_acosh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value whose inverse hyperbolic cosine is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_acosh ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_acosh`](../math.lm2#L258):**

```lm2
math\cephes\acosh(input_x)
```

**C implementation:** [acosh.c:137 (acosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Facosh.c&lang=en#line-137)

Source: [lmx_cephes.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-13) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4471672649e43562"></a>
## `lmx_cephes_airy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real coordinate at which the Airy functions and their derivatives are evaluated. † |
| `ai` | `@double` | Destination for Ai(x). † |
| `aip` | `@double` | Destination for the derivative Ai'(x). † |
| `bi` | `@double` | Destination for Bi(x). † |
| `bip` | `@double` | Destination for the derivative Bi'(x). † |

**LMX result type:** `int`.

```c
extern int lmx_cephes_airy ( double x , double * ai , double * aip , double * bi , double * bip )
```

**Native result:** `int`.

**Call shape [`lmx_cephes_airy`](../math.lm2#L708):**

```lm2
math\cephes\airy(input_x input_ai input_aip input_bi input_bip)
```

**C implementation:** [airy.c:838 (airy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fairy.c&lang=en#line-838)

Source: [lmx_cephes.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-14) · [LMX adapter: math.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-695) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_23f162730a07fe23"></a>
## `lmx_cephes_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Value whose inverse sine is returned in radians. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_asin ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_asin`](../math.lm2#L263):**

```lm2
math\cephes\asin(input_x)
```

**C implementation:** [asin.c:255 (asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=en#line-255)

Source: [lmx_cephes.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-15) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4145cc15c4127cb7"></a>
## `lmx_cephes_asinh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xx` | `double` | Real value whose inverse hyperbolic sine is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_asinh ( double xx )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_asinh`](../math.lm2#L511):**

```lm2
math\cephes\asinh(input_xx)
```

**C implementation:** [asinh.c:123 (asinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasinh.c&lang=en#line-123)

Source: [lmx_cephes.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-16) · [LMX adapter: math.lm2:506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-506) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a40fe436376db8ab"></a>
## `lmx_cephes_atan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Value whose inverse tangent is returned in radians. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_atan ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_atan`](../math.lm2#L268):**

```lm2
math\cephes\atan(input_x)
```

**C implementation:** [atan.c:191 (atan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=en#line-191)

Source: [lmx_cephes.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-17) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_24adec162d878b0d"></a>
## `lmx_cephes_atan2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `y` | `double` | Vertical component used with x to determine the quadrant-aware angle. † |
| `x` | `double` | Horizontal component used with y to determine the quadrant-aware angle. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_atan2 ( double y , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_atan2`](../math.lm2#L557):**

```lm2
math\cephes\atan2(input_y input_x)
```

**C implementation:** [atan.c:250 (atan2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=en#line-250)

Source: [lmx_cephes.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-18) · [LMX adapter: math.lm2:550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-550) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_978f960de1e59f21"></a>
## `lmx_cephes_atanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value whose inverse hyperbolic tangent is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_atanh ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_atanh`](../math.lm2#L273):**

```lm2
math\cephes\atanh(input_x)
```

**C implementation:** [atanh.c:125 (atanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatanh.c&lang=en#line-125)

Source: [lmx_cephes.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-19) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_944098d887a1b712"></a>
## `lmx_cephes_bdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Success-count boundary of the binomial probability. † |
| `n` | `int` | Number of Bernoulli trials in the binomial distribution. † |
| `p` | `double` | Probability of success in each Bernoulli trial. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_bdtr ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_bdtr`](../math.lm2#L869):**

```lm2
math\cephes\bdtr(input_k input_n input_p)
```

**C implementation:** [bdtr.c:198 (bdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=en#line-198)

Source: [lmx_cephes.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-20) · [LMX adapter: math.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-binomial-inspection"></a>
**The probability of accepting a batch**

Inspect 10 independent items, each with defect probability 0.1. Accept the batch if at most one defect is found. The binomial cumulative function bdtr adds the probabilities of zero and one defects.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesBinomialInspection:
    return: int
    run:
        double: accepted := math\bdtr(1 10 0.1)
        double: rejected := math\bdtrc(1 10 0.1)
        Standard\assert(math\fabs(accepted - 0.7360989291) < 1e-12)
        Standard\assert(math\fabs(accepted + rejected - 1.0) < 1e-12)
        Standard\puts("accept = 0.7360989291; reject = 0.2639010709")
        return: 0
```

Acceptance probability is 0.7360989291 and rejection probability is 0.2639010709. Together they sum to one.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-binomial-inspection.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-binomial-inspection.lm3&lang=en&ref=main#line-1)


<a id="method-capi_cade60fb8ada0294"></a>
## `lmx_cephes_bdtrc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Success-count boundary of the binomial probability. † |
| `n` | `int` | Number of Bernoulli trials in the binomial distribution. † |
| `p` | `double` | Probability of success in each Bernoulli trial. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_bdtrc ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_bdtrc`](../math.lm2#L876):**

```lm2
math\cephes\bdtrc(input_k input_n input_p)
```

**C implementation:** [bdtr.c:160 (bdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=en#line-160)

Source: [lmx_cephes.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-21) · [LMX adapter: math.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b89a6ce7ab3a785c"></a>
## `lmx_cephes_bdtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Success-count boundary of the binomial probability. † |
| `n` | `int` | Number of Bernoulli trials in the binomial distribution. † |
| `y` | `double` | Target cumulative probability used to solve for the Bernoulli success probability. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_bdtri ( int k , int n , double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_bdtri`](../math.lm2#L910):**

```lm2
math\cephes\bdtri(input_k input_n input_y)
```

**C implementation:** [bdtr.c:230 (bdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=en#line-230)

Source: [lmx_cephes.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-22) · [LMX adapter: math.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-901) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3d4cb6851988156f"></a>
## `lmx_cephes_beta`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | One of the two shape arguments of the Euler beta function. † |
| `b` | `double` | One of the two shape arguments of the Euler beta function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_beta ( double a , double b )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_beta`](../math.lm2#L83):**

```lm2
math\cephes\beta(input_a input_b)
```

<a id="worked-capi_3d4cb6851988156f"></a>
**LMX example · `lmx_cephes_beta`**

With both parameters set to one, the beta integral has a constant integrand.

```lm2
UniformWeight:
    return: double
    run:
        double: first := 1.0
        double: second := 1.0
        return: math\cephes\beta(first second)
```

Integrating one from 0 to 1 gives 1.

**C implementation:** [beta.c:80 (beta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=en#line-80)

Source: [lmx_cephes.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-23) · [LMX adapter: math.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_97ca91320d4524d0"></a>
## `lmx_cephes_btdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Shape parameter of the beta distribution/incomplete beta integral. † |
| `b` | `double` | Shape parameter of the beta distribution/incomplete beta integral. † |
| `x` | `double` | Upper integration limit of the regularized incomplete beta integral. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_btdtr ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_btdtr`](../math.lm2#L120):**

```lm2
math\cephes\btdtr(input_a input_b input_x)
```

**C implementation:** [btdtr.c:59 (btdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbtdtr.c&lang=en#line-59)

Source: [lmx_cephes.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-24) · [LMX adapter: math.lm2:111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c97bb84f7b8a882e"></a>
## `lmx_cephes_cabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex value whose magnitude is computed from its real and imaginary components. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cabs ( lmx_cephes_complex * z )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cabs`](../math.lm2#L1006):**

```lm2
math\cephes\cabs(input_z)
```

<a id="worked-capi_c97bb84f7b8a882e"></a>
**LMX example · `lmx_cephes_cabs`**

Measure how far the result of `cabs` lies from `reference`.

```lm2
double: observed := math\cephes\cabs(z)
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [cmplx.c:276 (cabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-276)

Source: [lmx_cephes.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-25) · [LMX adapter: math.lm2:1001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1001) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4b1dc55e36f737b4"></a>
## `lmx_cephes_cacos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_cacos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cacos`](../math.lm2#L1016):**

```lm2
math\cephes\cacos(input_z input_w)
```

**C implementation:** [clog.c:642 (cacos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-642)

Source: [lmx_cephes.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-26) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_039f19eaace562ba"></a>
## `lmx_cephes_cacosh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_cacosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cacosh`](../math.lm2#L1022):**

```lm2
math\cephes\cacosh(input_z input_w)
```

**C implementation:** [clog.c:887 (cacosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-887)

Source: [lmx_cephes.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-27) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_1891ff982e551417"></a>
## `lmx_cephes_cadd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Right-hand complex operand in b + a. † |
| `b` | `@lmx_cephes_complex` | Left-hand complex operand in b + a. † |
| `c` | `@lmx_cephes_complex` | Destination complex value receiving b + a. † |

```c
extern void lmx_cephes_cadd ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cadd`](../math.lm2#L964):**

```lm2
math\cephes\cadd(input_a input_b input_c)
```

**C implementation:** [cmplx.c:109 (cadd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-109)

Source: [lmx_cephes.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-28) · [LMX adapter: math.lm2:956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a4023a9b571e4acf"></a>
## `lmx_cephes_casin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_casin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_casin`](../math.lm2#L1028):**

```lm2
math\cephes\casin(input_z input_w)
```

**C implementation:** [clog.c:524 (casin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-524)

Source: [lmx_cephes.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-29) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8db993ade65f90c8"></a>
## `lmx_cephes_casinh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_casinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_casinh`](../math.lm2#L1034):**

```lm2
math\cephes\casinh(input_z input_w)
```

**C implementation:** [clog.c:805 (casinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-805)

Source: [lmx_cephes.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-30) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_780145de0f7f77a2"></a>
## `lmx_cephes_catan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_catan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_catan`](../math.lm2#L1040):**

```lm2
math\cephes\catan(input_z input_w)
```

**C implementation:** [clog.c:697 (catan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-697)

Source: [lmx_cephes.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-31) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_9d6ff6c332ef7299"></a>
## `lmx_cephes_catanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_catanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_catanh`](../math.lm2#L1046):**

```lm2
math\cephes\catanh(input_z input_w)
```

**C implementation:** [clog.c:971 (catanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-971)

Source: [lmx_cephes.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-32) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_86d2aa733a3ead84"></a>
## `lmx_cephes_cbrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Radicand whose real cube root is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cbrt ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cbrt`](../math.lm2#L278):**

```lm2
math\cephes\cbrt(input_x)
```

<a id="worked-capi_86d2aa733a3ead84"></a>
**LMX example · `lmx_cephes_cbrt`**

A cube has a volume of 125 cm³.

```lm2
CubeEdge:
    return: double
    run:
        double: volume := 125.0
        return: math\cephes\cbrt(volume)
```

Each edge measures 5 cm.

**C implementation:** [cbrt.c:61 (cbrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcbrt.c&lang=en#line-61)

Source: [lmx_cephes.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-33) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: cbrt (related C operation)](https://devdocs.io/c/numeric/math/cbrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_9f23fa66d705619d"></a>
## `lmx_cephes_ccos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_ccos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_ccos`](../math.lm2#L1052):**

```lm2
math\cephes\ccos(input_z input_w)
```

**C implementation:** [clog.c:255 (ccos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-255)

Source: [lmx_cephes.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-34) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_f4edcf6aa4e1abbb"></a>
## `lmx_cephes_ccosh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_ccosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_ccosh`](../math.lm2#L1058):**

```lm2
math\cephes\ccosh(input_z input_w)
```

**C implementation:** [clog.c:847 (ccosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-847)

Source: [lmx_cephes.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-35) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_21d837b2e725e75e"></a>
## `lmx_cephes_ccot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_ccot ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_ccot`](../math.lm2#L1064):**

```lm2
math\cephes\ccot(input_z input_w)
```

**C implementation:** [clog.c:365 (ccot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-365)

Source: [lmx_cephes.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-36) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_849cbfc54ee1a1ad"></a>
## `lmx_cephes_cdiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Right-hand complex operand in b / a. † |
| `b` | `@lmx_cephes_complex` | Left-hand complex operand in b / a. † |
| `c` | `@lmx_cephes_complex` | Destination complex value receiving b / a. † |

```c
extern void lmx_cephes_cdiv ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cdiv`](../math.lm2#L971):**

```lm2
math\cephes\cdiv(input_a input_b input_c)
```

**C implementation:** [cmplx.c:147 (cdiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-147)

Source: [lmx_cephes.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-37) · [LMX adapter: math.lm2:956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_33f193c05b17ea37"></a>
## `lmx_cephes_ceil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value rounded upward to an integral floating-point value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_ceil ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_ceil`](../math.lm2#L283):**

```lm2
math\cephes\ceil(input_x)
```

**C implementation:** [floor.c:109 (ceil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-109)

Source: [lmx_cephes.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-38) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_64ce623adcbb719c"></a>
## `lmx_cephes_cexp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_cexp ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cexp`](../math.lm2#L1070):**

```lm2
math\cephes\cexp(input_z input_w)
```

**C implementation:** [clog.c:142 (cexp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-142)

Source: [lmx_cephes.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-39) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_66074631b0733a60"></a>
## `lmx_cephes_chbevl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Transformed series coordinate; Chebyshev polynomials are evaluated at x/2. † |
| `array` | `@double` | Chebyshev coefficients in reverse order, with the constant term last. † |
| `n` | `int` | Number of Chebyshev coefficients, not the polynomial degree. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_chbevl ( double x , double * array , int n )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_chbevl`](../math.lm2#L670):**

```lm2
math\cephes\chbevl(input_x input_array input_n)
```

**C implementation:** [chbevl.c:60 (chbevl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fchbevl.c&lang=en#line-60)

Source: [lmx_cephes.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-40) · [LMX adapter: math.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-661) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4b624741c193ecc4"></a>
## `lmx_cephes_chdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `df` | `double` | Degrees of freedom of the chi-square distribution. † |
| `x` | `double` | Chi-square statistic where the cumulative or complementary probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_chdtr ( double df , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_chdtr`](../math.lm2#L171):**

```lm2
math\cephes\chdtr(input_df input_x)
```

**C implementation:** [chdtr.c:173 (chdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=en#line-173)

Source: [lmx_cephes.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-41) · [LMX adapter: math.lm2:164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-164) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7bd4717bd33137aa"></a>
## `lmx_cephes_chdtrc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `df` | `double` | Degrees of freedom of the chi-square distribution. † |
| `x` | `double` | Chi-square statistic where the cumulative or complementary probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_chdtrc ( double df , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_chdtrc`](../math.lm2#L177):**

```lm2
math\cephes\chdtrc(input_df input_x)
```

**C implementation:** [chdtr.c:159 (chdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=en#line-159)

Source: [lmx_cephes.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-42) · [LMX adapter: math.lm2:164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-164) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_604d86165337f9ca"></a>
## `lmx_cephes_chdtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `df` | `double` | Degrees of freedom of the chi-square distribution. † |
| `y` | `double` | Target complementary chi-square probability for the inverse calculation. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_chdtri ( double df , double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_chdtri`](../math.lm2#L188):**

```lm2
math\cephes\chdtri(input_df input_y)
```

**C implementation:** [chdtr.c:187 (chdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=en#line-187)

Source: [lmx_cephes.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-43) · [LMX adapter: math.lm2:181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-181) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_1bd2a7b9cb6cd14d"></a>
## `lmx_cephes_clog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_clog ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_clog`](../math.lm2#L1076):**

```lm2
math\cephes\clog(input_z input_w)
```

**C implementation:** [clog.c:86 (clog)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-86)

Source: [lmx_cephes.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-44) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b0d7f99d1ecf9620"></a>
## `lmx_cephes_cmov`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Source complex-value storage copied by the legacy Cephes representation routine. † |
| `b` | `@` | Destination storage receiving the copied complex value. † |

```c
extern void lmx_cephes_cmov ( void * a , void * b )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cmov`](../math.lm2#L933):**

```lm2
math\cephes\cmov(input_a input_b)
```

**C implementation:** [cmplx.c:177 (cmov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-177)

Source: [lmx_cephes.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-45) · [LMX adapter: math.lm2:927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-927) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4a7215282768c204"></a>
## `lmx_cephes_cmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Right-hand complex operand in b * a. † |
| `b` | `@lmx_cephes_complex` | Left-hand complex operand in b * a. † |
| `c` | `@lmx_cephes_complex` | Destination complex value receiving b * a. † |

```c
extern void lmx_cephes_cmul ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cmul`](../math.lm2#L978):**

```lm2
math\cephes\cmul(input_a input_b input_c)
```

**C implementation:** [cmplx.c:132 (cmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-132)

Source: [lmx_cephes.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-46) · [LMX adapter: math.lm2:956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-145)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_38193f032414c977"></a>
## `lmx_cephes_cneg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Complex value whose real and imaginary parts are negated in place. † |

```c
extern void lmx_cephes_cneg ( lmx_cephes_complex * a )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cneg`](../math.lm2#L952):**

```lm2
math\cephes\cneg(input_a)
```

**C implementation:** [cmplx.c:192 (cneg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-192)

Source: [lmx_cephes.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-47) · [LMX adapter: math.lm2:948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-948) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_103ea02e017b27e8"></a>
## `lmx_cephes_cos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in radians whose cosine is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cos ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cos`](../math.lm2#L288):**

```lm2
math\cephes\cos(input_x)
```

**C implementation:** [sin.c:297 (cos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=en#line-297)

Source: [lmx_cephes.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-48) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3b1a44b875dcf302"></a>
## `lmx_cephes_cosdg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in degrees for this trigonometric function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cosdg ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cosdg`](../math.lm2#L293):**

```lm2
math\cephes\cosdg(input_x)
```

<a id="worked-capi_3b1a44b875dcf302"></a>
**LMX example · `lmx_cephes_cosdg`**

An 8 m cable makes an angle of 60° with the ground. Find its horizontal projection.

```lm2
GroundDistance:
    return: double
    run:
        double: degrees := 60.0
        return: math\cephes\cosdg(degrees) * 8.0
```

The projection is 4 m.

**C implementation:** [sindg.c:251 (cosdg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=en#line-251)

Source: [lmx_cephes.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-49) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_762e6f1f1531a4a1"></a>
## `lmx_cephes_cosh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real operand of the hyperbolic cosine. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cosh ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cosh`](../math.lm2#L298):**

```lm2
math\cephes\cosh(input_x)
```

**C implementation:** [cosh.c:58 (cosh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcosh.c&lang=en#line-58)

Source: [lmx_cephes.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-50) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_800edf20ab65f556"></a>
## `lmx_cephes_cosm1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in radians for computing cos(x) - 1 accurately near zero. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cosm1 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cosm1`](../math.lm2#L303):**

```lm2
math\cephes\cosm1(input_x)
```

**C implementation:** [unity.c:128 (cosm1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=en#line-128)

Source: [lmx_cephes.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-51) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_20613088699937fa"></a>
## `lmx_cephes_cot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in radians whose cotangent is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cot ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cot`](../math.lm2#L308):**

```lm2
math\cephes\cot(input_x)
```

**C implementation:** [tan.c:219 (cot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=en#line-219)

Source: [lmx_cephes.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-52) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ac1e6f999e920703"></a>
## `lmx_cephes_cotdg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in degrees for this trigonometric function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_cotdg ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_cotdg`](../math.lm2#L313):**

```lm2
math\cephes\cotdg(input_x)
```

**C implementation:** [tandg.c:171 (cotdg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=en#line-171)

Source: [lmx_cephes.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-53) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2cdb10261f5d1854"></a>
## `lmx_cephes_cpow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Complex base raised to exponent z. † |
| `z` | `@lmx_cephes_complex` | Complex exponent applied to base a. † |
| `w` | `@lmx_cephes_complex` | Destination receiving the complex power a raised to z. † |

```c
extern void lmx_cephes_cpow ( lmx_cephes_complex * a , lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_cpow`](../math.lm2#L997):**

```lm2
math\cephes\cpow(input_a input_z input_w)
```

**C implementation:** [clog.c:1018 (cpow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-1018)

Source: [lmx_cephes.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-54) · [LMX adapter: math.lm2:989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-989) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_27e9f2e9c2935760"></a>
## `lmx_cephes_csin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_csin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_csin`](../math.lm2#L1082):**

```lm2
math\cephes\csin(input_z input_w)
```

**C implementation:** [clog.c:187 (csin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-187)

Source: [lmx_cephes.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-55) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_87b33880182eb270"></a>
## `lmx_cephes_csinh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_csinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_csinh`](../math.lm2#L1088):**

```lm2
math\cephes\csinh(input_z input_w)
```

**C implementation:** [clog.c:765 (csinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-765)

Source: [lmx_cephes.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-56) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fa5883bd46bf232c"></a>
## `lmx_cephes_csqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_csqrt ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_csqrt`](../math.lm2#L1094):**

```lm2
math\cephes\csqrt(input_z input_w)
```

**C implementation:** [cmplx.c:390 (csqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-390)

Source: [lmx_cephes.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-57) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_476aee6ffab92ca6"></a>
## `lmx_cephes_csub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@lmx_cephes_complex` | Right-hand complex operand in b - a. † |
| `b` | `@lmx_cephes_complex` | Left-hand complex operand in b - a. † |
| `c` | `@lmx_cephes_complex` | Destination complex value receiving b - a. † |

```c
extern void lmx_cephes_csub ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_csub`](../math.lm2#L985):**

```lm2
math\cephes\csub(input_a input_b input_c)
```

**C implementation:** [cmplx.c:121 (csub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-121)

Source: [lmx_cephes.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-58) · [LMX adapter: math.lm2:956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127) · [cmplx.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-121)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a0e696bf7526bb41"></a>
## `lmx_cephes_ctan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_ctan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_ctan`](../math.lm2#L1100):**

```lm2
math\cephes\ctan(input_z input_w)
```

**C implementation:** [clog.c:304 (ctan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-304)

Source: [lmx_cephes.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-59) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_d851703cf6a9eb23"></a>
## `lmx_cephes_ctanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `@lmx_cephes_complex` | Complex input to the selected analytic mathematical function. † |
| `w` | `@lmx_cephes_complex` | Destination complex value for the evaluated analytic function. † |

```c
extern void lmx_cephes_ctanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape [`lmx_cephes_ctanh`](../math.lm2#L1106):**

```lm2
math\cephes\ctanh(input_z input_w)
```

**C implementation:** [clog.c:929 (ctanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=en#line-929)

Source: [lmx_cephes.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-60) · [LMX adapter: math.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_abc34594e0e81356"></a>
## `lmx_cephes_drand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@double` | Destination receiving the pseudorandom sample in the interval [1,2). † |

**LMX result type:** `int`.

```c
extern int lmx_cephes_drand ( double * a )
```

**Native result:** `int`.

**Call shape [`lmx_cephes_drand`](../math.lm2#L943):**

```lm2
math\cephes\drand(input_a)
```

**C implementation:** [drand.c:106 (drand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fdrand.c&lang=en#line-106)

Source: [lmx_cephes.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-61) · [LMX adapter: math.lm2:938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-938) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_24f08cafb8396540"></a>
## `lmx_cephes_erf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Upper integration limit of the Gaussian error function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_erf ( double x )
```

**Native result:** `double`.

**LMX example:**

```lm2
math\cephes\erf(0.0)
```

Expected result — `0.0`.

**Call shape [`lmx_cephes_erf`](../math.lm2#L318):**

```lm2
math\cephes\erf(input_x)
```

**C implementation:** [ndtr.c:513 (erf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=en#line-513)

Source: [lmx_cephes.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-62) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2244a9b566f386bc"></a>
## `lmx_cephes_erfc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Evaluation point of the complementary Gaussian error function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_erfc ( double a )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_erfc`](../math.lm2#L30):**

```lm2
math\cephes\erfc(input_a)
```

**C implementation:** [ndtr.c:435 (erfc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=en#line-435)

Source: [lmx_cephes.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-63) · [LMX adapter: math.lm2:25](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3a27dd670e4aa6a9"></a>
## `lmx_cephes_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Exponent in e raised to this value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_exp ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_exp`](../math.lm2#L323):**

```lm2
math\cephes\exp(input_x)
```

**C implementation:** [exp.c:154 (exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp.c&lang=en#line-154)

Source: [lmx_cephes.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-64) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_97202826a3bde671"></a>
## `lmx_cephes_exp10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Exponent in ten raised to this value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_exp10 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_exp10`](../math.lm2#L328):**

```lm2
math\cephes\exp10(input_x)
```

<a id="worked-capi_97202826a3bde671"></a>
**LMX example · `lmx_cephes_exp10`**

The prefix kilo means ten to the third power.

```lm2
KilometreInMetres:
    return: double
    run:
        double: exponent := 3.0
        return: math\cephes\exp10(exponent)
```

A kilometre contains 1,000 metres.

**C implementation:** [exp10.c:173 (exp10)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp10.c&lang=en#line-173)

Source: [lmx_cephes.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-65) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c88e9af4ff5e26f6"></a>
## `lmx_cephes_exp2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Exponent in two raised to this value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_exp2 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_exp2`](../math.lm2#L333):**

```lm2
math\cephes\exp2(input_x)
```

<a id="worked-capi_c88e9af4ff5e26f6"></a>
**LMX example · `lmx_cephes_exp2`**

A colour code occupies eight bits. How many colours can it represent?

```lm2
ColorCount:
    return: double
    run:
        double: bits := 8.0
        return: math\cephes\exp2(bits)
```

Eight binary digits give 256 distinct codes.

**C implementation:** [exp2.c:137 (exp2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp2.c&lang=en#line-137)

Source: [lmx_cephes.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-66) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_967acf6696dc27a8"></a>
## `lmx_cephes_expm1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Exponent for computing exp(x) - 1 accurately near zero. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_expm1 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_expm1`](../math.lm2#L338):**

```lm2
math\cephes\expm1(input_x)
```

**C implementation:** [unity.c:89 (expm1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=en#line-89)

Source: [lmx_cephes.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-67) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_0bbde0c5eb7d50c6"></a>
## `lmx_cephes_expx2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value squared before forming exp(sign*x*x). † |
| `sign` | `int` | Selects exp(-x*x) when negative and exp(x*x) otherwise. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_expx2 ( double x , int sign )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_expx2`](../math.lm2#L656):**

```lm2
math\cephes\expx2(input_x input_sign)
```

**C implementation:** [expx2.c:61 (expx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fexpx2.c&lang=en#line-61)

Source: [lmx_cephes.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-68) · [LMX adapter: math.lm2:649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-649) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2603c5b1ed9f2fc2"></a>
## `lmx_cephes_fabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value whose absolute magnitude is returned. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_fabs ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_fabs`](../math.lm2#L343):**

```lm2
math\cephes\fabs(input_x)
```

**C implementation:** [fabs.c:32 (fabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffabs.c&lang=en#line-32)

Source: [lmx_cephes.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-69) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: fabs (related C operation)](https://devdocs.io/c/numeric/math/fabs) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c453e31f54c0feda"></a>
## `lmx_cephes_fdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ia` | `int` | Numerator degrees of freedom of the F distribution. † |
| `ib` | `int` | Denominator degrees of freedom of the F distribution. † |
| `x` | `double` | F statistic at which the cumulative or complementary probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_fdtr ( int ia , int ib , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_fdtr`](../math.lm2#L836):**

```lm2
math\cephes\fdtr(input_ia input_ib input_x)
```

**C implementation:** [fdtr.c:190 (fdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=en#line-190)

Source: [lmx_cephes.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-70) · [LMX adapter: math.lm2:827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-827) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_996fbef5919c8956"></a>
## `lmx_cephes_fdtrc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ia` | `int` | Numerator degrees of freedom of the F distribution. † |
| `ib` | `int` | Denominator degrees of freedom of the F distribution. † |
| `x` | `double` | F statistic at which the cumulative or complementary probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_fdtrc ( int ia , int ib , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_fdtrc`](../math.lm2#L843):**

```lm2
math\cephes\fdtrc(input_ia input_ib input_x)
```

**C implementation:** [fdtr.c:171 (fdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=en#line-171)

Source: [lmx_cephes.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-71) · [LMX adapter: math.lm2:827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-827) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_dcae7805832092b5"></a>
## `lmx_cephes_fdtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ia` | `int` | Numerator degrees of freedom of the F distribution. † |
| `ib` | `int` | Denominator degrees of freedom of the F distribution. † |
| `y` | `double` | Target complementary F-distribution probability for the inverse calculation. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_fdtri ( int ia , int ib , double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_fdtri`](../math.lm2#L856):**

```lm2
math\cephes\fdtri(input_ia input_ib input_y)
```

**C implementation:** [fdtr.c:209 (fdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=en#line-209)

Source: [lmx_cephes.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-72) · [LMX adapter: math.lm2:847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-847) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4865d2fab3cdfd57"></a>
## `lmx_cephes_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value rounded downward to an integral floating-point value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_floor ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_floor`](../math.lm2#L348):**

```lm2
math\cephes\floor(input_x)
```

**C implementation:** [floor.c:166 (floor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-166)

Source: [lmx_cephes.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-73) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_0fe0ddce9b8a55e6"></a>
## `lmx_cephes_frexp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Floating-point value to decompose into a binary exponent and fraction, or to scale by a power of two. † |
| `pw2` | `@int` | Destination for the extracted binary exponent. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_frexp ( double x , int * pw2 )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_frexp`](../math.lm2#L721):**

```lm2
math\cephes\frexp(input_x input_pw2)
```

**C implementation:** [floor.c:252 (frexp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-252)

Source: [lmx_cephes.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-74) · [LMX adapter: math.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-713) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_6bf54a6c5d8fab87"></a>
## `lmx_cephes_gamma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation point of the Euler gamma function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_gamma ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_gamma`](../math.lm2#L353):**

```lm2
math\cephes\gamma(input_x)
```

<a id="worked-capi_6bf54a6c5d8fab87"></a>
**LMX example · `lmx_cephes_gamma`**

How many ways can five distinct books be arranged? Use Γ(6) = 5!.

```lm2
Permutations:
    return: double
    run:
        double: argument := 6.0
        return: math\cephes\gamma(argument)
```

There are 120 arrangements.

**C implementation:** [gamma.c:324 (gamma)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=en#line-324)

Source: [lmx_cephes.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-75) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-gamma-factorial"></a>
**Counting permutations with the gamma function**

Five distinct tasks can be ordered in 5! ways. For a positive integer n, the gamma function satisfies Γ(n+1)=n!, so evaluate Γ(6). Also check Γ(1/2), which equals √π.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesGammaFactorial:
    return: int
    run:
        double: orders := math\gamma(6.0)
        double: half := math\gamma(0.5)
        Standard\assert(orders = 120.0)
        Standard\assert(math\fabs(half - math\sqrt(3.14159265358979323846)) < 1e-12)
        Standard\puts("permutations of five tasks = 120")
        return: 0
```

There are 120 possible orders. The half-integer check illustrates how the gamma function extends factorials beyond integer arguments.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.lm3&lang=en&ref=main#line-1)


<a id="method-capi_41ebe945bc9f9968"></a>
## `lmx_cephes_gdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Gamma-distribution rate parameter, the multiplier of x in igam(b,a*x). † |
| `b` | `double` | Gamma-distribution shape parameter. † |
| `x` | `double` | Nonnegative boundary at which the cumulative or complementary gamma probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_gdtr ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_gdtr`](../math.lm2#L127):**

```lm2
math\cephes\gdtr(input_a input_b input_x)
```

**C implementation:** [gdtr.c:106 (gdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=en#line-106)

Source: [lmx_cephes.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-76) · [LMX adapter: math.lm2:111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_566a23eb87d7595d"></a>
## `lmx_cephes_gdtrc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Gamma-distribution rate parameter, the multiplier of x in igam(b,a*x). † |
| `b` | `double` | Gamma-distribution shape parameter. † |
| `x` | `double` | Nonnegative boundary at which the cumulative or complementary gamma probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_gdtrc ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_gdtrc`](../math.lm2#L134):**

```lm2
math\cephes\gdtrc(input_a input_b input_x)
```

**C implementation:** [gdtr.c:120 (gdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=en#line-120)

Source: [lmx_cephes.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-77) · [LMX adapter: math.lm2:111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c15fae9fbbe95bd2"></a>
## `lmx_cephes_hyp2f0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `b` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `x` | `double` | Evaluation coordinate of the hypergeometric series. † |
| `type` | `int` | Converging-factor selector for the asymptotic series; cases 1 and 2 use different correction formulas. † |
| `err` | `@double` | Output estimate of numerical error accumulated while evaluating the series. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_hyp2f0 ( double a , double b , double x , int type , double * err )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_hyp2f0`](../math.lm2#L621):**

```lm2
math\cephes\hyp2f0(input_a input_b input_x input_type input_err)
```

**C implementation:** [hyperg.c:288 (hyp2f0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=en#line-288)

Source: [lmx_cephes.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-78) · [LMX adapter: math.lm2:605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-605) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_50287f84c7eb321c"></a>
## `lmx_cephes_hyp2f1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `b` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `c` | `double` | Lower hypergeometric parameter, contributing a rising-factorial factor in the denominator of the series terms. † |
| `x` | `double` | Evaluation coordinate of the hypergeometric series. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_hyp2f1 ( double a , double b , double c , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_hyp2f1`](../math.lm2#L107):**

```lm2
math\cephes\hyp2f1(input_a input_b input_c input_x)
```

**C implementation:** [hyp2f1.c:111 (hyp2f1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyp2f1.c&lang=en#line-111)

Source: [lmx_cephes.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-79) · [LMX adapter: math.lm2:93](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-93) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2ab82dd99bb7d232"></a>
## `lmx_cephes_hyperg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `b` | `double` | Lower hypergeometric parameter, contributing a rising-factorial factor in the denominator of the series terms. † |
| `x` | `double` | Evaluation coordinate of the hypergeometric series. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_hyperg ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_hyperg`](../math.lm2#L143):**

```lm2
math\cephes\hyperg(input_a input_b input_x)
```

**C implementation:** [hyperg.c:87 (hyperg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=en#line-87)

Source: [lmx_cephes.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-80) · [LMX adapter: math.lm2:111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_20a89ab2d387434d"></a>
## `lmx_cephes_hypot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | One of the two orthogonal components in sqrt(x*x + y*y). † |
| `y` | `double` | One of the two orthogonal components in sqrt(x*x + y*y). † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_hypot ( double x , double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_hypot`](../math.lm2#L522):**

```lm2
math\cephes\hypot(input_x input_y)
```

<a id="worked-capi_20a89ab2d387434d"></a>
**LMX example · `lmx_cephes_hypot`**

Find the diagonal of a 12 cm by 5 cm screen.

```lm2
ScreenDiagonal:
    return: double
    run:
        double: width := 12.0
        double: height := 5.0
        return: math\cephes\hypot(width height)
```

The diagonal measures 13 cm.

**C implementation:** [cmplx.c:453 (hypot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=en#line-453)

Source: [lmx_cephes.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-81) · [LMX adapter: math.lm2:515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-515) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7b69cf027ab912fc"></a>
## `lmx_cephes_i0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_i0 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_i0`](../math.lm2#L358):**

```lm2
math\cephes\i0(input_x)
```

**C implementation:** [i0.c:362 (i0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=en#line-362)

Source: [lmx_cephes.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-82) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_59ef14d2fa826279"></a>
## `lmx_cephes_i0e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_i0e ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_i0e`](../math.lm2#L363):**

```lm2
math\cephes\i0e(input_x)
```

**C implementation:** [i0.c:382 (i0e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=en#line-382)

Source: [lmx_cephes.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-83) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b394033154b56874"></a>
## `lmx_cephes_i1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_i1 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_i1`](../math.lm2#L368):**

```lm2
math\cephes\i1(input_x)
```

**C implementation:** [i1.c:362 (i1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=en#line-362)

Source: [lmx_cephes.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-84) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_f40f329e00ddff66"></a>
## `lmx_cephes_i1e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_i1e ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_i1e`](../math.lm2#L373):**

```lm2
math\cephes\i1e(input_x)
```

**C implementation:** [i1.c:384 (i1e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=en#line-384)

Source: [lmx_cephes.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-85) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ed9f71827176b4eb"></a>
## `lmx_cephes_igam`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Shape argument of the regularized incomplete gamma integral. † |
| `x` | `double` | Boundary of the incomplete gamma integral: upper for igam and lower for igamc. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_igam ( double a , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_igam`](../math.lm2#L154):**

```lm2
math\cephes\igam(input_a input_x)
```

**C implementation:** [igam.c:176 (igam)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=en#line-176)

Source: [lmx_cephes.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-86) · [LMX adapter: math.lm2:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-147) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ff5664c65ac90418"></a>
## `lmx_cephes_igamc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Shape argument of the regularized incomplete gamma integral. † |
| `x` | `double` | Boundary of the incomplete gamma integral: upper for igam and lower for igamc. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_igamc ( double a , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_igamc`](../math.lm2#L160):**

```lm2
math\cephes\igamc(input_a input_x)
```

**C implementation:** [igam.c:101 (igamc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=en#line-101)

Source: [lmx_cephes.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-87) · [LMX adapter: math.lm2:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-147) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_30214e8682b4a6d1"></a>
## `lmx_cephes_igami`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Shape argument of the regularized incomplete gamma integral. † |
| `y0` | `double` | Target complemented gamma probability used to solve for the integration boundary. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_igami ( double a , double y0 )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_igami`](../math.lm2#L46):**

```lm2
math\cephes\igami(input_a input_y0)
```

**C implementation:** [igami.c:66 (igami)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figami.c&lang=en#line-66)

Source: [lmx_cephes.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-88) · [LMX adapter: math.lm2:39](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_be93f7badc87f7dd"></a>
## `lmx_cephes_incbet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aa` | `double` | Shape parameter of the beta distribution/incomplete beta integral. † |
| `bb` | `double` | Shape parameter of the beta distribution/incomplete beta integral. † |
| `xx` | `double` | Upper integration limit of the regularized incomplete beta integral. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_incbet ( double aa , double bb , double xx )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_incbet`](../math.lm2#L59):**

```lm2
math\cephes\incbet(input_aa input_bb input_xx)
```

**C implementation:** [incbet.c:90 (incbet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbet.c&lang=en#line-90)

Source: [lmx_cephes.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-89) · [LMX adapter: math.lm2:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-50) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_58112c544d8114ce"></a>
## `lmx_cephes_incbi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aa` | `double` | Shape parameter of the beta distribution/incomplete beta integral. † |
| `bb` | `double` | Shape parameter of the beta distribution/incomplete beta integral. † |
| `yy0` | `double` | Target cumulative beta probability whose integration limit is sought. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_incbi ( double aa , double bb , double yy0 )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_incbi`](../math.lm2#L72):**

```lm2
math\cephes\incbi(input_aa input_bb input_yy0)
```

**C implementation:** [incbi.c:62 (incbi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbi.c&lang=en#line-62)

Source: [lmx_cephes.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-90) · [LMX adapter: math.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-63) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_df723c3806466f09"></a>
## `lmx_cephes_isfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Floating-point value tested for a finite representation. † |

**LMX result type:** `int`.

```c
extern int lmx_cephes_isfinite ( double x )
```

**Native result:** `int`.

**Call shape [`lmx_cephes_isfinite`](../math.lm2#L492):**

```lm2
math\cephes\isfinite(input_x)
```

<a id="worked-capi_df723c3806466f09"></a>
**LMX example · `lmx_cephes_isfinite`**

Check a sensor reading of 23.5 before taking an average.

```lm2
ValidReading:
    return: int
    run:
        double: reading := 23.5
        return: math\cephes\isfinite(reading)
```

A nonzero result says the reading is finite.

**C implementation:** [isnan.c:188 (isfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=en#line-188)

Source: [lmx_cephes.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-91) · [LMX adapter: math.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fb1d2f31c3d08586"></a>
## `lmx_cephes_isnan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Floating-point value tested for a NaN representation. † |

**LMX result type:** `int`.

```c
extern int lmx_cephes_isnan ( double x )
```

**Native result:** `int`.

**Call shape [`lmx_cephes_isnan`](../math.lm2#L497):**

```lm2
math\cephes\isnan(input_x)
```

**C implementation:** [isnan.c:119 (isnan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=en#line-119)

Source: [lmx_cephes.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-92) · [LMX adapter: math.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_4c2d3f6dc47dd96f"></a>
## `lmx_cephes_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `double` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_iv ( double v , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_iv`](../math.lm2#L232):**

```lm2
math\cephes\iv(input_v input_x)
```

**C implementation:** [iv.c:68 (iv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fiv.c&lang=en#line-68)

Source: [lmx_cephes.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-93) · [LMX adapter: math.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_616cc384f435c862"></a>
## `lmx_cephes_j0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_j0 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_j0`](../math.lm2#L378):**

```lm2
math\cephes\j0(input_x)
```

**C implementation:** [j0.c:475 (j0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=en#line-475)

Source: [lmx_cephes.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-94) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-bessel-radial-node"></a>
**The first node of a radial profile**

A circular membrane has a radial profile described by the Bessel function J₀. Its normalized amplitude is one at the center. Check the first node at dimensionless radius 2.4048255577 and the sign on either side.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesBesselRadialNode:
    return: int
    run:
        double: node := 2.4048255576957728
        Standard\assert(math\j0(0.0) = 1.0)
        Standard\assert(math\fabs(math\j0(node)) < 1e-12)
        Standard\assert(math\j0(2.0) > 0.0)
        Standard\assert(math\j0(3.0) < 0.0)
        Standard\puts("first radial node = 2.4048255577")
        return: 0
```

J₀(0)=1, the node value is nearly zero, and the sign changes from positive to negative between radii 2 and 3. This separates the central region from the next ring.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.lm3&lang=en&ref=main#line-1)


<a id="method-capi_fde57f70be327a65"></a>
## `lmx_cephes_j1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_j1 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_j1`](../math.lm2#L383):**

```lm2
math\cephes\j1(input_x)
```

**C implementation:** [j1.c:461 (j1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=en#line-461)

Source: [lmx_cephes.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-95) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_017328047092df67"></a>
## `lmx_cephes_jn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_jn ( int n , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_jn`](../math.lm2#L816):**

```lm2
math\cephes\jn(input_n input_x)
```

**C implementation:** [jn.c:58 (jn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjn.c&lang=en#line-58)

Source: [lmx_cephes.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-96) · [LMX adapter: math.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-809) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fbe34eb57b8fec77"></a>
## `lmx_cephes_jv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `double` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_jv ( double n , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_jv`](../math.lm2#L212):**

```lm2
math\cephes\jv(input_n input_x)
```

**C implementation:** [jv.c:92 (jv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjv.c&lang=en#line-92)

Source: [lmx_cephes.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-97) · [LMX adapter: math.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-205) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8a8f219dc59e0f23"></a>
## `lmx_cephes_k0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_k0 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_k0`](../math.lm2#L388):**

```lm2
math\cephes\k0(input_x)
```

**C implementation:** [k0.c:288 (k0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=en#line-288)

Source: [lmx_cephes.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-98) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7783b2f99901ada6"></a>
## `lmx_cephes_k0e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_k0e ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_k0e`](../math.lm2#L393):**

```lm2
math\cephes\k0e(input_x)
```

**C implementation:** [k0.c:313 (k0e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=en#line-313)

Source: [lmx_cephes.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-99) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_082329147ff27dab"></a>
## `lmx_cephes_k1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_k1 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_k1`](../math.lm2#L398):**

```lm2
math\cephes\k1(input_x)
```

**C implementation:** [k1.c:291 (k1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=en#line-291)

Source: [lmx_cephes.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-100) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_fe3606bfbf803200"></a>
## `lmx_cephes_k1e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_k1e ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_k1e`](../math.lm2#L403):**

```lm2
math\cephes\k1e(input_x)
```

**C implementation:** [k1.c:316 (k1e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=en#line-316)

Source: [lmx_cephes.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-101) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_1f8627eb51453e62"></a>
## `lmx_cephes_kn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nn` | `int` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_kn ( int nn , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_kn`](../math.lm2#L794):**

```lm2
math\cephes\kn(input_nn input_x)
```

**C implementation:** [kn.c:94 (kn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fkn.c&lang=en#line-94)

Source: [lmx_cephes.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-102) · [LMX adapter: math.lm2:787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-787) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8d0c572c6f8a0a5f"></a>
## `lmx_cephes_kolmogi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double` | Tail probability whose Smirnov or limiting Kolmogorov deviation is sought. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_kolmogi ( double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_kolmogi`](../math.lm2#L221):**

```lm2
math\cephes\kolmogi(input_p)
```

**C implementation:** [kolmogorov.c:160 (kolmogi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-160)

Source: [lmx_cephes.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-103) · [LMX adapter: math.lm2:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-216) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_352d21b2df962a7b"></a>
## `lmx_cephes_kolmogorov`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `y` | `double` | Scaled empirical-distribution deviation in the limiting Kolmogorov tail probability. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_kolmogorov ( double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_kolmogorov`](../math.lm2#L537):**

```lm2
math\cephes\kolmogorov(input_y)
```

**C implementation:** [kolmogorov.c:93 (kolmogorov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-93)

Source: [lmx_cephes.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-104) · [LMX adapter: math.lm2:532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-532) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_c9fb036b4deff8fa"></a>
## `lmx_cephes_lbeta`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | One of the two shape arguments of the Euler beta function. † |
| `b` | `double` | One of the two shape arguments of the Euler beta function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_lbeta ( double a , double b )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_lbeta`](../math.lm2#L89):**

```lm2
math\cephes\lbeta(input_a input_b)
```

**C implementation:** [beta.c:140 (lbeta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=en#line-140)

Source: [lmx_cephes.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-105) · [LMX adapter: math.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_5a478906bb005183"></a>
## `lmx_cephes_ldexp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Floating-point value to decompose into a binary exponent and fraction, or to scale by a power of two. † |
| `pw2` | `int` | Integer binary exponent used to multiply x by 2 raised to this value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_ldexp ( double x , int pw2 )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_ldexp`](../math.lm2#L645):**

```lm2
math\cephes\ldexp(input_x input_pw2)
```

<a id="worked-capi_5a478906bb005183"></a>
**LMX example · `lmx_cephes_ldexp`**

Scale 0.75 by a factor of 16 using a binary exponent of 4.

```lm2
EnlargeFraction:
    return: double
    run:
        double: fraction := 0.75
        int: shift := 4
        return: math\cephes\ldexp(fraction shift)
```

The result is 12.

**C implementation:** [floor.c:359 (ldexp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=en#line-359)

Source: [lmx_cephes.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-106) · [LMX adapter: math.lm2:637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-637) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_80a79e8e9c782b07"></a>
## `lmx_cephes_lgam`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation point for the logarithm of the absolute gamma function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_lgam ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_lgam`](../math.lm2#L408):**

```lm2
math\cephes\lgam(input_x)
```

**C implementation:** [gamma.c:577 (lgam)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=en#line-577)

Source: [lmx_cephes.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-107) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b3a357fa97b30a34"></a>
## `lmx_cephes_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Positive value whose natural logarithm is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_log ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_log`](../math.lm2#L413):**

```lm2
math\cephes\log(input_x)
```

**C implementation:** [log.c:209 (log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog.c&lang=en#line-209)

Source: [lmx_cephes.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-108) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_edf5bff2e4c2e8d0"></a>
## `lmx_cephes_log10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Positive value whose base-ten logarithm is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_log10 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_log10`](../math.lm2#L418):**

```lm2
math\cephes\log10(input_x)
```

<a id="worked-capi_edf5bff2e4c2e8d0"></a>
**LMX example · `lmx_cephes_log10`**

Two scales differ by a factor of 10,000.

```lm2
ScaleOrders:
    return: double
    run:
        double: ratio := 10000.0
        return: math\cephes\log10(ratio)
```

The scales are four orders of magnitude apart.

**C implementation:** [log10.c:157 (log10)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog10.c&lang=en#line-157)

Source: [lmx_cephes.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-109) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ac06760dd65e0edb"></a>
## `lmx_cephes_log1p`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Increment added to one before taking the natural logarithm. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_log1p ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_log1p`](../math.lm2#L423):**

```lm2
math\cephes\log1p(input_x)
```

**C implementation:** [unity.c:56 (log1p)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=en#line-56)

Source: [lmx_cephes.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-110) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-small-relative-change"></a>
**A small relative change without cancellation**

A quantity changes by a relative amount of 10⁻¹². Convert the change to a logarithmic scale with log1p, then recover it with expm1. These functions evaluate log(1+x) and exp(x)−1 directly, avoiding subtraction of nearly equal numbers.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesSmallRelativeChange:
    return: int
    run:
        double: relativeChange := 1e-12
        double: logarithmicChange := math\log1p(relativeChange)
        double: recovered := math\expm1(logarithmicChange)
        Standard\assert(logarithmicChange > 0.0)
        Standard\assert(math\fabs(recovered - relativeChange) < 1e-27)
        Standard\puts("relative change recovered = 1e-12")
        return: 0
```

The round trip preserves the relative change to an absolute error below 10⁻²⁷. This is useful when accumulating very small changes.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-small-relative-change.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-small-relative-change.lm3&lang=en&ref=main#line-1)


<a id="method-capi_8e816e1b7f7cfe00"></a>
## `lmx_cephes_log2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Positive value whose base-two logarithm is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_log2 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_log2`](../math.lm2#L428):**

```lm2
math\cephes\log2(input_x)
```

<a id="worked-capi_8e816e1b7f7cfe00"></a>
**LMX example · `lmx_cephes_log2`**

Encode a choice among 32 options.

```lm2
ChoiceBits:
    return: double
    run:
        double: choices := 32.0
        return: math\cephes\log2(choices)
```

Five bits suffice because 2⁵ = 32.

**C implementation:** [log2.c:218 (log2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog2.c&lang=en#line-218)

Source: [lmx_cephes.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-111) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_2a187df77e099022"></a>
## `lmx_cephes_mtherr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `@char` | Name of the mathematical routine reporting the error. † |
| `code` | `int` | Cephes mathematical error code such as domain, singularity or overflow. † |

**LMX result type:** `int`.

```c
extern int lmx_cephes_mtherr ( char * name , int code )
```

**Native result:** `int`.

**Call shape [`lmx_cephes_mtherr`](../math.lm2#L922):**

```lm2
math\cephes\mtherr(input_name input_code)
```

<a id="worked-capi_2a187df77e099022"></a>
**LMX example · `lmx_cephes_mtherr`**

Compare the result of `mtherr` with a reference value `expected` of the same type.

```lm2
int: observed := math\cephes\mtherr(name code)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [mtherr.c:77 (mtherr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fmtherr.c&lang=en#line-77)

Source: [lmx_cephes.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-112) · [LMX adapter: math.lm2:915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-915) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ea507ad91d925964"></a>
## `lmx_cephes_nbdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Failure-count boundary of the negative-binomial probability. † |
| `n` | `int` | Required number of successes in the negative-binomial distribution. † |
| `p` | `double` | Probability of success in each Bernoulli trial. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_nbdtr ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_nbdtr`](../math.lm2#L883):**

```lm2
math\cephes\nbdtr(input_k input_n input_p)
```

**C implementation:** [nbdtr.c:147 (nbdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=en#line-147)

Source: [lmx_cephes.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-113) · [LMX adapter: math.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7807d590b7e6205e"></a>
## `lmx_cephes_nbdtrc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Failure-count boundary of the negative-binomial probability. † |
| `n` | `int` | Required number of successes in the negative-binomial distribution. † |
| `p` | `double` | Probability of success in each Bernoulli trial. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_nbdtrc ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_nbdtrc`](../math.lm2#L890):**

```lm2
math\cephes\nbdtrc(input_k input_n input_p)
```

**C implementation:** [nbdtr.c:125 (nbdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=en#line-125)

Source: [lmx_cephes.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-114) · [LMX adapter: math.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b073c73baa3ee385"></a>
## `lmx_cephes_nbdtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Failure-count boundary of the negative-binomial probability. † |
| `n` | `int` | Required number of successes in the negative-binomial distribution. † |
| `p` | `double` | Target cumulative probability used to solve for the Bernoulli success probability. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_nbdtri ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_nbdtri`](../math.lm2#L897):**

```lm2
math\cephes\nbdtri(input_k input_n input_p)
```

**C implementation:** [nbdtr.c:168 (nbdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=en#line-168)

Source: [lmx_cephes.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-115) · [LMX adapter: math.lm2:860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b6c2d7ef91645c69"></a>
## `lmx_cephes_ndtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Standard-normal coordinate whose cumulative probability is returned. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_ndtr ( double a )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_ndtr`](../math.lm2#L35):**

```lm2
math\cephes\ndtr(input_a)
```

<a id="worked-capi_b6c2d7ef91645c69"></a>
**LMX example · `lmx_cephes_ndtr`**

What is the probability that a normally distributed value lies below its mean?

```lm2
BelowAverage:
    return: double
    run:
        double: deviations := 0.0
        return: math\cephes\ndtr(deviations)
```

By symmetry the probability is 0.5.

**C implementation:** [ndtr.c:404 (ndtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=en#line-404)

Source: [lmx_cephes.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-116) · [LMX adapter: math.lm2:25](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-normal-tolerance"></a>
**Measurements within tolerance**

Measurement error is normally distributed with mean 0 and standard deviation 0.5 mm. Find the proportion within ±1 mm by standardizing both limits and subtracting their cumulative probabilities.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesNormalTolerance:
    return: int
    run:
        double: sigma := 0.5
        double: probability := math\ndtr(1.0 / sigma) - math\ndtr(-1.0 / sigma)
        Standard\assert(math\fabs(probability - 0.9544997361036416) < 1e-12)
        Standard\puts("within tolerance = 95.45%")
        return: 0
```

About 95.45% of measurements meet the tolerance. ndtr returns the probability to the left of a limit, so an interval requires two calls.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-tolerance.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-tolerance.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f95e398fdfa64a9a"></a>
## `lmx_cephes_ndtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `y0` | `double` | Cumulative standard-normal probability whose quantile is sought. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_ndtri ( double y0 )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_ndtri`](../math.lm2#L546):**

```lm2
math\cephes\ndtri(input_y0)
```

<a id="worked-capi_f95e398fdfa64a9a"></a>
**LMX example · `lmx_cephes_ndtri`**

Find the median of a standard normal distribution from a cumulative probability of 0.5.

```lm2
MedianPosition:
    return: double
    run:
        double: probability := 0.5
        return: math\cephes\ndtri(probability)
```

Half the distribution lies below zero. The median is 0.

**C implementation:** [ndtri.c:372 (ndtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtri.c&lang=en#line-372)

Source: [lmx_cephes.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-117) · [LMX adapter: math.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-541) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-normal-quantile"></a>
**A cutoff for the highest five percent**

Results have mean 100 and standard deviation 15. Find the cutoff exceeded by 5% of results. The inverse cumulative function ndtri gives the standardized coordinate for probability 0.95; convert it back to the original scale.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesNormalQuantile:
    return: int
    run:
        double: z := math\ndtri(0.95)
        double: cutoff := 100.0 + 15.0 * z
        Standard\assert(math\fabs(cutoff - 124.67280440427209) < 1e-10)
        Standard\assert(math\fabs(math\ndtr(z) - 0.95) < 1e-12)
        Standard\puts("95th percentile = 124.673")
        return: 0
```

The cutoff is approximately 124.673. Applying ndtr to the standardized cutoff recovers probability 0.95.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.lm3&lang=en&ref=main#line-1)


<a id="method-capi_3887f01ee3306290"></a>
## `lmx_cephes_onef2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `b` | `double` | Lower hypergeometric parameter, contributing a rising-factorial factor in the denominator of the series terms. † |
| `c` | `double` | Lower hypergeometric parameter, contributing a rising-factorial factor in the denominator of the series terms. † |
| `x` | `double` | Evaluation coordinate of the hypergeometric series. † |
| `err` | `@double` | Output estimate of numerical error accumulated while evaluating the series. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_onef2 ( double a , double b , double c , double x , double * err )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_onef2`](../math.lm2#L588):**

```lm2
math\cephes\onef2(input_a input_b input_c input_x input_err)
```

**C implementation:** [struve.c:60 (onef2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-60)

Source: [lmx_cephes.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-118) · [LMX adapter: math.lm2:572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-572) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a055bd6490b30c33"></a>
## `lmx_cephes_p1evl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Point at which the polynomial is evaluated. † |
| `coef` | `@double` | Polynomial coefficients in descending power order; p1evl omits the leading coefficient one. † |
| `N` | `int` | Polynomial degree; p1evl assumes the leading coefficient is one. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_p1evl ( double x , double * coef , int N )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_p1evl`](../math.lm2#L683):**

```lm2
math\cephes\p1evl(input_x input_coef input_N)
```

<a id="worked-capi_a055bd6490b30c33"></a>
**LMX example · `lmx_cephes_p1evl`**

Evaluate x² + 2x + 3 at x = 4. The array at coefficients holds 2 and 3. The leading coefficient 1 is implicit.

```lm2
double: x := 4.0
int: degree := 2
double: value := math\cephes\p1evl(x coefficients degree)
```

The result is 16 + 8 + 3 = 27.

**C implementation:** [polevl.c:79 (p1evl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=en#line-79)

Source: [lmx_cephes.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-119) · [LMX adapter: math.lm2:674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-674) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_16fdb4ea79d2f459"></a>
## `lmx_cephes_pdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Integer event-count boundary for the Poisson probability. † |
| `m` | `double` | Mean number of events of the Poisson distribution. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_pdtr ( int k , double m )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_pdtr`](../math.lm2#L733):**

```lm2
math\cephes\pdtr(input_k input_m)
```

**C implementation:** [pdtr.c:154 (pdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=en#line-154)

Source: [lmx_cephes.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-120) · [LMX adapter: math.lm2:726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-726) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_091c70c14424b659"></a>
## `lmx_cephes_pdtrc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Integer event-count boundary for the Poisson probability. † |
| `m` | `double` | Mean number of events of the Poisson distribution. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_pdtrc ( int k , double m )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_pdtrc`](../math.lm2#L739):**

```lm2
math\cephes\pdtrc(input_k input_m)
```

**C implementation:** [pdtr.c:137 (pdtrc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=en#line-137)

Source: [lmx_cephes.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-121) · [LMX adapter: math.lm2:726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-726) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-poisson-capacity"></a>
**The probability of exceeding capacity**

An average of two independent requests arrives per minute, while a worker can handle four. Model the request count with a Poisson distribution. pdtrc(4, 2) directly computes the probability of more than four arrivals.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CephesPoissonCapacity:
    return: int
    run:
        double: overload := math\pdtrc(4 2.0)
        double: withinCapacity := math\pdtr(4 2.0)
        Standard\assert(math\fabs(overload - 0.05265301734371116) < 1e-12)
        Standard\assert(math\fabs(overload + withinCapacity - 1.0) < 1e-12)
        Standard\puts("overload probability = 0.0526530173")
        return: 0
```

The overload probability is about 5.2653%. The cumulative probability of at most four requests completes the total to one.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-poisson-capacity.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-poisson-capacity.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a5ad1332305dd793"></a>
## `lmx_cephes_pdtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Integer event-count boundary for the Poisson probability. † |
| `y` | `double` | Target cumulative Poisson probability used to determine the mean. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_pdtri ( int k , double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_pdtri`](../math.lm2#L772):**

```lm2
math\cephes\pdtri(input_k input_y)
```

**C implementation:** [pdtr.c:170 (pdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=en#line-170)

Source: [lmx_cephes.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-122) · [LMX adapter: math.lm2:765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-765) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_36c7d9582c3b9667"></a>
## `lmx_cephes_polevl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Point at which the polynomial is evaluated. † |
| `coef` | `@double` | Polynomial coefficients in descending power order; p1evl omits the leading coefficient one. † |
| `N` | `int` | Polynomial degree; p1evl assumes the leading coefficient is one. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_polevl ( double x , double * coef , int N )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_polevl`](../math.lm2#L690):**

```lm2
math\cephes\polevl(input_x input_coef input_N)
```

**C implementation:** [polevl.c:53 (polevl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=en#line-53)

Source: [lmx_cephes.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-123) · [LMX adapter: math.lm2:674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-674) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)

<a id="scenario-cephes-calibration-polynomial"></a>
**A sensor calibration polynomial**

A sensor reports the raw value 3. The calibration formula 2x² − 3x + 5 converts it to a measurement. Pass the coefficients to Cephes from the highest power to the constant term, together with degree 2.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

CalibrationPolynomial:
    return: int
    run:
        [3]double: coefficients := [2.0, -3.0, 5.0]
        double: measurement := math\polevl(3.0 @coefficients[0] 2)
        Standard\assert(measurement = 14.0)
        Standard\puts("calibrated = 14")
        return: 0
```

The calibrated value is 14. The same coefficient array can be reused for subsequent readings.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-calibration-polynomial.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-calibration-polynomial.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e6847b79377ea5d9"></a>
## `lmx_cephes_pow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Base of the exponentiation. † |
| `y` | `double` | Real exponent to which x is raised. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_pow ( double x , double y )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_pow`](../math.lm2#L528):**

```lm2
math\cephes\pow(input_x input_y)
```

**C implementation:** [pow.c:366 (pow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpow.c&lang=en#line-366)

Source: [lmx_cephes.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-124) · [LMX adapter: math.lm2:515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-515) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3e15da4c096424a9"></a>
## `lmx_cephes_powi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Base of the exponentiation. † |
| `nn` | `int` | Integer exponent to which x is raised. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_powi ( double x , int nn )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_powi`](../math.lm2#L633):**

```lm2
math\cephes\powi(input_x input_nn)
```

<a id="worked-capi_3e15da4c096424a9"></a>
**LMX example · `lmx_cephes_powi`**

A grid has eight cells along each of its three axes.

```lm2
GridCells:
    return: double
    run:
        double: side := 8.0
        int: dimensions := 3
        return: math\cephes\powi(side dimensions)
```

It contains 512 cells.

**C implementation:** [powi.c:57 (powi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpowi.c&lang=en#line-57)

Source: [lmx_cephes.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-125) · [LMX adapter: math.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-626) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_9c1524978f2145f9"></a>
## `lmx_cephes_psi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation point of the digamma function, the logarithmic derivative of gamma. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_psi ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_psi`](../math.lm2#L433):**

```lm2
math\cephes\psi(input_x)
```

**C implementation:** [psi.c:122 (psi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fpsi.c&lang=en#line-122)

Source: [lmx_cephes.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-126) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b34f901217b6203d"></a>
## `lmx_cephes_radian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Angle contribution in degrees to convert to radians. † |
| `m` | `double` | Angle contribution in arcminutes to convert to radians. † |
| `s` | `double` | Angle contribution in arcseconds to convert to radians. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_radian ( double d , double m , double s )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_radian`](../math.lm2#L201):**

```lm2
math\cephes\radian(input_d input_m input_s)
```

<a id="worked-capi_b34f901217b6203d"></a>
**LMX example · `lmx_cephes_radian`**

Convert a right angle from degrees, minutes and seconds to radians.

```lm2
QuarterTurn:
    return: double
    run:
        double: degrees := 90.0
        double: minutes := 0.0
        double: seconds := 0.0
        return: math\cephes\radian(degrees minutes seconds)
```

A quarter turn is π/2, about 1.5708 radians.

**C implementation:** [sin.c:382 (radian)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=en#line-382)

Source: [lmx_cephes.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-127) · [LMX adapter: math.lm2:192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-192) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3290dcc3350c1ec6"></a>
## `lmx_cephes_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real value rounded to a nearby integral floating-point value. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_round ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_round`](../math.lm2#L438):**

```lm2
math\cephes\round(input_x)
```

**C implementation:** [round.c:42 (round)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fround.c&lang=en#line-42)

Source: [lmx_cephes.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-128) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_48b8519ef3f82eda"></a>
## `lmx_cephes_signbit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Floating-point value whose stored sign bit is inspected. † |

**LMX result type:** `int`.

```c
extern int lmx_cephes_signbit ( double x )
```

**Native result:** `int`.

**Call shape [`lmx_cephes_signbit`](../math.lm2#L502):**

```lm2
math\cephes\signbit(input_x)
```

**C implementation:** [isnan.c:78 (signbit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=en#line-78)

Source: [lmx_cephes.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-129) · [LMX adapter: math.lm2:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_094c01a96c8b3ba0"></a>
## `lmx_cephes_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in radians whose sine is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_sin ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_sin`](../math.lm2#L443):**

```lm2
math\cephes\sin(input_x)
```

**C implementation:** [sin.c:217 (sin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=en#line-217)

Source: [lmx_cephes.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-130) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e5fb67267e74e3fb"></a>
## `lmx_cephes_sindg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in degrees for this trigonometric function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_sindg ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_sindg`](../math.lm2#L448):**

```lm2
math\cephes\sindg(input_x)
```

<a id="worked-capi_e5fb67267e74e3fb"></a>
**LMX example · `lmx_cephes_sindg`**

A 6 m ladder makes a 30° angle with the ground. Find the height of its top.

```lm2
LadderHeight:
    return: double
    run:
        double: degrees := 30.0
        return: math\cephes\sindg(degrees) * 6.0
```

The sine is 0.5, so the height is 3 m.

**C implementation:** [sindg.c:186 (sindg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=en#line-186)

Source: [lmx_cephes.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-131) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e158425d03ad201f"></a>
## `lmx_cephes_sinh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real operand of the hyperbolic sine. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_sinh ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_sinh`](../math.lm2#L453):**

```lm2
math\cephes\sinh(input_x)
```

**C implementation:** [sinh.c:111 (sinh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsinh.c&lang=en#line-111)

Source: [lmx_cephes.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-132) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a81ee6f87fe5c0a3"></a>
## `lmx_cephes_smirnov`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Sample size for the one-sided Smirnov distribution. † |
| `e` | `double` | One-sided empirical-distribution deviation at which the Smirnov tail is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_smirnov ( int n , double e )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_smirnov`](../math.lm2#L783):**

```lm2
math\cephes\smirnov(input_n input_e)
```

**C implementation:** [kolmogorov.c:41 (smirnov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-41)

Source: [lmx_cephes.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-133) · [LMX adapter: math.lm2:776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-776) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_63f7fc0bed4fb38b"></a>
## `lmx_cephes_smirnovi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Sample size for the one-sided Smirnov distribution. † |
| `p` | `double` | Tail probability whose Smirnov or limiting Kolmogorov deviation is sought. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_smirnovi ( int n , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_smirnovi`](../math.lm2#L805):**

```lm2
math\cephes\smirnovi(input_n input_p)
```

**C implementation:** [kolmogorov.c:118 (smirnovi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=en#line-118)

Source: [lmx_cephes.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-134) · [LMX adapter: math.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-798) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_ea061486af6a4996"></a>
## `lmx_cephes_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Radicand whose square root is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_sqrt ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_sqrt`](../math.lm2#L458):**

```lm2
math\cephes\sqrt(input_x)
```

<a id="worked-capi_ea061486af6a4996"></a>
**LMX example · `lmx_cephes_sqrt`**

A square plot covers 144 m².

```lm2
SquareSide:
    return: double
    run:
        double: area := 144.0
        return: math\cephes\sqrt(area)
```

Each side measures 12 m.

**C implementation:** [sqrt.c:57 (sqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsqrt.c&lang=en#line-57)

Source: [lmx_cephes.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-135) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_bf6f05ddc57f5e64"></a>
## `lmx_cephes_stdtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Degrees of freedom of Student's t distribution. † |
| `t` | `double` | Student t statistic whose cumulative probability is evaluated. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_stdtr ( int k , double t )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_stdtr`](../math.lm2#L761):**

```lm2
math\cephes\stdtr(input_k input_t)
```

**C implementation:** [stdtr.c:100 (stdtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=en#line-100)

Source: [lmx_cephes.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-136) · [LMX adapter: math.lm2:754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-754) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e26c6f443f5d18d0"></a>
## `lmx_cephes_stdtri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Degrees of freedom of Student's t distribution. † |
| `p` | `double` | Cumulative Student-t probability whose quantile is sought. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_stdtri ( int k , double p )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_stdtri`](../math.lm2#L750):**

```lm2
math\cephes\stdtri(input_k input_p)
```

**C implementation:** [stdtr.c:187 (stdtri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=en#line-187)

Source: [lmx_cephes.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-137) · [LMX adapter: math.lm2:743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-743) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_e6aa6da07e327a33"></a>
## `lmx_cephes_struve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `double` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_struve ( double v , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_struve`](../math.lm2#L238):**

```lm2
math\cephes\struve(input_v input_x)
```

<a id="worked-capi_e6aa6da07e327a33"></a>
**LMX example · `lmx_cephes_struve`**

Measure how far the result of `struve` lies from `reference`.

```lm2
double: observed := math\cephes\struve(v x)
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [struve.c:217 (struve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-217)

Source: [lmx_cephes.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-138) · [LMX adapter: math.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3ae68267f3453f3f"></a>
## `lmx_cephes_tan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in radians whose tangent is computed. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_tan ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_tan`](../math.lm2#L463):**

```lm2
math\cephes\tan(input_x)
```

**C implementation:** [tan.c:199 (tan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=en#line-199)

Source: [lmx_cephes.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-139) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_7997c922227d0171"></a>
## `lmx_cephes_tandg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Angle in degrees for this trigonometric function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_tandg ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_tandg`](../math.lm2#L468):**

```lm2
math\cephes\tandg(input_x)
```

<a id="worked-capi_7997c922227d0171"></a>
**LMX example · `lmx_cephes_tandg`**

A 45° slope spans 3 m horizontally. Find its rise.

```lm2
RampRise:
    return: double
    run:
        double: degrees := 45.0
        return: math\cephes\tandg(degrees) * 3.0
```

The tangent of 45° is 1, so the rise is 3 m.

**C implementation:** [tandg.c:163 (tandg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=en#line-163)

Source: [lmx_cephes.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-140) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_3f7b99dcac384602"></a>
## `lmx_cephes_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real operand of the hyperbolic tangent. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_tanh ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_tanh`](../math.lm2#L473):**

```lm2
math\cephes\tanh(input_x)
```

**C implementation:** [tanh.c:107 (tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftanh.c&lang=en#line-107)

Source: [lmx_cephes.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-141) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Hyperbolic functions](https://en.wikipedia.org/wiki/Hyperbolic_functions) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_b682b2a0c3c3a97c"></a>
## `lmx_cephes_threef0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `b` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `c` | `double` | Upper hypergeometric parameter, contributing a rising-factorial factor in the numerator of the series terms. † |
| `x` | `double` | Evaluation coordinate of the hypergeometric series. † |
| `err` | `@double` | Output estimate of numerical error accumulated while evaluating the series. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_threef0 ( double a , double b , double c , double x , double * err )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_threef0`](../math.lm2#L600):**

```lm2
math\cephes\threef0(input_a input_b input_c input_x input_err)
```

**C implementation:** [struve.c:129 (threef0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-129)

Source: [lmx_cephes.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-142) · [LMX adapter: math.lm2:572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-572) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_85e7ada6e657044e"></a>
## `lmx_cephes_y0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_y0 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_y0`](../math.lm2#L478):**

```lm2
math\cephes\y0(input_x)
```

**C implementation:** [j0.c:518 (y0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=en#line-518)

Source: [lmx_cephes.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-143) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_978dd0d6fe5fa5f7"></a>
## `lmx_cephes_y1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_y1 ( double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_y1`](../math.lm2#L483):**

```lm2
math\cephes\y1(input_x)
```

**C implementation:** [j1.c:490 (y1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=en#line-490)

Source: [lmx_cephes.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-144) · [LMX adapter: math.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_a8eb03180ce9191b"></a>
## `lmx_cephes_yn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_yn ( int n , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_yn`](../math.lm2#L822):**

```lm2
math\cephes\yn(input_n input_x)
```

**C implementation:** [yn.c:65 (yn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fyn.c&lang=en#line-65)

Source: [lmx_cephes.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-145) · [LMX adapter: math.lm2:809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-809) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)


<a id="method-capi_8c7bbe4f67ddc74f"></a>
## `lmx_cephes_yv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `double` | Order of the Bessel or Struve function. † |
| `x` | `double` | Real evaluation coordinate of the selected Bessel or Struve function. † |

**LMX result type:** `double`.

```c
extern double lmx_cephes_yv ( double v , double x )
```

**Native result:** `double`.

**Call shape [`lmx_cephes_yv`](../math.lm2#L244):**

```lm2
math\cephes\yv(input_v input_x)
```

**C implementation:** [struve.c:280 (yv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=en#line-280)

Source: [lmx_cephes.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=en#line-146) · [LMX adapter: math.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions) · [Repository: cephes](https://github.com/jeremybarnes/cephes)
