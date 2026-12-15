<details>
<summary>Related materials (5)</summary>

- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation)
- [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Numbers and numerical methods / Numerical algorithms](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-algorithms) · [How sampling points approximate areas and multidimensional integrals](../read.html?doc=html/reading/integration.en.md&lang=en#reading-connection-differential-equations) · [How optimisation fits parameters and reduces error step by step](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-connection-differential-equations) · [How time, coordinates and models describe the sky and satellite motion](../read.html?doc=html/reading/astronomy.en.md&lang=en#reading-connection-differential-equations) · [How feedback guides a system towards a target](../read.html?doc=html/reading/feedback-control.en.md&lang=en#reading-connection-differential-equations)

<a id="reading-content"></a>

# How numerical solvers follow a system from its rate of change

An ordinary differential equation, or ODE, relates a state to its rate of change. Given an initial state, a numerical method builds the system’s trajectory step by step.

## A rate rule replaces a ready-made trajectory

A motion state may include position and velocity, while its rate rule supplies acceleration. At each step a solver obtains derivatives for a proposed state and time. Initial conditions select one trajectory among many. Units must agree: velocity in metres per second cannot silently be combined with millisecond time steps.

<a id="reading-connection-astronomy"></a>

[Astronomy](../read.html?doc=html/reading/astronomy.en.md&lang=en#reading-content) illustrates why equations need an epoch and compatible initial parameters.

![One solver step](images/differential-equations-1.en.svg)

The method uses the rate rule to advance an approximate state in time.

<a id="reading-quote-1"></a>

The unknown is a function linked to its derivatives; the type of equation states what kinds of dependence are involved.

> involves the derivatives of those functions

[involves the derivatives of those functions…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).


## Step size affects the result

Large steps save evaluations but may miss rapid changes. Small steps require more work. An adaptive solver estimates local error and adjusts steps to requested tolerances, limits on the estimated error. This does not automatically make the model accurate: measurement error, approximate forces and wrong initial conditions remain even with careful numerical integration.

<a id="reading-connection-integration"></a>

[Numerical integration](../read.html?doc=html/reading/integration.en.md&lang=en#reading-content) helps explain the step from instantaneous rate to change over an interval.

![Large and small steps](images/differential-equations-2.en.svg)

Step density can vary along a trajectory as accuracy requirements change.

<a id="reading-quote-2"></a>

Rates of change become a language for modelling systems that evolve.

> describes dynamically changing phenomena, evolution, and variation

[describes dynamically changing phenomena, evolution, and variation…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).


## Some systems need specialized treatment

Stiffness can force some methods to take much smaller steps for stability than the visible motion suggests. An implicit method defines the next step through an equation in which the new, still unknown state participates in calculating the rate of change. This can help stability, but each step requires solving an additional equation or system of equations. Events such as boundaries, mode changes or stopping conditions need attention. Check known invariants and compare solutions obtained with stricter tolerances.

<a id="reading-connection-optimization"></a>

[Optimization](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-content) uses model solutions to find parameters consistent with observations.

<a id="reading-connection-feedback-control"></a>

[Feedback control](../read.html?doc=html/reading/feedback-control.en.md&lang=en#reading-content) uses a dynamic model to choose actions on an observed process.

![The unknown state appears in its own equation](images/differential-equations-3.en.svg)

In an implicit step, the unknown new state participates in the derivative, which also enters that step's equation. Arrows show dependencies: the coupled part must be solved together instead of traversed once as an already known sequence.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Numbers and numerical methods / Numerical algorithms](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-algorithms) · [How sampling points approximate areas and multidimensional integrals](../read.html?doc=html/reading/integration.en.md&lang=en#reading-connection-differential-equations) · [How optimisation fits parameters and reduces error step by step](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-connection-differential-equations) · [How time, coordinates and models describe the sky and satellite motion](../read.html?doc=html/reading/astronomy.en.md&lang=en#reading-connection-differential-equations) · [How feedback guides a system towards a target](../read.html?doc=html/reading/feedback-control.en.md&lang=en#reading-connection-differential-equations)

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

1. Ordinary differential equation — [involves the derivatives of those functions…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#mw-content-text).

<a id="reading-source-2"></a>

2. Ordinary differential equation — [describes dynamically changing phenomena, evolution, and variation…](https://en.wikipedia.org/w/index.php?title=Ordinary_differential_equation&oldid=1380071756#Context).

<details>
<summary>Related materials (5)</summary>

- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: Numerical methods for ordinary differential equations](https://en.wikipedia.org/wiki/Numerical_methods_for_ordinary_differential_equations)
- [Wikipedia: Ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation)
- [Repository: liblsoda](https://github.com/sdwfrost/liblsoda)

</details>


Wikipedia contributors: [Ordinary differential equation — contributors and revision history](https://en.wikipedia.org/wiki/Ordinary_differential_equation?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
