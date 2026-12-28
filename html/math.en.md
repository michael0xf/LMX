# LMX Math

How many spirals are there in a sunflower? One thing to consider is which way you count them. Reduce the angle between successive seeds by just two and a half degrees and the spirals disappear. Let us see what takes their place.

[Demonstrations](#demos) · [Sunflower](#sunflower) · [Parabola](#parabola) · [Program](#program) · [Asking about a plot](#agent)

<a id="demos"></a>
## Demonstrations

In the graphical version of [LMX Commander](commander.en.md#tools), press **Alt+Y** and choose **Applications → LMX Math**. The **Demonstrations** menu opens. Move the cursor down the list to preview each picture. Press **Enter** to run the selected program, or choose a demonstration by typing its number from **1** to **6**.

Two parameters appear to the left of the plot. Select one with **↑** or **↓**. Press **←** or **→** to change it by one step, or turn the mouse wheel over the number. To enter a value, press **Enter**, type the number and press **Enter** again. Either a point or a comma works as the decimal separator.

**Ctrl+Z** undoes the last change. **F2** restores both original values. Press **Esc** to return to the menu and **Esc** again to return to Commander.

[![Across the top are a parabola, a harmonograph and the Lorenz attractor. Below are Vogel’s sunflower, the Clifford attractor and a bifurcation diagram.](math-gallery.png)](math-gallery.png)

| Menu item | Something to try |
| --- | --- |
| **1. Parabola** | Pass two different parabolas through the same point. |
| **2. Harmonograph** | Two damped sine waves move a pen horizontally and vertically. Set `decay = 0` and change the frequency `b` from 2.01 to 2. How many lines remain? |
| **3. Lorenz attractor** | The plot traces the path of a point moving between two wings. Reduce `rho` from 28 to 12 and repeat the calculation from the same starting point. |
| **4. Vogel’s sunflower** | Arrange 1,200 seeds on eight rays by changing a single number. |
| **5. Clifford attractor** | Each point determines the position of the next. Turn the wheel over `a` in increments of 0.01 and see how the bright folds shift. |
| **6. Bifurcation diagram** | Each vertical slice shows the values produced by repeated application of the same formula. Set the limits to `left = 3.82` and `right = 3.86`. Three distinct branches emerge among the scattered points. |

<a id="sunflower"></a>
## Where did the spirals go?

Choose the fourth picture. Each new seed lies a little further from the centre than the previous one. The turn between seeds, `angle`, is 137.50776°, an approximation to the golden angle.

Select `angle`, press **Enter**, type `135` and press **Enter** again. Eight rays appear. Eight turns of 135° add up to 1,080°, exactly three revolutions. The ninth seed lies on the same ray as the first.

Now press **→** to add one tenth of a degree to the angle. After eight steps the difference is already 0.8°. Further from the centre the bend in each ray is more pronounced. Choose **F2 Start over** to return the seeds to their original positions.

<a id="parabola"></a>
## Two parabolas through one point

Return to **Demonstrations** and choose the first item. The values of `h` and `k` beside the plot of `y = (x − h)² + k` are both zero. The point (2, 4) is already marked. Turn the wheel up one notch over `h`. The vertex moves to the right. The value of `y(2)` falls from four to one. Turn on **F3 Show previous** to see both positions of the curve.

How can we make the parabola pass through (2, 0)? Increase `h` by one more unit. The parabola touches the axis at the desired point. Now press **Ctrl+Z** in the variable list. Leave `h` as it is and decrease `k` by one. The parabola passes through the same point and crosses the axis again elsewhere.

<a id="program"></a>
## The program behind the picture

The formula appears below each plot. In the sunflower, `n` is the number of the seed. Its square root gives the distance from the centre. Multiplying `n` by `angle` gives the angle of rotation. Look for `sunflower` in the [LMX Math source code](../docs/com.mtk.map/lmx_commander/native/gui/math.lm2). At the end of each pass through the loop the program draws a dot. At the same point in the harmonograph program, it draws a line from the previous point to the new one.

<a id="agent"></a>
## Why here?

Set the interval on the bifurcation diagram to `3.82` through `3.86`. Each vertical line has its own value of `r`. Why are there several points on the same line?

Return to Commander and press **Alt+A** to open the [chat](chat.en.md#open). Give the formula and the limits of your interval in the question. For instance, “At `r = 3.84` I keep computing `x = r × x × (1 − x)`, starting at `x = 0.32`. Why do the same three numbers keep coming back?”

All six demonstrations run without an agent connection.
