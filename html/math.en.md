# LMX Math

How many spirals are there in a sunflower? One thing to consider is which way you count them. Reduce the angle between successive seeds by just two and a half degrees and the spirals disappear. Let us see what takes their place.

[Demonstrations](#demos) · [Sunflower](#sunflower) · [Parabola](#parabola) · [Program](#program) · [Asking about a plot](#agent)

<a id="demos"></a>
## Demonstrations

In [LMX Commander](commander.en.md#tools) press **Alt+Y** and choose **Applications → LMX Math**. The **Demonstrations** menu opens. Move the cursor down the list to preview each picture. Press **Enter** to run the selected program.

[![Across the top are a parabola, a harmonograph and the Lorenz attractor. Below are Vogel’s sunflower, the Clifford attractor and a bifurcation diagram.](math-gallery.png)](math-gallery.png)

| Menu item | Something to try |
| --- | --- |
| **1. Parabola** | Pass two different parabolas through the same point. |
| **2. Harmonograph** | Two damped sine waves move a pen horizontally and vertically. Set `decay = 0` and change the frequency `b` from 2.01 to 2. How many lines remain? |
| **3. Lorenz attractor** | Follow a point as it moves from one wing to the other. Reduce `rho` from 28 to 12 and repeat the calculation from the same starting point. |
| **4. Vogel’s sunflower** | Arrange 1,200 seeds on eight rays by changing a single number. |
| **5. Clifford attractor** | Each point determines the position of the next. Turn the wheel over `a` in increments of 0.01 and see how the bright folds shift. |
| **6. Bifurcation diagram** | Each vertical slice shows the values produced by repeated application of the same formula. Set the limits to `left = 3.82` and `right = 3.86`. Three distinct branches emerge among the scattered points. |

<a id="sunflower"></a>
## Where did the spirals go?

Choose the fourth picture. Each new seed lies a little further from the centre than the previous one. The turn between seeds, `angle`, is 137.50776°, an approximation to the golden angle.

Select the number, press **Enter** and enter 135. Eight rays appear. Eight turns of 135° add up to 1,080°, exactly three revolutions. The ninth seed lies on the same ray as the first.

Now add one tenth of a degree to the angle. After eight steps the difference is already 0.8°. Further from the centre the bend in each ray is more pronounced. Choose **Start over** to return the seeds to their original positions.

<a id="parabola"></a>
## Two parabolas through one point

Return to **Demonstrations** and choose the first item. The values of `h` and `k` beside the plot of `y = (x − h)² + k` are both zero. Mark the point (2, 4) and turn the wheel up one notch over `h`. The vertex moves to the right. On the marked vertical line the height falls to one. Turn on **Show previous** to see both positions of the curve.

How can we make the parabola pass through (2, 0)? Increase `h` by one more unit. The parabola touches the axis at the desired point. Now press **Ctrl+Z** in the variable list. Leave `h` as it is and decrease `k` by one. The parabola passes through the same point and crosses the axis again elsewhere.

<a id="program"></a>
## The program behind the picture

Press **F4**. The [LMX IDE editor](ide.en.md#values) opens in the other panel. Find the calculation of the coordinates. You can pin another variable beside the plot, save the program under a new name and change the formula itself. Press **Esc** in the editor to return to the conversation. Use **Open** to run your own program.

Two arrays of coordinates suffice to draw a picture. The harmonograph joins successive points, whereas the sunflower displays each point separately. Click a point to see its number and coordinates. The arrow keys take you through the points in the order the program calculated them.

<a id="agent"></a>
## Why here?

The [chat](chat.en.md) opens beside the plot automatically. Press **Alt+A** to return to it. Mark a branch of the bifurcation diagram and ask why the same value of `r` produces different numbers. **What the agent sees** shows the experiment, your selected point and the last change. Choose another branch and the same question will carry different coordinates.

All six demonstrations run without an agent connection.
