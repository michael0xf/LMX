# LMX Math

Can you draw a spiral using only the straight sides of 96 squares? In the graphical version of [LMX Commander](commander.en.md#tools), choose **Alt+Y → LMX Math**, open **F11 Примеры** and press **7**. Use **[+]** or **F3** to expand the pane.

[![Spiral source and notes on the left, plot on the right](../docs/com.mtk.map/lmx_commander/lmx-commander-math.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-math.png)

[Spiral of squares](#spiral) · [Chladni figures](#chladni) · [Demonstrations](#demos) · [Sunflower](#sunflower) · [Parabola](#parabola) · [Program](#program) · [What else to plot](#experiments) · [Asking about a plot](#agent)

<a id="spiral"></a>
## How to twist a square into a spiral

[![The same scale factor with a turn of 0°, 4° or 45° at each step](math-spiral.png)](math-spiral.png)

Start with the middle picture. Each square turns through 4° and keeps 96.9% of the previous side length. In the first line of the IDE, change `4.0` to `0.0`, then back to `4.0`. Follow the same end of the turquoise side from one square to the next. Its path traces a spiral.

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

Press **F11**, then **8**. Leave `n :double 8.0` on the second line and edit `m` on the first. The pattern changes as `m` goes from 5 to 6 to 7. Why does one bright diagonal stay in place?

[![Nodal lines for m = 5, 6 and 7 with n fixed at 8](math-chladni.png)](math-chladni.png)

In this model, two waves fit along one edge of a square. The numbers `m` and `n` count their half-waves. Store the first wave in a column `u` and the second in a row `v`.

```lmx
u :[321][1]double
v :[1][321]double
H :[321][321]double
```

For each index `i` from 0 to 320, calculate two values.

```lmx
t :double 3.141592653589793 * i / 320.0
u[i][0] := c.cos(m * t)
v[0][i] := c.cos(n * t)
```

Multiply the column by the row. Each entry `H[i][j]` holds the product `u[i][0] * v[0][j]`. The full matrix contains 321 × 321 = 103,041 products.

```lmx
H := u [*] v
```

For one-dimensional vectors `u :[321]double` and `v :[321]double`, the same outer product is written `H := u [*: ()] v`. The empty parentheses keep the axes independent, pairing each element of the first vector with every element of the second.

Reflect the grid across its diagonal and subtract the reflection from the original.

```lmx
z :double H[i][j] - H[j][i]
```

When `i = j`, we subtract a number from itself. The difference is always zero along the diagonal. Gold marks the places where the difference is close to zero. What happens to the other colours if you swap `m` and `n`? Use a third number as an intermediate value. The two parameters must stay distinct.

Look for `spiral` and `chladni` in the [LMX Math source](../docs/com.mtk.map/lmx_commander/native/gui/math.lm2).

<a id="demos"></a>
## Demonstrations

Open **F11 Примеры** to choose from eight experiments. Click a title, use the arrow keys and **Enter**, or type a digit from **1** to **8**. **Esc** closes the menu. If you have edited the program, Math asks before replacing it with another example. Selecting an example replaces the text in the `Math.lmx` tab. Save any edits you want to keep with **F2** first.

[![Eight Math examples in the menu below the editor](../docs/com.mtk.map/lmx_commander/lmx-commander-math-menu.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-math-menu.png)

Edit the two parameters at the top of the program. You can use LMX expressions such as `α :double 45.0 * 3.0`. Use a decimal point for fractions. The plot updates as you type and keeps the last valid values while an expression is incomplete or out of range. **F12 Сначала** restores the original example.

The remaining lines compute a sample value. **F5** checks the syntax, **F9** runs the whole program and **F4** returns to the editor. The plot uses the two parameters at the top. Drag the cyan dividers to resize each area. In half-screen mode the editor and notes remain visible. **F3** brings back the plot.

[![Math editor and notes next to a file pane](../docs/com.mtk.map/lmx_commander/lmx-commander-math-half.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-math-half.png)

[![Across the top are a parabola, a harmonograph and the Lorenz attractor. Below are Vogel’s sunflower, the Clifford attractor and a bifurcation diagram.](math-gallery.png)](math-gallery.png)

| Number and menu label | Experiment |
| --- | --- |
| **1. Парабола (Parabola)** | Pass two different parabolas through the same point. When does `y = 0` have just one root? |
| **2. Гармониограф (Harmonograph)** | Two damped sine waves move a pen horizontally and vertically. Set `γ = 0` and change the frequency `ω` from 2.01 to 2. Which value of `ω` makes the pen close the curve sooner? |
| **3. Лоренц (Lorenz)** | Keep `σ = 10` and reduce `ρ` from 28 to 12. Each calculation starts at (1, 1, 1). Watch how the trajectory changes in the `xz` plane. |
| **4. Подсолнух Фогеля (Vogel’s sunflower)** | Arrange 1,200 seeds on eight rays by changing just the angle of rotation. |
| **5. Клиффорд (Clifford)** | Each point determines the position of the next. Keep `β = 1.6` and change `α` from −1.4 to −1.39 in the first line. How far did the bright folds move when the parameter changed by 0.01? |
| **6. Бифуркации (Bifurcations)** | Set the limits to `left = 3.82` and `right = 3.86`. Three distinct branches emerge among the scattered points. Find where each branch splits in two. |
| **[7. Спираль квадратов (Spiral of squares)](#spiral)** | Change the angle from 4° to −4°. What happens if you also set `q = 1`? |
| **[8. Фигуры Хладни (Chladni figures)](#chladni)** | Find two distinct integers `m` and `n` from 1 to 16 that make both diagonals light up. |

<a id="sunflower"></a>
## Where did the spirals go?

Choose **Vogel’s sunflower**. Each new seed lies a little further from the centre than the previous one. The turn between seeds, `α`, is 137.50776°, an approximation to the golden angle.

Set the first line to `α :double 135.0`. Eight rays appear. Eight turns of 135° add up to 1,080°, exactly three revolutions. The ninth seed lies on the same ray as the first.

Change the angle to `135.1`. After eight turns the difference is already 0.8°. Further from the centre the bend in each ray is more pronounced. Press **F12 Сначала** to return the seeds to their original positions.

<a id="parabola"></a>
## Two parabolas through one point

Press **F11**, then **1**. Both parameters of `y = (x − h)² + k` start at zero. The yellow marker stays at (2, 4). Change the first line to `h :double 1.0`. The vertex moves to the right and `y(2)` drops from four to one. Click **Сравнить** to see the previous curve in purple. This button appears after you change a parameter in the expanded pane.

How can we make the parabola pass through (2, 0)? With `h :double 2.0`, the parabola touches the axis at that point. Set `h :double 1.0` and `k :double -1.0`. The parabola now passes through the same point and crosses the axis again elsewhere.

<a id="program"></a>
## The program behind the picture

Look for `sunflower` in the [LMX Math source code](../docs/com.mtk.map/lmx_commander/native/gui/math.lm2). The distance of a seed from the centre is proportional to the [square root](operators/math.en.md#purpose-transcendental) of its number `n`. The angle of the seed is `φ = n × α`. [Cosine and sine](operators/math.en.md#purpose-trigonometry) turn [the angle and distance into coordinates](reading/elementary-functions.en.md#reading-content). At the end of each pass through the loop the program draws a dot. At the same point in `harmonograph`, it draws a line from the previous point to the new one.

<a id="experiments"></a>
## What else to plot in your own program

The following experiments are ideas for programs you can write using the [LMX operator reference](operators.en.md). The eight built-in demonstrations let you vary two numbers in a fixed formula.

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

In **6. Бифуркации**, set `left = 3.82` and `right = 3.86`. Each vertical line has its own value of `r`. The program starts at `x = 0.32`, skips the first 320 iterations and plots the next 160. Why do some lines show just three points?

Write down the formula and parameter values. Collapse the plot with **F3**, press **Esc**, then choose **Alt+Y → Чат**. Enter the question yourself in [chat](chat.en.md#open). For example, “At `r = 3.84` I keep computing `x = r × x × (1 − x)`, starting at `x = 0.32`. Why do the same three numbers keep coming back?”
