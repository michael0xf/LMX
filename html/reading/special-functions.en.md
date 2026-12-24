<details>
<summary>Related materials (4)</summary>

- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [DevDocs: fabs (related C operation)](https://devdocs.io/c/numeric/math/fabs)
- [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions)
- [Repository: cephes](https://github.com/jeremybarnes/cephes)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Numbers and numerical methods / Functions and numerical geometry](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-functions) · [How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-connection-special-functions) · [How random and low-discrepancy sequences explore possible outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-connection-special-functions) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-special-functions)

<a id="reading-content"></a>

# Why numerical work needs special functions and where they appear

Special functions are named mathematical relationships that recur in related problems. Instead of starting a derivation afresh for every oscillation, distribution or transport process, we can recognize a familiar form and use its established properties.

## Naming a recurring relationship

Bessel functions describe, for example, oscillations that depend on distance from an axis or centre. The gamma function extends the factorial, the product of integers from one through n, to a wider set of inputs. The error function relates to area beneath a Gaussian curve, a bell-shaped distribution curve.

These names connect mathematical analysis, the study of functions and change, with physics and geometry. More abstract functional analysis treats functions themselves as elements of spaces. For an application, the useful question is which relationship describes the problem at hand.

<a id="reading-figure-1"></a>

![Different problems, different functions](images/special-functions-1.en.svg)

Branches represent distinct families; the problem determines the choice, not similarities between names.

<a id="reading-quote-1"></a>

How do we recognize the same special function in formulas from different fields?

> established names and notations due to their importance

[established names and notations due to their importance…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#mw-content-text).

For example, B(2, 3) denotes a value of the beta function. [Integrating](../read.html?doc=html/reading/integration.en.md&lang=en#reading-content) x(1 − x)² from 0 to 1 gives that value, 1/12.


## One function, several evaluation methods

A differential equation relates an unknown function to its rate of change; an integral accumulates values over a region. Many special functions arise from these tasks. A formula alone does not establish the best numerical method.

A recurrence relates function values at neighbouring inputs. An asymptotic approximation describes leading behaviour towards a limit, such as a large input. A library can select different methods across the domain, the allowed input region, while exposing one function name.

<a id="reading-connection-elementary-functions"></a>

[Elementary functions, powers, exponentials and trigonometric relationships](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-content), provide basic building blocks; special functions often arise when integrating them or solving equations.

<a id="reading-connection-differential-equations"></a>

An [ODE relates a state to its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-content) and sometimes has a solution expressed by a special function. Known values can then check a numerical trajectory.

<a id="reading-figure-2"></a>

![Choosing an evaluation method](images/special-functions-2.en.svg)

Different argument regions may require different ways to evaluate the same function.

<a id="reading-quote-2"></a>

These functions often connect a differential equation with an integral representation.

> appear as solutions of differential equations or integrals of elementary functions

[appear as solutions of differential equations or integrals…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#Tables_of_special_functions).

The upper limit of an [integral](../read.html?doc=html/reading/integration.en.md&lang=en#reading-content) can vary. For example, integrating exp(−t²) with respect to t from 0 to x and multiplying by 2/√π defines the error function erf(x). At x = 0 the limits coincide, so erf(0) = 0.


<a id="reading-quote-4"></a>

> Γ(z+1) = zΓ(z).

[Γ(z+1) = zΓ(z)…](https://dlmf.nist.gov/5.5.E1).


## Accuracy depends on scale

Absolute error is the difference from the correct result. Relative error compares that difference with the result’s magnitude; the ratio becomes awkward near zero. A tolerance sets an acceptable discrepancy for a particular check.

Gamma has useful known values: Γ(6) = 5! = 120 and Γ(1/2) = √π. One connects to integers, while the other shows the extension between them. The next excerpt stores them as double floating-point values with finitely many significant digits.

<a id="reading-figure-3"></a>

![The same absolute error can have a different relative size](images/special-functions-3.en.svg)

Both rows differ from the correct value by 0.01. That is 0.01% of 100 but 100% of 0.01; proximity to zero changes the meaning of relative error even when absolute error is identical.

<a id="reading-example-special-functions-lmx-1"></a>

### Why Γ(6) equals 5!

Check gamma at an integer and a fractional input; double can represent an approximation to √π.

```lmx
double:
    orders := math.gamma(6.0)
    half := math.gamma(0.5)
Standard\assert(orders = 120.0)
Standard\assert(math.fabs(half - math.sqrt(3.14159265358979323846)) < 1e-12)
```

For a positive integer argument `Γ(n) = (n − 1)!`. So `Γ(6) = 5 × 4 × 3 × 2 × 1 = 120`. That shift by one is easy to miss.

For `Γ(1/2)` the test compares two [approximate values](../read.html?doc=html/reading/floating-point.en.md&lang=en#reading-content). The condition `< 1e-12` requires the absolute difference from the computed `√π` to be smaller than one trillionth.

Full example: [cephes-gamma-factorial.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.lm3&lang=en#line-7).

<a id="reading-figure-4"></a>

![Gamma between integers](images/special-functions-4.en.svg)

Γ(6) = 120 and Γ(1/2) = √π show two parts of one function.

## From a probability to a threshold

A cumulative distribution function, or CDF, gives the probability of a value at or below a threshold. A quantile asks the reverse question: which threshold corresponds to the chosen probability? For a normal distribution, the bell-shaped distribution, the mean locates the centre and the standard deviation measures spread.

With mean 100 and standard deviation 15, the 95% threshold is about 124.673. This follows from the chosen model. Calling the CDF back checks numerical consistency; whether the model fits measurements is a separate question.

<a id="reading-connection-random-sampling"></a>

CDFs and quantiles connect thresholds with probabilities. In [sampling, generating a collection of outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-content), the same distribution properties explain which outcomes should occur more often.

<a id="reading-example-special-functions-lmx-2"></a>

### Find a 95% threshold

First ndtri finds the quantile of the standard normal distribution, with mean zero and standard deviation one. The result is then converted to the scale 100 + 15z.

```lmx
double:
    z := math.ndtri(0.95)
    cutoff := 100.0 + 15.0 * z
Standard\assert(math.fabs(cutoff - 124.67280440427209) < 1e-10)
Standard\assert(math.fabs(math.ndtr(z) - 0.95) < 1e-12)
```

ndtr returns the probability at the computed z. Both checks concern the selected normal model.

Full example: [cephes-normal-quantile.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.lm3&lang=en#line-7).

<a id="reading-figure-5"></a>

![Find a 95% threshold](images/special-functions-5.en.svg)

Threshold ≈ 124.673 is checked by calling the normal CDF back.

## Zeros and large values

A function’s zero is an input where its value is zero. The first positive zero of the Bessel function J₀ is near 2.4048255577. In an oscillation model, such a node can represent a position that remains still. The example checks both proximity to zero and signs on either side.

At the other end of a problem, values can grow rapidly. Log-gamma computes the natural logarithm of gamma, allowing calculations with its scale when the value itself exceeds the numerical format. The natural logarithm uses base e. Singularities, exceptional inputs lacking an ordinary finite value, still require separate attention.

<a id="reading-quote-3"></a>

> Natural logarithm of gamma function

[Natural logarithm of gamma function…](https://netlib.org/cephes/doubldoc.html#lgam).


<a id="reading-example-special-functions-lmx-3"></a>

### The first zero of a Bessel function

J₀ describes radial dependence in several oscillation models; node stores a known approximation to its first positive zero.

```lmx
node :double 2.4048255576957728
Standard\assert(math.j0(0.0) = 1.0)
Standard\assert(math.fabs(math.j0(node)) < 1e-12)
Standard\assert(math.j0(2.0) > 0.0)
Standard\assert(math.j0(3.0) < 0.0)
```

The value is nearly zero at node, positive at two and negative at three. This connects the numerical check to the curve’s behaviour.

Full example: [cephes-bessel-radial-node.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.lm3&lang=en#line-7).

<a id="reading-figure-6"></a>

![The first zero of a Bessel function](images/special-functions-6.en.svg)

Near 2.4048255577 the value changes sign; tolerance checks the selected node.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Numbers and numerical methods / Functions and numerical geometry](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-functions) · [How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-connection-special-functions) · [How random and low-discrepancy sequences explore possible outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-connection-special-functions) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-special-functions)

<details>
<summary>Back to the full reference (182)</summary>

**base:cephes — method reference**

- [lmx\_cephes\_airy](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_4471672649e43562)
- [lmx\_cephes\_bdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_944098d887a1b712)
- [lmx\_cephes\_bdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_cade60fb8ada0294)
- [lmx\_cephes\_bdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b89a6ce7ab3a785c)
- [lmx\_cephes\_beta](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_3d4cb6851988156f)
- [lmx\_cephes\_btdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_97ca91320d4524d0)
- [lmx\_cephes\_cabs](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_c97bb84f7b8a882e)
- [lmx\_cephes\_cadd](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_1891ff982e551417)
- [lmx\_cephes\_ccot](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_21d837b2e725e75e)
- [lmx\_cephes\_cdiv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_849cbfc54ee1a1ad)
- [lmx\_cephes\_chbevl](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_66074631b0733a60)
- [lmx\_cephes\_chdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_4b624741c193ecc4)
- [lmx\_cephes\_chdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_7bd4717bd33137aa)
- [lmx\_cephes\_chdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_604d86165337f9ca)
- [lmx\_cephes\_cmov](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b0d7f99d1ecf9620)
- [lmx\_cephes\_cmul](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_4a7215282768c204)
- [lmx\_cephes\_cneg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_38193f032414c977)
- [lmx\_cephes\_cosdg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_3b1a44b875dcf302)
- [lmx\_cephes\_cosm1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_800edf20ab65f556)
- [lmx\_cephes\_cot](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_20613088699937fa)
- [lmx\_cephes\_cotdg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_ac1e6f999e920703)
- [lmx\_cephes\_csub](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_476aee6ffab92ca6)
- [lmx\_cephes\_drand](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_abc34594e0e81356)
- [lmx\_cephes\_erf](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_24f08cafb8396540)
- [lmx\_cephes\_erfc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_2244a9b566f386bc)
- [lmx\_cephes\_exp10](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_97202826a3bde671)
- [lmx\_cephes\_expx2](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_0bbde0c5eb7d50c6)
- [lmx\_cephes\_fabs](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_2603c5b1ed9f2fc2)
- [lmx\_cephes\_fdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_c453e31f54c0feda)
- [lmx\_cephes\_fdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_996fbef5919c8956)
- [lmx\_cephes\_fdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_dcae7805832092b5)
- [lmx\_cephes\_gamma](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_6bf54a6c5d8fab87)
- [lmx\_cephes\_gdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_41ebe945bc9f9968)
- [lmx\_cephes\_gdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_566a23eb87d7595d)
- [lmx\_cephes\_hyp2f0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_c15fae9fbbe95bd2)
- [lmx\_cephes\_hyp2f1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_50287f84c7eb321c)
- [lmx\_cephes\_hyperg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_2ab82dd99bb7d232)
- [lmx\_cephes\_hypot](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_20a89ab2d387434d)
- [lmx\_cephes\_i0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_7b69cf027ab912fc)
- [lmx\_cephes\_i0e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_59ef14d2fa826279)
- [lmx\_cephes\_i1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b394033154b56874)
- [lmx\_cephes\_i1e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_f40f329e00ddff66)
- [lmx\_cephes\_igam](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_ed9f71827176b4eb)
- [lmx\_cephes\_igamc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_ff5664c65ac90418)
- [lmx\_cephes\_igami](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_30214e8682b4a6d1)
- [lmx\_cephes\_incbet](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_be93f7badc87f7dd)
- [lmx\_cephes\_incbi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_58112c544d8114ce)
- [lmx\_cephes\_isfinite](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_df723c3806466f09)
- [lmx\_cephes\_isnan](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_fb1d2f31c3d08586)
- [lmx\_cephes\_iv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_4c2d3f6dc47dd96f)
- [lmx\_cephes\_j0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_616cc384f435c862)
- [lmx\_cephes\_j1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_fde57f70be327a65)
- [lmx\_cephes\_jn](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_017328047092df67)
- [lmx\_cephes\_jv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_fbe34eb57b8fec77)
- [lmx\_cephes\_k0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_8a8f219dc59e0f23)
- [lmx\_cephes\_k0e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_7783b2f99901ada6)
- [lmx\_cephes\_k1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_082329147ff27dab)
- [lmx\_cephes\_k1e](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_fe3606bfbf803200)
- [lmx\_cephes\_kn](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_1f8627eb51453e62)
- [lmx\_cephes\_kolmogi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_8d0c572c6f8a0a5f)
- [lmx\_cephes\_kolmogorov](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_352d21b2df962a7b)
- [lmx\_cephes\_lbeta](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_c9fb036b4deff8fa)
- [lmx\_cephes\_lgam](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_80a79e8e9c782b07)
- [lmx\_cephes\_log1p](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_ac06760dd65e0edb)
- [lmx\_cephes\_mtherr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_2a187df77e099022)
- [lmx\_cephes\_nbdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_ea507ad91d925964)
- [lmx\_cephes\_nbdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_7807d590b7e6205e)
- [lmx\_cephes\_nbdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b073c73baa3ee385)
- [lmx\_cephes\_ndtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b6c2d7ef91645c69)
- [lmx\_cephes\_ndtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_f95e398fdfa64a9a)
- [lmx\_cephes\_onef2](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_3887f01ee3306290)
- [lmx\_cephes\_p1evl](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_a055bd6490b30c33)
- [lmx\_cephes\_pdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_16fdb4ea79d2f459)
- [lmx\_cephes\_pdtrc](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_091c70c14424b659)
- [lmx\_cephes\_pdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_a5ad1332305dd793)
- [lmx\_cephes\_polevl](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_36c7d9582c3b9667)
- [lmx\_cephes\_psi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_9c1524978f2145f9)
- [lmx\_cephes\_radian](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b34f901217b6203d)
- [lmx\_cephes\_signbit](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_48b8519ef3f82eda)
- [lmx\_cephes\_sindg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_e5fb67267e74e3fb)
- [lmx\_cephes\_smirnov](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_a81ee6f87fe5c0a3)
- [lmx\_cephes\_smirnovi](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_63f7fc0bed4fb38b)
- [lmx\_cephes\_stdtr](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_bf6f05ddc57f5e64)
- [lmx\_cephes\_stdtri](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_e26c6f443f5d18d0)
- [lmx\_cephes\_struve](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_e6aa6da07e327a33)
- [lmx\_cephes\_tandg](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_7997c922227d0171)
- [lmx\_cephes\_threef0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_b682b2a0c3c3a97c)
- [lmx\_cephes\_y0](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_85e7ada6e657044e)
- [lmx\_cephes\_y1](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_978dd0d6fe5fa5f7)
- [lmx\_cephes\_yn](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_a8eb03180ce9191b)
- [lmx\_cephes\_yv](../read.html?doc=docs/core_catalog/bindings/help/base_cephes.md&lang=en#method-capi_8c7bbe4f67ddc74f)

**Mathematical operators**

- [lmx\_cephes\_struve](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_e6aa6da07e327a33)
- [lmx\_cephes\_isfinite](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_df723c3806466f09)
- [lmx\_cephes\_isnan](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_fb1d2f31c3d08586)
- [lmx\_cephes\_signbit](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_48b8519ef3f82eda)
- [lmx\_cephes\_fabs](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_2603c5b1ed9f2fc2)
- [lmx\_cephes\_incbet](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_be93f7badc87f7dd)
- [lmx\_cephes\_incbi](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_58112c544d8114ce)
- [lmx\_cephes\_cosdg](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_3b1a44b875dcf302)
- [lmx\_cephes\_cosm1](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_800edf20ab65f556)
- [lmx\_cephes\_cot](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_20613088699937fa)
- [lmx\_cephes\_cotdg](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_ac1e6f999e920703)
- [lmx\_cephes\_hypot](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_20a89ab2d387434d)
- [lmx\_cephes\_radian](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b34f901217b6203d)
- [lmx\_cephes\_sindg](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_e5fb67267e74e3fb)
- [lmx\_cephes\_tandg](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_7997c922227d0171)
- [lmx\_cephes\_airy](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_4471672649e43562)
- [lmx\_cephes\_beta](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_3d4cb6851988156f)
- [lmx\_cephes\_erf](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_24f08cafb8396540)
- [lmx\_cephes\_erfc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_2244a9b566f386bc)
- [lmx\_cephes\_exp10](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_97202826a3bde671)
- [lmx\_cephes\_expx2](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_0bbde0c5eb7d50c6)
- [lmx\_cephes\_gamma](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_6bf54a6c5d8fab87)
- [lmx\_cephes\_hyp2f0](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_c15fae9fbbe95bd2)
- [lmx\_cephes\_hyp2f1](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_50287f84c7eb321c)
- [lmx\_cephes\_hyperg](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_2ab82dd99bb7d232)
- [lmx\_cephes\_i0](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_7b69cf027ab912fc)
- [lmx\_cephes\_i0e](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_59ef14d2fa826279)
- [lmx\_cephes\_i1](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b394033154b56874)
- [lmx\_cephes\_i1e](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_f40f329e00ddff66)
- [lmx\_cephes\_igam](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_ed9f71827176b4eb)
- [lmx\_cephes\_igamc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_ff5664c65ac90418)
- [lmx\_cephes\_igami](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_30214e8682b4a6d1)
- [lmx\_cephes\_iv](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_4c2d3f6dc47dd96f)
- [lmx\_cephes\_j0](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_616cc384f435c862)
- [lmx\_cephes\_j1](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_fde57f70be327a65)
- [lmx\_cephes\_jn](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_017328047092df67)
- [lmx\_cephes\_jv](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_fbe34eb57b8fec77)
- [lmx\_cephes\_k0](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_8a8f219dc59e0f23)
- [lmx\_cephes\_k0e](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_7783b2f99901ada6)
- [lmx\_cephes\_k1](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_082329147ff27dab)
- [lmx\_cephes\_k1e](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_fe3606bfbf803200)
- [lmx\_cephes\_kn](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_1f8627eb51453e62)
- [lmx\_cephes\_lbeta](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_c9fb036b4deff8fa)
- [lmx\_cephes\_lgam](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_80a79e8e9c782b07)
- [lmx\_cephes\_log1p](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_ac06760dd65e0edb)
- [lmx\_cephes\_onef2](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_3887f01ee3306290)
- [lmx\_cephes\_psi](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_9c1524978f2145f9)
- [lmx\_cephes\_threef0](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b682b2a0c3c3a97c)
- [lmx\_cephes\_y0](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_85e7ada6e657044e)
- [lmx\_cephes\_y1](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_978dd0d6fe5fa5f7)
- [lmx\_cephes\_yn](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_a8eb03180ce9191b)
- [lmx\_cephes\_yv](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_8c7bbe4f67ddc74f)
- [lmx\_cephes\_cabs](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_c97bb84f7b8a882e)
- [lmx\_cephes\_cadd](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_1891ff982e551417)
- [lmx\_cephes\_ccot](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_21d837b2e725e75e)
- [lmx\_cephes\_cdiv](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_849cbfc54ee1a1ad)
- [lmx\_cephes\_cmov](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b0d7f99d1ecf9620)
- [lmx\_cephes\_cmul](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_4a7215282768c204)
- [lmx\_cephes\_cneg](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_38193f032414c977)
- [lmx\_cephes\_csub](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_476aee6ffab92ca6)
- [lmx\_cephes\_chbevl](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_66074631b0733a60)
- [lmx\_cephes\_p1evl](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_a055bd6490b30c33)
- [lmx\_cephes\_polevl](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_36c7d9582c3b9667)
- [lmx\_cephes\_bdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_944098d887a1b712)
- [lmx\_cephes\_bdtrc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_cade60fb8ada0294)
- [lmx\_cephes\_bdtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b89a6ce7ab3a785c)
- [lmx\_cephes\_btdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_97ca91320d4524d0)
- [lmx\_cephes\_chdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_4b624741c193ecc4)
- [lmx\_cephes\_chdtrc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_7bd4717bd33137aa)
- [lmx\_cephes\_chdtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_604d86165337f9ca)
- [lmx\_cephes\_drand](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_abc34594e0e81356)
- [lmx\_cephes\_fdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_c453e31f54c0feda)
- [lmx\_cephes\_fdtrc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_996fbef5919c8956)
- [lmx\_cephes\_fdtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_dcae7805832092b5)
- [lmx\_cephes\_gdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_41ebe945bc9f9968)
- [lmx\_cephes\_gdtrc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_566a23eb87d7595d)
- [lmx\_cephes\_kolmogi](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_8d0c572c6f8a0a5f)
- [lmx\_cephes\_kolmogorov](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_352d21b2df962a7b)
- [lmx\_cephes\_nbdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_ea507ad91d925964)
- [lmx\_cephes\_nbdtrc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_7807d590b7e6205e)
- [lmx\_cephes\_nbdtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b073c73baa3ee385)
- [lmx\_cephes\_ndtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_b6c2d7ef91645c69)
- [lmx\_cephes\_ndtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_f95e398fdfa64a9a)
- [lmx\_cephes\_pdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_16fdb4ea79d2f459)
- [lmx\_cephes\_pdtrc](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_091c70c14424b659)
- [lmx\_cephes\_pdtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_a5ad1332305dd793)
- [lmx\_cephes\_smirnov](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_a81ee6f87fe5c0a3)
- [lmx\_cephes\_smirnovi](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_63f7fc0bed4fb38b)
- [lmx\_cephes\_stdtr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_bf6f05ddc57f5e64)
- [lmx\_cephes\_stdtri](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_e26c6f443f5d18d0)
- [lmx\_cephes\_mtherr](../read.html?doc=html/operators/math.en.md&lang=en#reading-method-capi_2a187df77e099022)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Special functions — [established names and notations due to their importance…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#mw-content-text).

<a id="reading-source-2"></a>

2. Special functions — [appear as solutions of differential equations or integrals…](https://en.wikipedia.org/w/index.php?title=Special_functions&oldid=1373742460#Tables_of_special_functions).

<a id="reading-source-3"></a>

3. Cephes: lgam — [Natural logarithm of gamma function…](https://netlib.org/cephes/doubldoc.html#lgam).

<a id="reading-source-4"></a>

4. NIST DLMF: gamma recurrence — [Γ(z+1) = zΓ(z)…](https://dlmf.nist.gov/5.5.E1).

<details>
<summary>Related materials (4)</summary>

- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [DevDocs: fabs (related C operation)](https://devdocs.io/c/numeric/math/fabs)
- [Wikipedia: Special functions](https://en.wikipedia.org/wiki/Special_functions)
- [Repository: cephes](https://github.com/jeremybarnes/cephes)

</details>


Wikipedia contributors: [Special functions — contributors and revision history](https://en.wikipedia.org/wiki/Special_functions?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Stephen L. Moshier: [Cephes: lgam](https://netlib.org/cephes/doubldoc.html). [Source terms](https://netlib.org/cephes/doubldoc.html#lgam).

NIST Digital Library of Mathematical Functions: [NIST DLMF: gamma recurrence](https://dlmf.nist.gov/5.5.E1).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
