# LMX Paint

Select a 16 × 16 icon in [LMX Commander](commander.en.md#view) and press **F4**. One panel shows the icon at its actual size. The other gives you a magnified view. Touch up a single pixel under the magnifier and glance across at the icon to judge the result.

[Magnifier](#lens) · [Colour](#colour) · [Dimensions](#size) · [Saving](#save) · [Agent](#agent)

<a id="lens"></a>
## Two views of the same picture

Press **F3** to view an image. If you spot something you would like to change, press **F4** right there. You can also select the file in the graphical window and choose **Alt+Y → Applications → LMX Paint**.

Point at a detail in the full-size image. The magnifier centres on it. Move the pointer into the other panel. The magnified area stays put, and the marker on the original follows your movements under the magnifier.

Turn the wheel over the magnifier to change the scale. The arrow keys move the marker one pixel at a time at any scale. The top left pixel is at (0, 0). The bottom right pixel of our icon is at (15, 15).

<a id="colour"></a>
## Copying a colour

Right-click a sample, then left-click the pixel you want to change. You can pick the colour in one panel and apply it in the other. The keyboard commands are **Pick colour** and **Set pixel**. Press **Ctrl+Z** to undo the last change.

The status line shows the colour under the pointer alongside the selected colour. The four **RGBA** values give the red, green and blue components and the opacity. Each takes a value from 0 to 255.

Pick a colour from the edge of the icon and reduce **A** from 255 to 128. Set a pixel. However many times you click it, the value stays at 128. Set it to zero and the pixel becomes transparent, retaining its three colour components. The chequered background appears only on screen.

<a id="size"></a>
## Image or canvas?

Suppose you have a space of 32 × 32 pixels for the same icon.

| Command | Result |
| --- | --- |
| **Image** | Doubling both dimensions turns each pixel into a 2 × 2 square. With proportions locked, entering the width is enough. |
| **Canvas** | The icon still occupies 16 × 16 pixels. The extra space is transparent. |

Use the nine squares to choose which part stays in place. The centre square gives you an eight-pixel margin all round. Choose the bottom right square to put all the extra space above the icon and to its left. Reducing the canvas crops the image. Check the proposed edges before confirming.

The same nine positions are available when resizing the image with **Keep canvas size** selected.

<a id="save"></a>
## Saving an image

Press **F2** and check the filename. Paint writes a PNG with eight bits per channel. If the original uses another format, has greater colour depth or contains several frames, Paint offers to save the frame on display under a different name. If another program has changed the original, save your copy separately.

**Esc** takes you back to the viewer or the file list from which you opened Paint.

<a id="agent"></a>
## What changed at the edge?

Mark a pixel on the outline and press **Alt+A**. The [chat](chat.en.md) takes the place of the magnifier. Check the coordinates and colour under **What the agent sees**. You might ask why the pixel is still invisible after you changed its colour from blue to red. The fourth number will tell you. A proposed colour appears beside the previous one. Close the chat and the magnifier returns to the same spot.
