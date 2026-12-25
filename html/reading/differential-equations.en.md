<details>
<summary>Related materials (5)</summary>

- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation)
- [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

</details>

<a id="reading-navigation-top"></a>

<details>
<summary>Back to Reading for the Curious (7)</summary>

**index.en.md**

- [Numbers and numerical methods / Numerical algorithms](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-algorithms)

**integration.en.md**

- [How sampling points approximate areas and multidimensional integrals](../read.html?doc=html/reading/integration.en.md&lang=en#reading-connection-differential-equations)

**optimization.en.md**

- [How optimisation fits parameters and reduces error step by step](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-connection-differential-equations)

**astronomy.en.md**

- [How time, coordinates and models describe the sky and satellite motion](../read.html?doc=html/reading/astronomy.en.md&lang=en#reading-connection-differential-equations)

**feedback-control.en.md**

- [How feedback guides a system towards a target](../read.html?doc=html/reading/feedback-control.en.md&lang=en#reading-connection-differential-equations)

**special-functions.en.md**

- [Why numerical work needs special functions and where they appear](../read.html?doc=html/reading/special-functions.en.md&lang=en#reading-connection-differential-equations)

**music-synthesis.en.md**

- [How MIDI messages and sound banks turn into audible music](../read.html?doc=html/reading/music-synthesis.en.md&lang=en#reading-connection-differential-equations)

</details>

<a id="reading-content"></a>

# How numerical solvers follow a system from its rate of change

An ordinary differential equation, or ODE, specifies how a state changes instead of giving its whole trajectory in advance. The state might contain position and velocity, temperature or concentration. An initial value selects a starting point, and a numerical solver advances it step by step using the rule.

## A state has a rate of change

A derivative describes an instantaneous rate of change. In y′ = f(t, y), time t and current state y determine that rate. A solver is a numerical procedure that requests f at selected intermediate states. A callback supplies the rule to the library as a callable function.

Ordinary means dependence on one independent variable, here time. A partial differential equation, PDE, relates changes in several variables, such as time and space. A stochastic differential equation, SDE, additionally includes a random component. The example below needs only an ordinary ODE.

<a id="reading-connection-astronomy"></a>

In [astrometry, computing celestial positions](../read.html?doc=html/reading/astronomy.en.md&lang=en#reading-content), initial data comes with an epoch, the time it refers to. Without that time reference a trajectory cannot be matched to an observation.

<a id="reading-connection-special-functions"></a>

Recurring equations lead to [special functions, named mathematical relationships](../read.html?doc=html/reading/special-functions.en.md&lang=en#reading-content). A known solution expression supplies an independent check on a solver.

<a id="reading-figure-1"></a>

![One solver step](images/differential-equations-1.en.svg)

The method uses the rate rule to advance an approximate state in time.

<a id="reading-quote-1"></a>

[A differential equation involves derivatives](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text) of an unknown function. For example, an equation for a moving object’s position over time may involve its velocity.

At a constant speed of 3 m/s along the positive axis, the position satisfies x′ = 3. After 4 seconds the [displacement](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content) is 12 m. Obtaining the position 17 m also requires the initial position, 5 m.


<a id="reading-quote-3"></a>

[Let `y` be the volume](https://github.com/sdwfrost/liblsoda#liblsoda) of water in a tank at time `t`. The equation `dy/dt = f(t, y)` allows the filling rate to depend on both time and the volume already in the tank.


<a id="reading-quote-4"></a>

[To predict the volume at](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp) the end of the hour, you also need the starting volume. For a system of connected tanks, specify an initial volume for each tank.


## Steps adapt to the change

An adaptive solver estimates the error of a step and changes its length. A relative tolerance sets an acceptable discrepancy relative to the state’s magnitude; an absolute tolerance gives a useful threshold near zero. They concern estimated numerical error, not errors in the underlying physical model.

Requested output times, the moments at which results are returned, need not coincide with internal steps. The solver can perform several evaluations between visible observations. Units must also agree: a rate per second requires time measured in seconds.

<a id="reading-figure-2"></a>

![Large and small steps](images/differential-equations-2.en.svg)

Step density can vary along a trajectory as accuracy requirements change.

<a id="reading-quote-2"></a>

[In a model of a](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context) changing process, the rate of change of a quantity often depends on its current value. A differential equation specifies that dependence.

A room is at 20 °C. If tea cools at a rate proportional to the temperature difference, it cools twice as fast at 80 °C as at 50 °C. The differences are 60 degrees and 30 degrees respectively.


## When stability requires tiny steps

Stiffness occurs when some methods need very small steps for stability even along a seemingly smooth part of the solution. An implicit method includes the still-unknown new state in the step’s own equation. Solving that coupled equation costs work but may permit a larger stable step.

For a check, use decay governed by y′ = −y with y(0) = 1. Its exact solution exp(−t) is known. LSODA, a solver that automatically selects a mode for different problem behaviour, receives this rule and the specified tolerances.

<a id="reading-connection-music-synthesis"></a>

String vibration or sound decay can also be described by a state and its change. In [sound synthesis, producing sound computationally](../read.html?doc=html/reading/music-synthesis.en.md&lang=en#reading-content), such a model becomes a sequence of audible values.

<a id="reading-figure-3"></a>

![The unknown state appears in its own equation](images/differential-equations-3.en.svg)

In an implicit step, the unknown new state participates in the derivative, which also enters that step's equation. Arrows show dependencies: the coupled part must be solved together instead of traversed once as an already known sequence.

<a id="reading-example-differential-equations-lmx-1"></a>

### What do we know before the first step?

context and options are zeroed. Initial state=[1] is supplied at time=0; rtol=[10⁻⁹] and atol=[10⁻¹¹] set relative and absolute tolerances.

```lmx
context\function := science_extra_liblsoda.decayDerivative()
context\neq := 1
context\state := 1
options\itask := 1
options\rtol := @rtol[0]
options\atol := @atol[0]
standard.assert(math.ode\lsoda_prepare(@context @options))
```

The function `decayDerivative` supplies the rule `y′ = −y`. At the initial `y = 1` the slope is `−1`. When the value falls to `0.5` the slope will be `−0.5`. We can already predict that the decay will slow down.

So far we have completed [setup](../read.html?doc=html/operators/math-ode.en.md&lang=en#purpose-setup). Finding the value at a specified time takes the next step, [integration](../read.html?doc=html/operators/math-ode.en.md&lang=en#purpose-integration).

Full example: [more\_science\_exponential\_decay.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=en#line-16).

<a id="reading-figure-4"></a>

![Supply the rate and tolerances](images/differential-equations-4.en.svg)

The callback supplies y′=−y; preparing the solver does not yet advance time.

## Comparing a trajectory with a known answer

At t = 2, exp(−2) is approximately 0.135335. The initial condition matters: without it, y′ = −y describes many different curves. Changing the starting value changes the result even when the derivative callback stays the same.

Stricter tolerances can test the numerical answer’s sensitivity to settings. If the rule itself changes abruptly, that discontinuity is usually handled as an integration boundary, with an explicitly supplied state starting the next interval.

<a id="reading-connection-optimization"></a>

If the rate rule has unknown parameters, [optimization fits them to a numerical objective](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-content) using observations. Model error and numerical solution error remain distinct.

<a id="reading-connection-feedback-control"></a>

In [feedback control, control based on observed results](../read.html?doc=html/reading/feedback-control.en.md&lang=en#reading-content), the applied action changes the equation’s right-hand side. The next measurement shows the actual response.

<a id="reading-example-differential-equations-lmx-2"></a>

### Advance to t = 2

Advance the prepared problem from y(0)=1 to t=2.

```lmx
standard.assert(math.ode\lsoda(@context @state[0] @time 2) = 2)
standard.assert(context\state = 2 && time = 2)
standard.assert(math.fabs(state[0] - math.exp(-2.0)) < 2e-9)
math.ode\lsoda_free(@context)
```

The checks establish successful completion, the requested time and agreement with exp(−2). Solver storage is then released.

Full example: [more\_science\_exponential\_decay.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exponential_decay.lm3&lang=en#line-23).

<a id="reading-figure-5"></a>

![Advance to t = 2](images/differential-equations-5.en.svg)

The numerical result is compared with exp(−2), then resources are released.

## A value at a time and an accumulated total

For a decaying quantity we can ask not only for y(2), but also for the total beneath the whole curve. An integral accumulates small contributions over time; for exp(−t) from zero to +∞, it equals one. Infinite duration need not imply an infinite total.

This is a quadrature task: numerical evaluation of an integral from function values. The same model connects two subjects: an ODE reconstructs a trajectory from a rate rule, and integration accumulates that trajectory’s contribution.

<a id="reading-connection-integration"></a>

Once the trajectory is available, [numerical integration accumulates its contributions](../read.html?doc=html/reading/integration.en.md&lang=en#reading-content). The value y(2) and the total area under y(t) answer different questions.

<a id="reading-example-differential-equations-lmx-3"></a>

### Area under the same decay

The exponentialIntegrand callback evaluates the same exp(−t), but now all contributions from zero to +∞ are needed.

```lmx
error :double
int: evaluations status
integral :double math.integrate\lmx_quadpack_dqagi(base_cquadpack.exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
standard.assert(status = 0 && evaluations > 0)
standard.assert(math.fabs(integral - 1) < 1e-9 && error < 1e-9)
```

The computed area is checked against one. This asks a different question of the same function rather than repeating the calculation of y(2).

Full example: [more\_science\_infinite\_decay\_integral.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=en#line-7).

<a id="reading-figure-6"></a>

![Area under the same decay](images/differential-equations-6.en.svg)

A finite total area of one coexists with decay over infinite time.

<a id="reading-navigation-bottom"></a>

<details>
<summary>Back to Reading for the Curious (7)</summary>

**index.en.md**

- [Numbers and numerical methods / Numerical algorithms](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-algorithms)

**integration.en.md**

- [How sampling points approximate areas and multidimensional integrals](../read.html?doc=html/reading/integration.en.md&lang=en#reading-connection-differential-equations)

**optimization.en.md**

- [How optimisation fits parameters and reduces error step by step](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-connection-differential-equations)

**astronomy.en.md**

- [How time, coordinates and models describe the sky and satellite motion](../read.html?doc=html/reading/astronomy.en.md&lang=en#reading-connection-differential-equations)

**feedback-control.en.md**

- [How feedback guides a system towards a target](../read.html?doc=html/reading/feedback-control.en.md&lang=en#reading-connection-differential-equations)

**special-functions.en.md**

- [Why numerical work needs special functions and where they appear](../read.html?doc=html/reading/special-functions.en.md&lang=en#reading-connection-differential-equations)

**music-synthesis.en.md**

- [How MIDI messages and sound banks turn into audible music](../read.html?doc=html/reading/music-synthesis.en.md&lang=en#reading-connection-differential-equations)

</details>

<details>
<summary>Back to the full reference (14)</summary>

**science\_extra:liblsoda — method reference**

- [lsoda](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_beaed5e4b0c57a46)
- [lsoda\_create\_ctx](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_186995b9895bbc05)
- [lsoda\_create\_opt](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_989a0dc62724e5e0)
- [lsoda\_free](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_fce998da4c5b1e9d)
- [lsoda\_free\_opt](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_8a5ab182ea4a8ad6)
- [lsoda\_prepare](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_a540549d3eed5b8a)
- [lsoda\_reset](../read.html?doc=docs/core_catalog/bindings/help/science_extra_liblsoda.md&lang=en#method-capi_d9932705793db47b)

**Differential equations**

- [lsoda\_create\_ctx](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_186995b9895bbc05)
- [lsoda\_create\_opt](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_989a0dc62724e5e0)
- [lsoda\_prepare](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_a540549d3eed5b8a)
- [lsoda](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_beaed5e4b0c57a46)
- [lsoda\_free](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_fce998da4c5b1e9d)
- [lsoda\_free\_opt](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_8a5ab182ea4a8ad6)
- [lsoda\_reset](../read.html?doc=html/operators/math-ode.en.md&lang=en#reading-method-capi_d9932705793db47b)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. [Ordinary differential equation](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).

<a id="reading-source-2"></a>

2. [Ordinary differential equation](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).

<a id="reading-source-3"></a>

3. [liblsoda: initial-value equation](https://github.com/sdwfrost/liblsoda#liblsoda).

<a id="reading-source-4"></a>

4. [SciPy: initial-value integration](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html#scipy.integrate.solve_ivp).

<details>
<summary>Related materials (5)</summary>

- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation)
- [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

</details>


Wikipedia contributors: [Ordinary differential equation — contributors and revision history](https://en.wikipedia.org/wiki/Ordinary_differential_equation?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

liblsoda contributors; Linda Petzold and Alan Hindmarsh (LSODA): [liblsoda: initial-value equation](https://github.com/sdwfrost/liblsoda). [Source terms](https://github.com/sdwfrost/liblsoda#liblsoda).

SciPy community: [SciPy: initial-value integration](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
