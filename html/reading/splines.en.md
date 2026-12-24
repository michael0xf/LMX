<details>
<summary>Related materials (5)</summary>

- [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline)
- [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Numbers and numerical methods / Functions and numerical geometry](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-functions) · [How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-connection-splines) · [How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-connection-splines) · [How sampling points approximate areas and multidimensional integrals](../read.html?doc=html/reading/integration.en.md&lang=en#reading-connection-splines) · [How sprites form animated scenes and are drawn in batches](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-connection-splines) · [How optimisation fits parameters and reduces error step by step](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-connection-splines)

<a id="reading-content"></a>

# How control points shape a smooth spline curve

A spline is a curve assembled from joined pieces. Instead of specifying hundreds of positions along a line, we provide a smaller controlling structure and let a library compute intermediate positions. This can describe a drawn outline, a curve fitted to measurements or a path of motion.

## Points guide the shape

Control points guide the curve’s shape. In a B-spline, a type of spline with local weights, each position is a weighted combination of those points. A parameter, a number selecting a position along the curve, changes their contributions.

The curve generally does not pass through every control point. Interpolation addresses a different question: constructing a curve that passes through given data points. That curve’s control points may lie elsewhere.

<a id="reading-connection-elementary-functions"></a>

Each polynomial piece uses [elementary functions, basic mathematical relationships](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-content). A spline joins those pieces into a more flexible shape.

<a id="reading-figure-1"></a>

![A control polygon and a smooth curve](images/splines-1.en.svg)

The control polygon guides the shape; the spline need not pass through every control point.

<a id="reading-quote-3"></a>

> B-Splines of any degree and dimensionality

[B-Splines of any degree and dimensionality…](https://github.com/msteinbeck/tinyspline#features).


## How the pieces join

Each piece is a polynomial, a sum of powers of the parameter with coefficients. Its degree, the largest power, affects the possible shape: degree one gives straight pieces and degree three gives cubic pieces. A knot vector is an ordered list of parameter values marking intervals. Multiplicity counts repetitions of a knot and affects how smoothly pieces join.

Basis functions supply the control-point weights. Each B-spline basis function acts over a limited interval, so moving a point changes a local part of the shape. A derivative describes change along the parameter. C2 smoothness means that the curve and its first two derivatives join continuously; this is the smoothness SciPy specifies for cubic interpolation.

<a id="reading-connection-vectors-transforms"></a>

Control points have coordinates, so a [transformation, a coordinate conversion](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content), can move or rotate the curve together with its controlling structure.

<a id="reading-figure-2"></a>

![Local contributions](images/splines-2.en.svg)

Overlapping local weights show which control points contribute to a portion of the curve.

<a id="reading-quote-1"></a>

What do we check at the knot where two parts of a spline meet?

> the continuity of the function and its derivatives

[the continuity of the function and its derivatives…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).

Join y = x on the left of zero to y = 2x on the right. Both pass through the origin. The [slope](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-content) is 1 on the left and 2 on the right. The graph has a corner at the join even though there is no gap.


<a id="reading-quote-4"></a>

> Piecewise cubic interpolator to fit values (C2 smooth).

[Piecewise cubic…](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline).

For a cubic curve with `C2` continuity, the value and the first two derivatives match from both sides of a join. Put time on the horizontal axis and a [character’s](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-content) position on the vertical axis. Both velocity and acceleration then agree at the join. Check by [evaluating the derivatives](../read.html?doc=html/operators/math-spline.en.md&lang=en#purpose-derivatives) on either side.


## Shape and travel speed are separate choices

Equal parameter steps can cover different distances along a curve. Arc length measures the distance travelled. Constant-speed movement relates the parameter to accumulated arc length; drawing instead samples enough positions to show the bends smoothly.

The same spline is therefore useful in CAD, computer-aided design of shapes, and in data processing. Curve fitting selects a shape from measurements, while numerical differentiation estimates its rate of change. We will begin with the simplest shape so every value can be checked by hand.

<a id="reading-connection-integration"></a>

Arc length can be obtained through [integration, accumulating small contributions along a curve](../read.html?doc=html/reading/integration.en.md&lang=en#reading-content). Constant-speed travel therefore needs distances as well as evaluated spline points.

<a id="reading-connection-optimization"></a>

Curve fitting can use [optimization, parameter selection based on error](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-content). It can approximate noisy observations, whereas interpolation specifically requires passing through the given points.

<a id="reading-figure-3"></a>

![Equal parameter steps can travel different distances](images/splines-3.en.svg)

Both rows show the same curve. Upper markers use equal parameter steps and have uneven spacing; lower markers approximately divide arc length equally, as required for constant travel speed.

<a id="reading-quote-2"></a>

The same control-point machinery supports both shape design and analysis of measured data.

> curves and surfaces through a set of control points

[curves and surfaces through a set of control…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).

Let (0, 0), (1, 2) and (2, 0) define one quadratic Bézier segment. At parameter ½ their weights are ¼, ½ and ¼. The point on the curve is (1, 1). The middle control point lies one unit higher.


<a id="reading-example-splines-lmx-1"></a>

### Two control points

The control array stores two two-dimensional points consecutively: x₀, y₀, x₁, y₁.

```lmx
spline :math.spline\tinyspline\tsBSpline math.spline\ts_bspline_init()
net :math.spline\tinyspline\tsDeBoorNet math.spline\ts_deboornet_init()
control :[4]double [0, 0, 4, 8]
Standard\assert(math.spline\ts_bspline_new(2 2 1 TinySplineNative.clampedSpline() @spline 0) = TinySplineNative.success())
Standard\assert(math.spline\ts_bspline_set_control_points(@spline @control[0] 0) = TinySplineNative.success())
```

Degree one and clamped endpoints produce the segment from (0, 0) to (4, 8). This prepares the shape; the next excerpt evaluates a point on it.

Full example: [more\_science\_linear\_spline\_point.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.lm3&lang=en#line-7).

<a id="reading-figure-4"></a>

![Two control points](images/splines-4.en.svg)

Degree one connects (0,0) and (4,8) with a straight segment.

## A straight line makes evaluation visible

Two control points, (0, 0) and (4, 8), with degree one define a straight segment. Here clamped knots, repeated endpoint knots, make the curve end at the outer control points. Parameter 0.25 selects one quarter of the segment: (1, 2).

Evaluation computes the point into the net object. A pointer is an address of that result in memory and remains usable only while the corresponding storage exists. Read the value before freeing net.

<a id="reading-example-splines-lmx-2"></a>

### A quarter of the parameter

This uses the spline from the preceding excerpt; net is initialized to receive the evaluation result.

```lmx
Standard\assert(math.spline\ts_bspline_eval(@spline 0.25 @net 0) = TinySplineNative.success())
const: point :@double math.spline\ts_deboornet_result_ptr(@net)
Standard\assert(math.fabs(point[0] - 1) < 1e-12 && math.fabs(point[1] - 2) < 1e-12)
math.spline\ts_deboornet_free(@net)
math.spline\ts_bspline_free(@spline)
```

The result is (1, 2). After checking it, the result object and the spline are released.

Full example: [more\_science\_linear\_spline\_point.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.lm3&lang=en#line-12).

<a id="reading-figure-5"></a>

![A quarter of the parameter](images/splines-5.en.svg)

Parameter 0.25 gives (1,2); the result pointer is used before freeing net.

## The same path can have different timing

Now keep the path but change its timing. Easing is a rule connecting elapsed time with progress; it can make motion begin and end gently. Smoothstep uses a smooth curve from zero to one with zero slope at both ends.

After one quarter of the time it produces only 0.15625 of the path. Lerp, linear interpolation, uses this fraction to select a position between ten and thirty. This separate timing choice does not alter the B-spline’s geometry or promise constant speed.

<a id="reading-connection-sprites"></a>

For a [sprite, a separate object image in a scene](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-content), easing can control position while frame durations control appearance. The two timelines are coordinated but serve different roles.

<a id="reading-example-splines-lmx-3"></a>

### The same path, different timing

elapsed = 1 and duration = 4 specify a quarter of the time; smoothstep converts it into a fraction of the path.

```lmx
float:
    elapsed := 1.0
    duration := 4.0
    fraction := math.linear\smoothstep(0.0 1.0 elapsed / duration)
    position := math.linear\lerp(10.0 30.0 fraction)
Standard\assert(fraction = 0.15625)
Standard\assert(position = 13.125)
```

Lerp maps the fraction 0.15625 onto the segment from ten to thirty, giving 13.125.

Full example: [cglm-smooth-motion.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-smooth-motion.lm3&lang=en#line-7).

<a id="reading-figure-6"></a>

![The same path, different timing](images/splines-6.en.svg)

A quarter of the time gives 0.15625 of the path, position 13.125 from 10 to 30.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Numbers and numerical methods / Functions and numerical geometry](../read.html?doc=html/reading/index.en.md&lang=en#reading-math-functions) · [How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-connection-splines) · [How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-connection-splines) · [How sampling points approximate areas and multidimensional integrals](../read.html?doc=html/reading/integration.en.md&lang=en#reading-connection-splines) · [How sprites form animated scenes and are drawn in batches](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-connection-splines) · [How optimisation fits parameters and reduces error step by step](../read.html?doc=html/reading/optimization.en.md&lang=en#reading-connection-splines)

<details>
<summary>Back to the full reference (178)</summary>

**base:tinyspline — method reference**

- [ts\_arr\_fill](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_aefed93ad97c6831)
- [ts\_bspline\_align](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_7b6db2ab32a288d0)
- [ts\_bspline\_bisect](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_a837e2c0527b211c)
- [ts\_bspline\_chord\_lengths](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_c5e2a8abe1aefce7)
- [ts\_bspline\_compute\_rmf](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_b32bba86cf117101)
- [ts\_bspline\_control\_point\_at\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_e19fa71767afcd8f)
- [ts\_bspline\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_6f87a8888e8bc9cd)
- [ts\_bspline\_control\_points\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_84de9b6415bcccab)
- [ts\_bspline\_copy](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_0eae1124a01e6d90)
- [ts\_bspline\_degree](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_b9568333041150bd)
- [ts\_bspline\_derive](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_cc7b674cff9a5f6d)
- [ts\_bspline\_dimension](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_8404a984ba4244d3)
- [ts\_bspline\_domain](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_72e6f7af0c67fd49)
- [ts\_bspline\_elevate\_degree](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_d523bff22a06794d)
- [ts\_bspline\_equidistant\_knot\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_3187c083f3c9565d)
- [ts\_bspline\_eval](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_37afc99e7f92c7fc)
- [ts\_bspline\_eval\_all](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_a0ea985dde9d99b2)
- [ts\_bspline\_free](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_8657027055ba7ff5)
- [ts\_bspline\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_f4652f5971a4ed11)
- [ts\_bspline\_insert\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_0e97972d6b897f17)
- [ts\_bspline\_interpolate\_catmull\_rom](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_894237e6d03e2d01)
- [ts\_bspline\_interpolate\_cubic\_natural](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_22bf8697fa005b0a)
- [ts\_bspline\_is\_closed](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_a4d026b7b3872551)
- [ts\_bspline\_knot\_at](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_5170e724aa0e6df2)
- [ts\_bspline\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_522631c370b9ea3e)
- [ts\_bspline\_knots\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_d4dc7982c5ac9af7)
- [ts\_bspline\_len\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_e52f4f9af1a708ed)
- [ts\_bspline\_load](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_d30a210085c3ff5b)
- [ts\_bspline\_morph](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_1c956098b7f6f2cd)
- [ts\_bspline\_move](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_503dc6452e631239)
- [ts\_bspline\_new](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_9764fc9f72f28155)
- [ts\_bspline\_new\_with\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_24c2519de7526684)
- [ts\_bspline\_num\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_7b197ea5261c1951)
- [ts\_bspline\_num\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_0e7bd610b395c7f5)
- [ts\_bspline\_order](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_69578d70d1f9f4d1)
- [ts\_bspline\_parse\_json](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_c87a34de1164300d)
- [ts\_bspline\_sample](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_fac91a60d66a3c93)
- [ts\_bspline\_save](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_204054b3e0e0b02f)
- [ts\_bspline\_set\_control\_point\_at](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_82a94117953eb0b9)
- [ts\_bspline\_set\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_6940683127885d1b)
- [ts\_bspline\_set\_knot\_at](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_af9820033ee8c061)
- [ts\_bspline\_set\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_8c03d25cc10c2567)
- [ts\_bspline\_set\_knots\_varargs](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_d76819be90614b1f)
- [ts\_bspline\_sof\_control\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_7a6f044689f7e607)
- [ts\_bspline\_sof\_knots](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_0c096a11049bf1f0)
- [ts\_bspline\_split](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_01f096ef287d5061)
- [ts\_bspline\_sub\_spline](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_cba29c1ba89ed05a)
- [ts\_bspline\_tension](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_7f3c3fef0d0b83dd)
- [ts\_bspline\_to\_beziers](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_916c92613fb4dca3)
- [ts\_bspline\_to\_json](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_b989097404b3469d)
- [ts\_bspline\_uniform\_knot\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_7da49a458f204949)
- [ts\_chord\_lengths\_equidistant\_knot\_seq](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_ff2f536d6bf71f54)
- [ts\_chord\_lengths\_length\_to\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_41cfd8d301e8c6d3)
- [ts\_chord\_lengths\_t\_to\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_afc6e9ad862f41c0)
- [ts\_deboornet\_copy](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_0226c6eb97a130a3)
- [ts\_deboornet\_dimension](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_4c3418ee73e68b5b)
- [ts\_deboornet\_free](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_c122e749cb3877d8)
- [ts\_deboornet\_index](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_89c6be87f7acbfb0)
- [ts\_deboornet\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_b573617556259361)
- [ts\_deboornet\_knot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_c8ff36c353804dc7)
- [ts\_deboornet\_len\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_bd316808e8f29b56)
- [ts\_deboornet\_len\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_82f91564951781e9)
- [ts\_deboornet\_move](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_b9943cd4b522823b)
- [ts\_deboornet\_multiplicity](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_327a15fa40419f0a)
- [ts\_deboornet\_num\_insertions](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_9dea3e64d3857fc3)
- [ts\_deboornet\_num\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_af70ee10e6bb6d9a)
- [ts\_deboornet\_num\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_ae9eb1c9b5d8f34f)
- [ts\_deboornet\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_21321713ff2d87ff)
- [ts\_deboornet\_points\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_4ca3b621019c8fb2)
- [ts\_deboornet\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_12a3d0efd1a73671)
- [ts\_deboornet\_result\_ptr](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_ee9a252266b30df6)
- [ts\_deboornet\_sof\_points](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_1fd79a9387494c7a)
- [ts\_deboornet\_sof\_result](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_5b523ea906c4d164)
- [ts\_distance](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_11cf973f7a63348a)
- [ts\_knots\_equal](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_469ec2746db6e862)
- [ts\_vec2\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_923e11b4323d2be7)
- [ts\_vec2\_set](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_71da2152710458bf)
- [ts\_vec3\_cross](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_8519118d6296158d)
- [ts\_vec3\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_f378123879926c64)
- [ts\_vec3\_set](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_8a20ae5ad8133ebe)
- [ts\_vec4\_init](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_dbe6ab8567f68cdb)
- [ts\_vec4\_set](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_5b2487291c05da22)
- [ts\_vec\_add](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_b3777778aa982c37)
- [ts\_vec\_angle](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_2cf94013f85c7b9c)
- [ts\_vec\_dot](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_ad6807bb3254aaed)
- [ts\_vec\_mag](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_f9d257dbf8abb87c)
- [ts\_vec\_mul](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_4cf8935b54fa8dfb)
- [ts\_vec\_norm](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_36c6b931971c960a)
- [ts\_vec\_sub](../read.html?doc=docs/core_catalog/bindings/help/base_tinyspline.md&lang=en#method-capi_17a52aac4cc7c273)

**Splines**

- [ts\_bspline\_bisect](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_a837e2c0527b211c)
- [ts\_bspline\_eval](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_37afc99e7f92c7fc)
- [ts\_bspline\_eval\_all](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_a0ea985dde9d99b2)
- [ts\_bspline\_knot\_at](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_5170e724aa0e6df2)
- [ts\_bspline\_sample](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_fac91a60d66a3c93)
- [ts\_bspline\_derive](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_cc7b674cff9a5f6d)
- [ts\_bspline\_set\_knot\_at](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_af9820033ee8c061)
- [ts\_bspline\_set\_control\_point\_at](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_82a94117953eb0b9)
- [ts\_bspline\_control\_point\_at\_ptr](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_e19fa71767afcd8f)
- [ts\_bspline\_control\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_6f87a8888e8bc9cd)
- [ts\_bspline\_control\_points\_ptr](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_84de9b6415bcccab)
- [ts\_bspline\_equidistant\_knot\_seq](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_3187c083f3c9565d)
- [ts\_bspline\_insert\_knot](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_0e97972d6b897f17)
- [ts\_bspline\_knots](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_522631c370b9ea3e)
- [ts\_bspline\_knots\_ptr](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_d4dc7982c5ac9af7)
- [ts\_bspline\_len\_control\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_e52f4f9af1a708ed)
- [ts\_bspline\_new\_with\_control\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_24c2519de7526684)
- [ts\_bspline\_num\_control\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_7b197ea5261c1951)
- [ts\_bspline\_num\_knots](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_0e7bd610b395c7f5)
- [ts\_bspline\_set\_control\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_6940683127885d1b)
- [ts\_bspline\_set\_knots](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_8c03d25cc10c2567)
- [ts\_bspline\_set\_knots\_varargs](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_d76819be90614b1f)
- [ts\_bspline\_sof\_control\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_7a6f044689f7e607)
- [ts\_bspline\_sof\_knots](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_0c096a11049bf1f0)
- [ts\_bspline\_split](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_01f096ef287d5061)
- [ts\_bspline\_to\_beziers](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_916c92613fb4dca3)
- [ts\_bspline\_uniform\_knot\_seq](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_7da49a458f204949)
- [ts\_chord\_lengths\_equidistant\_knot\_seq](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_ff2f536d6bf71f54)
- [ts\_chord\_lengths\_length\_to\_knot](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_41cfd8d301e8c6d3)
- [ts\_chord\_lengths\_t\_to\_knot](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_afc6e9ad862f41c0)
- [ts\_knots\_equal](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_469ec2746db6e862)
- [ts\_deboornet\_knot](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_c8ff36c353804dc7)
- [ts\_deboornet\_len\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_bd316808e8f29b56)
- [ts\_deboornet\_num\_insertions](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_9dea3e64d3857fc3)
- [ts\_deboornet\_num\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_af70ee10e6bb6d9a)
- [ts\_deboornet\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_21321713ff2d87ff)
- [ts\_deboornet\_points\_ptr](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_4ca3b621019c8fb2)
- [ts\_deboornet\_sof\_points](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_1fd79a9387494c7a)
- [ts\_bspline\_interpolate\_cubic\_natural](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_22bf8697fa005b0a)
- [ts\_bspline\_interpolate\_catmull\_rom](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_894237e6d03e2d01)
- [ts\_bspline\_elevate\_degree](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_d523bff22a06794d)
- [ts\_bspline\_align](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_7b6db2ab32a288d0)
- [ts\_bspline\_chord\_lengths](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_c5e2a8abe1aefce7)
- [ts\_bspline\_compute\_rmf](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_b32bba86cf117101)
- [ts\_bspline\_copy](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_0eae1124a01e6d90)
- [ts\_bspline\_degree](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_b9568333041150bd)
- [ts\_bspline\_dimension](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_8404a984ba4244d3)
- [ts\_bspline\_domain](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_72e6f7af0c67fd49)
- [ts\_bspline\_free](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_8657027055ba7ff5)
- [ts\_bspline\_init](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_f4652f5971a4ed11)
- [ts\_bspline\_is\_closed](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_a4d026b7b3872551)
- [ts\_bspline\_load](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_d30a210085c3ff5b)
- [ts\_bspline\_morph](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_1c956098b7f6f2cd)
- [ts\_bspline\_move](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_503dc6452e631239)
- [ts\_bspline\_new](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_9764fc9f72f28155)
- [ts\_bspline\_order](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_69578d70d1f9f4d1)
- [ts\_bspline\_parse\_json](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_c87a34de1164300d)
- [ts\_bspline\_save](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_204054b3e0e0b02f)
- [ts\_bspline\_sub\_spline](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_cba29c1ba89ed05a)
- [ts\_bspline\_tension](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_7f3c3fef0d0b83dd)
- [ts\_bspline\_to\_json](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_b989097404b3469d)
- [ts\_arr\_fill](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_aefed93ad97c6831)
- [ts\_distance](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_11cf973f7a63348a)
- [ts\_vec2\_init](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_923e11b4323d2be7)
- [ts\_vec2\_set](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_71da2152710458bf)
- [ts\_vec3\_cross](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_8519118d6296158d)
- [ts\_vec3\_init](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_f378123879926c64)
- [ts\_vec3\_set](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_8a20ae5ad8133ebe)
- [ts\_vec4\_init](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_dbe6ab8567f68cdb)
- [ts\_vec4\_set](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_5b2487291c05da22)
- [ts\_vec\_add](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_b3777778aa982c37)
- [ts\_vec\_angle](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_2cf94013f85c7b9c)
- [ts\_vec\_dot](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_ad6807bb3254aaed)
- [ts\_vec\_mag](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_f9d257dbf8abb87c)
- [ts\_vec\_mul](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_4cf8935b54fa8dfb)
- [ts\_vec\_norm](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_36c6b931971c960a)
- [ts\_vec\_sub](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_17a52aac4cc7c273)
- [ts\_deboornet\_copy](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_0226c6eb97a130a3)
- [ts\_deboornet\_dimension](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_4c3418ee73e68b5b)
- [ts\_deboornet\_free](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_c122e749cb3877d8)
- [ts\_deboornet\_index](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_89c6be87f7acbfb0)
- [ts\_deboornet\_init](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_b573617556259361)
- [ts\_deboornet\_len\_result](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_82f91564951781e9)
- [ts\_deboornet\_move](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_b9943cd4b522823b)
- [ts\_deboornet\_multiplicity](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_327a15fa40419f0a)
- [ts\_deboornet\_num\_result](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_ae9eb1c9b5d8f34f)
- [ts\_deboornet\_result](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_12a3d0efd1a73671)
- [ts\_deboornet\_result\_ptr](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_ee9a252266b30df6)
- [ts\_deboornet\_sof\_result](../read.html?doc=html/operators/math-spline.en.md&lang=en#reading-method-capi_5b523ea906c4d164)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. B-spline — [the continuity of the function and its derivatives…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).

<a id="reading-source-2"></a>

2. B-spline — [curves and surfaces through a set of control…](https://en.wikipedia.org/w/index.php?title=B-spline&oldid=1383141232#mw-content-text).

<a id="reading-source-3"></a>

3. TinySpline: features — [B-Splines of any degree and dimensionality…](https://github.com/msteinbeck/tinyspline#features).

<a id="reading-source-4"></a>

4. SciPy: CubicSpline — [Piecewise cubic…](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html#scipy.interpolate.CubicSpline).

<details>
<summary>Related materials (5)</summary>

- [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: B-spline](https://en.wikipedia.org/wiki/B-spline)
- [Repository: tinyspline](https://github.com/msteinbeck/tinyspline)

</details>


Wikipedia contributors: [B-spline — contributors and revision history](https://en.wikipedia.org/wiki/B-spline?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Marcel Steinbeck / TinySpline contributors: [TinySpline: features](https://github.com/msteinbeck/tinyspline). [Source terms](https://github.com/msteinbeck/tinyspline#features).

SciPy community: [SciPy: CubicSpline](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
