# LMX Paint

Use LMX Paint to resize an image, extend or crop its canvas, and edit individual pixels under a magnifier. One panel shows the image at actual size and the other shows a magnified detail. You can draw in either panel.

[Image size](#size) · [Canvas size](#canvas) · [Editing under the magnifier](#lens) · [Colour and opacity](#colour) · [Saving](#save) · [Agent chat](#agent)

In the graphical edition of [LMX Commander](commander.en.md#view), select an image file and press **F4**. If you opened the image with **F3**, press **F4** in the viewer. You can also open Paint from [LMX Tools](read.html?doc=tools&lang=en#applications) with **Alt+Y → Applications → LMX Paint**.

<a id="size"></a>
## Resizing the image

Suppose you have a 16 × 16 pixel icon with a blue border one pixel thick. A button needs a 32 × 32 pixel icon. Should the border get thicker too?

If so, choose **Image**, lock the proportions and enter a width of 32 pixels. Paint calculates the height for you. To change the proportions, set the width and height independently.

Doubling both dimensions turns each pixel into a 2 × 2 square of the same colour. The blue border is now two pixels thick. The canvas grows with the image. It is the entire rectangular area that Paint saves to the file.

<a id="canvas"></a>
## Resizing the canvas

Start with the same 16 × 16 icon. If you have already enlarged it, press **Ctrl+Z** to undo the change. Now choose **Canvas** and enter the same dimensions, 32 × 32 pixels. The icon stays at 16 × 16 and the border stays one pixel thick.

Choose one of nine positions to anchor the image. The centre position gives the icon a transparent margin of eight pixels on every side. Anchor the bottom right corner to put all the extra space above the icon and to its left.

Shrinking the canvas crops anything outside its new edges. Check the proposed edges before confirming.

To shrink the icon while keeping the canvas dimensions, choose **Image → Keep canvas size**. The same nine positions let you place the smaller icon.

<a id="lens"></a>
## Editing under the magnifier

Suppose the blue border on the right of the 16 × 16 icon has a one-pixel gap. Point at the gap in the actual-size view. The magnifier in the other panel centres on it.

Turn the wheel over the magnifier. At eight times magnification, one image pixel occupies an 8 × 8 square on screen. The icon itself is still 16 × 16 pixels.

1. Move the pointer into the magnifier. The area stays put while the marker on the actual-size icon follows the pointer.
2. Right-click a blue pixel beside the gap to pick up its colour.
3. Left-click the gap to fill it. Look at the other panel to see whether the border is even.

You can also use the arrow keys with **Pick colour** and **Set pixel**. Each keypress moves the marker by one image pixel at any magnification. The top left pixel is at (0, 0). The bottom right pixel of our icon is at (15, 15).

<a id="colour"></a>
## Colour and opacity

The status line shows the colour under the pointer alongside the selected colour. The four **RGBA** values give the red, green and blue components and the opacity. You can edit each value separately from 0 to 255.

Pick the blue of the border, reduce **A** from 255 to 128 and set a pixel. It becomes translucent. Clicking again leaves the value at 128. Set it to zero and the pixel becomes transparent, retaining its three colour components. The chequered background appears only on screen.

<a id="save"></a>
## Saving an image

Press **Ctrl+Z** to undo the last edit, including a change to the image or canvas size. To save your work, press **F2** and check the filename.

Paint writes a PNG with eight bits per channel. If the original uses another format, has greater colour depth or contains several frames, Paint offers to save the current frame as a separate PNG. If another program has changed the original, save your copy separately.

**Esc** takes you back to the viewer or the file list from which you opened Paint.

<a id="agent"></a>
## What changed at the edge?

Mark a pixel on the border and press **Alt+A**. [Agent chat](chat.en.md#open) takes the place of the magnifier. Check the coordinates and colour under **What the agent sees**. You might ask why the pixel is still invisible after you changed its colour from blue to red. The fourth number will tell you. The proposed colour appears beside the previous one. Press **Esc** to return to the previous magnification.
