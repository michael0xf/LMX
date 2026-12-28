# LMX Math

Can you draw a spiral using only the straight sides of 96 squares? Open [LMX Commander](commander.en.md#tools), press **Alt+Y** and choose **Applications → LMX Math**. Press **7** in the **Demonstrations** menu.

[Spiral of squares](#spiral) · [Chladni figures](#chladni) · [Demonstrations](#demos) · [Sunflower](#sunflower) · [Parabola](#parabola) · [Program](#program) · [What else to plot](#experiments) · [Asking about a plot](#agent)

<a id="spiral"></a>
## How to twist a square into a spiral

[![The same scale factor with a turn of 0°, 4° or 45° at each step](math-spiral.png)](math-spiral.png)

Start with the middle picture. Each square turns through 4° and keeps 96.9% of the previous side length. Set `α = 0` and press **→** four times. Follow the same end of the turquoise side from one square to the next. Its path traces a spiral.

Each column of the matrix `P` holds one corner of the square. The first row gives the horizontal coordinates and the second gives the vertical ones.

```lmx
P :[2][4]double [0.66 -0.66 -0.66 0.66; 0.66 0.66 -0.66 -0.66]
Q :[2][4]double
```

Two numbers determine the turn and the change in size. Here `a` is the angle in degrees and `b` is the scale factor.

```lmx
α :double a * 3.141592653589793 / 180.0
q :double b
x :double q * c.cos(α)
y :double q * c.sin(α)
```

Arrange the two numbers in a transformation matrix.

```lmx
R :[2][2]double
R[0][0] := x
R[0][1] := -y
R[1][0] := y
R[1][1] := x
```

A single [matrix product](../docs/spec/ARRAY_EXPRESSIONS.en.md) applies the transformation to all four corners.

```lmx
Q := R [*] P
```

Each column of `Q` now holds a new corner. The program joins the corners of the original square, copies the coordinates from `Q` into `P` and repeats the step. Try `α = 45`. Why do the sides line up with the sides of the first square every second step?

<a id="chladni"></a>
## Where will the sand settle?

Sprinkle sand on a thin plate and make it vibrate. The grains move away from the places that shake the most and collect along lines that stay still. The patterns they form are called Chladni figures.

Press **Esc**, then **8**. Leave `n = 8` and press **→** twice. The pattern changes as `m` goes from 5 to 6 to 7. Why does one bright diagonal stay in place?

[![Nodal lines for m = 5, 6 and 7 with n fixed at 8](math-chladni.png)](math-chladni.png)

In this model, two waves fit along one edge of a square. The numbers `m` and `n` count their half-waves. Set up two vectors and a matrix for all pairs of points.

```lmx
u :[321]double
v :[321]double
H :[321][321]double
```

For each index `i` from 0 to 320, calculate two values.

```lmx
t :double 3.141592653589793 * i / 320.0
u[i] := c.cos(m * t)
v[i] := c.cos(n * t)
```

We now need every pair of points. The empty parentheses in `[*: ()]` keep the two axes independent. Multiplying every element of `u` by every element of `v` gives a grid of 103,041 products.

```lmx
H := u [*: ()] v
```

Reflect the grid across its diagonal and subtract the reflection from the original.

```lmx
z :double H[i][j] - H[j][i]
```

Wherever `i = j`, a value cancels itself. The diagonal therefore stays at zero. Gold marks the places where the difference is close to zero. What will happen to the other colours if you swap `m` and `n`?

Look for `spiral` and `chladni` in the [LMX Math source](../docs/com.mtk.map/lmx_commander/native/gui/math.lm2). The [Commander build script](../docs/com.mtk.map/lmx_commander/native/gui/math_seed.awk) expands these two matrix expressions into loops for the bootstrap translator.

<a id="demos"></a>
## Demonstrations

In the graphical version of [LMX Commander](commander.en.md#tools), press **Alt+Y** and choose **Applications → LMX Math**. Move the cursor over a name in the **Demonstrations** menu to preview the plot. Press **Enter** or type the menu item number. The demonstrations run without an agent connection.

The parameters appear to the left of the plot. Select one with **↑** or **↓**. Press **←** or **→** to change it by one step, or turn the mouse wheel over the number. To enter a value, press **Enter**, type the number and press **Enter** again. Either a point or a comma works as the decimal separator.

**Ctrl+Z** undoes the last change. **F2** restores the original values. Press **Esc** to return to the menu and **Esc** again to return to Commander.

[![Across the top are a parabola, a harmonograph and the Lorenz attractor. Below are Vogel’s sunflower, the Clifford attractor and a bifurcation diagram.](math-gallery.png)](math-gallery.png)

| Menu item | Experiment |
| --- | --- |
| **Parabola** | Pass two different parabolas through the same point. When does `y = 0` have just one root? |
| **Harmonograph** | Two damped sine waves move a pen horizontally and vertically. Set `γ = 0` and change the frequency `ω` from 2.01 to 2. Which value of `ω` makes the pen close the curve sooner? |
| **Lorenz** | Keep `σ = 10` and reduce `ρ` from 28 to 12. Each calculation starts at (1, 1, 1). Watch how the trajectory changes in the `xz` plane. |
| **Vogel’s sunflower** | Arrange 1,200 seeds on eight rays by changing just the angle of rotation. |
| **Clifford** | Each point determines the position of the next. Keep `β = 1.6` and turn the wheel one notch over `α`. How far did the bright folds move when the parameter changed by 0.01? |
| **Bifurcations** | Set the limits to `left = 3.82` and `right = 3.86`. Three distinct branches emerge among the scattered points. Find where each branch splits in two. |
| **[Spiral of squares](#spiral)** | Change the angle from 4° to −4°. What happens if you also set `q = 1`? |
| **[Chladni figures](#chladni)** | Find two distinct integers `m` and `n` from 1 to 16 that make both diagonals light up. |

<a id="sunflower"></a>
## Where did the spirals go?

Choose **Vogel’s sunflower**. Each new seed lies a little further from the centre than the previous one. The turn between seeds, `α`, is 137.50776°, an approximation to the golden angle.

Select `α`, press **Enter**, type `135` and press **Enter** again. Eight rays appear. Eight turns of 135° add up to 1,080°, exactly three revolutions. The ninth seed lies on the same ray as the first.

Now press **→** to add one tenth of a degree to the angle. After eight steps the difference is already 0.8°. Further from the centre the bend in each ray is more pronounced. Choose **F2 Start over** to return the seeds to their original positions.

<a id="parabola"></a>
## Two parabolas through one point

Return to **Demonstrations** and choose **Parabola**. The values of `h` and `k` beside the plot of `y = (x − h)² + k` are both zero. The point (2, 4) is already marked. Turn the wheel up one notch over `h`. The vertex moves to the right. The value of `y(2)` falls from four to one. Turn on **F3 Show previous** to see both positions of the curve.

How can we make the parabola pass through (2, 0)? Increase `h` by one more unit. The parabola touches the axis at the desired point. Now press **Ctrl+Z** in the variable list. Leave `h` as it is and decrease `k` by one. The parabola passes through the same point and crosses the axis again elsewhere.

<a id="program"></a>
## The program behind the picture

The formula appears below each plot. Look for `sunflower` in the [LMX Math source code](../docs/com.mtk.map/lmx_commander/native/gui/math.lm2). The distance of a seed from the centre is proportional to the [square root](operators/math.en.md#purpose-transcendental) of its number `n`. The angle of the seed is `φ = n × α`. [Cosine and sine](operators/math.en.md#purpose-trigonometry) turn [the angle and distance into coordinates](reading/elementary-functions.en.md#reading-content). At the end of each pass through the loop the program draws a dot. At the same point in `harmonograph`, it draws a line from the previous point to the new one.

<a id="experiments"></a>
## What else to plot in your own program

Choose a calculation from the [LMX operator reference](operators.en.md) and put the parameter you want to vary beside the plot. To compare results, keep the previous curve on screen and draw the new one in a different colour.

- **[Bézier curve](operators/math-linear--interpolation.en.md#family-bezier).** Fix the endpoints and drag one of the two control points. Draw tangents at both ends. Which tangent turns?
- **[Derivative of a spline](operators/math-spline.en.md#purpose-derivatives).** Mark points along the curve at equal increments of the parameter. Beside it, plot the magnitude of the derivative vector. Wider gaps between marks indicate [faster motion](reading/splines.en.md#reading-content).
- **[Integration over a polygon](operators/math-integrate.en.md#purpose-polygons).** Draw a square plate with a square cutout in one corner. For a uniform plate, the integrals of `x` and `y` divided by the area give the coordinates of the centre of mass. Enlarge the cutout until the centre of mass lies outside the plate.
- **[Fourier transform](operators/math-transform.en.md#scenario-kissfft-real-tone).** Add two sine waves at 100 and 102 Hz. Sample the signal 1,000 times a second. Display it alongside its [spectrum](reading/fourier.en.md#reading-content). Vary the duration of the recording from a quarter of a second to two seconds. When can you distinguish two peaks?
- **[Bessel function](operators/math.en.md#scenario-cephes-bessel-radial-node).** Colour a disc according to `math.j0(k * r)`, where `r` is the distance from the centre. Choose different colours for positive and negative values. Vary `k` and watch the [zeros of the function](reading/special-functions.en.md#reading-content) trace out rings.
- **[Solving differential equations](operators/math-ode.en.md#purpose-integration).** Plot the angle of a swinging pendulum against time. On a second plot, put the angle on the horizontal axis and angular velocity on the vertical axis. Add light damping and watch the [trajectory](reading/differential-equations.en.md#reading-content) change from a closed curve to a spiral.
- **[Fitting a line to data](operators/math-fit.en.md#scenario-more_science_fit_calibration_line).** Draw a vertical segment from each measurement to the line. Drag one point and watch the slope and the [sum of squared residuals](reading/optimization.en.md#reading-content) change.
- **[Kalman filter](operators/math-filter.en.md#purpose-processing).** Plot the measured positions of a moving object on a map alongside its estimated path. Increase the estimated sensor error and watch how much each [new measurement changes the prediction](reading/sensor-fusion.en.md#reading-content).
- **[Satellite orbit](operators/orbit.en.md#scenario-more_science_satellite_epoch_state).** The `orbit.getRV` method returns a satellite’s position and velocity. Vary the time in minutes since the [epoch of the orbital elements](reading/astronomy.en.md#reading-content). On a projection of the orbit, mark the satellite’s position with a dot and its velocity with an arrow.

<a id="agent"></a>
## Why here?

Set the interval on the bifurcation diagram to `3.82` through `3.86`. Each vertical line has its own value of `r`. Why are there several points on the same line?

Return to Commander and press **Alt+A** to open the [chat](chat.en.md#open). Give the formula and the limits of your interval in the question. For instance, “At `r = 3.84` I keep computing `x = r × x × (1 − x)`, starting at `x = 0.32`. Why do the same three numbers keep coming back?”
