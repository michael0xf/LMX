# LMX Math

Can you draw a spiral using only the straight sides of 96 squares? In the graphical version of [LMX Commander](commander.en.md#tools), choose **Alt+Y → LMX Math**, open **F11 Примеры** and press **7**. Use **[+]** or **F3** to expand the pane.

[![Spiral source and notes on the left, plot on the right](../docs/com.mtk.map/lmx_commander/lmx-commander-math.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-math.png)

[Spiral of squares](#spiral) · [Chladni figures](#chladni) · [Demonstrations](#demos) · [Sunflower](#sunflower) · [Parabola](#parabola) · [Program](#program) · [What else to plot](#experiments) · [Asking about a plot](#agent)

<a id="spiral"></a>
## How to twist a square into a spiral

[![The same scale factor with a turn of 0°, 4° or 45° at each step](math-spiral.png)](math-spiral.png)

Find `α :double 4.0` in the [spiral program](../docs/com.mtk.map/lmx_commander/native/gui/math/spiral.lmx) and change the angle to `0.0`. The squares line up. Restore `4.0` and follow the end of the turquoise side. Each step turns this point through 4° and brings it 3.1% closer to the centre.

One vertex `(x, y)` determines the whole square when its centre is at the origin. A quarter turn gives the next vertex `(−y, x)`. This line of code joins the two.

```lmx
line\draw(x y (-y) x 0x50EACB)
```

Four segments complete the square. To find the first vertex of the next square, convert the angle to radians and multiply its cosine and sine by the scale factor `q`.

```lmx
t :double α * 3.141592653589793 / 180.0
a :double q * cos(t)
b :double q * sin(t)
```

Each pass through the loop uses both old coordinates to compute the new ones. The temporary `nx` keeps the old `x` available until the program has calculated `y`.

```lmx
nx :double a * x - b * y
y := b * x + a * y
x := nx
```

Set `α :double 45.0`. Why do the sides become parallel to the sides of the first square every two steps?

<a id="chladni"></a>
## Where will the sand settle?

Sprinkle sand on a thin vibrating plate. The grains move away from places that shake the most and collect along lines that stay still. The resulting patterns are called Chladni figures.

Press **F11**, then **8**. In the [Chladni program](../docs/com.mtk.map/lmx_commander/native/gui/math/chladni.lmx), keep `n :double 8.0` and change `m`. Values of 5, 6 and 7 produce different patterns. Why does one bright diagonal always stay in place?

[![Nodal lines for m = 5, 6 and 7 with n fixed at 8](math-chladni.png)](math-chladni.png)

The numbers `m` and `n` give the number of half waves along an edge of the plate. For each column in a 321 × 321 grid, the program calculates two cosines once.

```lmx
u :double π * i / 320.0
a :double cos(m * u)
b :double cos(n * u)
```

The inner loop changes the height. At each point the program subtracts one product from the other.

```lmx
v :double π * j / 320.0
z :double a * cos(n * v)
z := z - b * cos(m * v)
```

Along the diagonal, `u` and `v` coincide. The two products are equal, so the difference is zero. The program marks these places in gold. What happens to the other colours when you swap `m` and `n`?

<a id="demos"></a>
## Demonstrations

Press **F11 Примеры** and choose a program with the mouse, a number key from **1** to **8**, or the arrow keys and **Enter**. **Esc** closes the menu. The `Math.lmx` tab opens the full source of the example. Math asks before replacing unsaved edits when you switch examples. Press **F2** to save your work.

[![Eight Math examples in the menu below the editor](../docs/com.mtk.map/lmx_commander/lmx-commander-math-menu.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-math-menu.png)

Edit numbers, formulas, loop bounds and colours in the [IDE](ide.en.md#open). In the expanded pane the plot on the right updates as you type. The last successful plot stays visible while an edit is incomplete or the program cannot draw a new plot. **F12 Сначала** restores the original source.

Drag the cyan dividers to resize the panes. In half-screen mode you see the editor and the notes below it. **F3** expands the pane and brings back the plot. [How the program runs](#program).

[![Math editor and notes next to a file pane](../docs/com.mtk.map/lmx_commander/lmx-commander-math-half.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-math-half.png)

[![Across the top are a parabola, a harmonograph and the Lorenz attractor. Below are Vogel’s sunflower, the Clifford attractor and a bifurcation diagram.](math-gallery.png)](math-gallery.png)

| Example and full source | What to try |
| --- | --- |
| **[1. Парабола (Parabola)](../docs/com.mtk.map/lmx_commander/native/gui/math/parabola.lmx)** | [Fit two parabolas through one point](#parabola). Edit the formula itself and watch the value of `y(2)`. |
| **[2. Гармониограф (Harmonograph)](../docs/com.mtk.map/lmx_commander/native/gui/math/harmonograph.lmx)** | The factor `0.94 * exp(0.0 - γ * t)` controls damping. Set `γ :double 0.0` and change `ω` from 2.01 to 2. When does the pen return to the origin sooner? |
| **[3. Лоренц (Lorenz)](../docs/com.mtk.map/lmx_commander/native/gui/math/lorenz.lmx)** | Reduce `ρ` from 28 to 12. The program starts at (1, 1, 1), corrects each step using Heun’s method and plots the trajectory in the `xz` plane. |
| **[4. Подсолнух Фогеля (Vogel’s sunflower)](../docs/com.mtk.map/lmx_commander/native/gui/math/sunflower.lmx)** | [Arrange 1,200 seeds on eight rays](#sunflower) by changing just the angle of rotation. |
| **[5. Клиффорд (Clifford)](../docs/com.mtk.map/lmx_commander/native/gui/math/clifford.lmx)** | Both new coordinates depend on the previous point. Change `α :double -1.4` to `α :double -1.39`. How far did the bright folds shift? |
| **[6. Бифуркации (Bifurcations)](../docs/com.mtk.map/lmx_commander/native/gui/math/bifurcation.lmx)** | Set `left :double 3.82` and `right :double 3.86`. Find where each of the three branches splits in two. |
| **[7. Спираль квадратов (Spiral of squares)](../docs/com.mtk.map/lmx_commander/native/gui/math/spiral.lmx)** | [Change the angle](#spiral) from 4° to −4°. What happens if you also set `q :double 1.0`? |
| **[8. Фигуры Хладни (Chladni figures)](../docs/com.mtk.map/lmx_commander/native/gui/math/chladni.lmx)** | Find two different integers `m` and `n` from 1 to 16 that [light up both diagonals](#chladni). |

<a id="sunflower"></a>
## Where did the spirals go?

Choose **Vogel’s sunflower**. Each new seed lies a little further from the centre than the previous one. The turn between seeds, `α`, is 137.50776°, an approximation to the golden angle.

Set the angle to `α :double 135.0`. Eight rays appear. Eight turns of 135° add up to 1,080°, exactly three revolutions. The ninth seed lies on the same ray as the first.

Change the angle to `135.1`. After eight turns the difference is already 0.8°. Further from the centre the bend in each ray is more pronounced. Press **F12 Сначала** to return the seeds to their original positions.

<a id="parabola"></a>
## Two parabolas through one point

Press **F11**, then **1**. The yellow marker stays at (2, 4). Set `h :double 1.0`. The vertex moves to the right and `y(2)` drops from four to one. In the expanded pane click **Сравнить** to see the previous curve, then **Скрыть** to hide it.

How can we make the parabola pass through (2, 0)? With `h :double 2.0`, the parabola touches the axis at that point. Set `h :double 1.0` and `k :double -1.0`. The parabola now passes through the same point and crosses the axis again elsewhere.

Press **F12** and change one line in the loop.

```lmx
y :double 2.0 * (x - h) * (x - h) + k
```

The curve narrows and `y(2)` changes from 4 to 8. At `j = 700` the program reaches `x = 2`. At that instant `note\show(y)` reports the very value the program uses to plot the point on the curve.

<a id="program"></a>
## How the source becomes a plot

In the [Math window code](../docs/com.mtk.map/lmx_commander/native/gui/math.lm2), `include: "plot.lm2"` brings in the [Plot module](../docs/com.mtk.map/lmx_commander/native/gui/plot.lm2). Each example uses `import: @Plot` to access its methods. After a short pause in typing, Math sends the whole tab to the regular LMX interpreter. Formulas can use [registered operators](LMX_semantics.en.md#operand-receiver). For example, multiply two matrices with `a [*] b` and pass coordinates from the result to `dot\draw`. When a program adds an operator to `sys.operators`, it affects the next text the program reads through `sys.fromLmx`. Each edit starts a fresh run.

Both axes run from −1 to 1, with `y` increasing upwards. In the sunflower the distance from the centre is proportional to the [square root](operators/math.en.md#purpose-transcendental) of the seed number. [Cosine and sine](operators/math.en.md#purpose-trigonometry) convert [the angle and distance into coordinates](reading/elementary-functions.en.md#reading-content).

```lmx
x :double r * cos(φ)
y :double r * sin(φ)
dot\draw(x y size ink)
```

The last two arguments set the size and colour of the dot. At size zero each new dot adds to the brightness of a pixel. That is how the bright folds appear in the Clifford example. In the harmonograph, `line\draw(x y nx ny 0x68E5CE)` connects the previous point to the new one.

**The Math tab runs unsaved code.** A new edit stops the previous run. Press **F8 Стоп** to stop it yourself. Actions already performed, such as writing a file, persist. Use the regular IDE to inspect unfamiliar code. **F5** checks syntax, **F9** runs the program with console output and **F4** returns to the editor.

<a id="experiments"></a>
## What else to plot in your own program

The following experiments are ideas for programs you can write using the [LMX operator reference](operators.en.md).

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

In **6. Бифуркации**, set `left :double 3.82` and `right :double 3.86`. Each vertical line has its own value of `r`. The program starts at `y :double 0.32`, skips the first 320 iterations and plots the next 160. Why do some lines show just three points?

Write down the formula and parameter values. Collapse the plot with **F3**, press **Esc**, then choose **Alt+Y → Чат**. Enter the question yourself in [chat](chat.en.md#open). For example, “At `r :double 3.84` I keep computing `y := r * y * (1.0 - y)`, starting at `y :double 0.32`. Why do the same three numbers keep coming back?”
