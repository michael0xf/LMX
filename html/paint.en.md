# LMX Paint

Use LMX Paint to resize an image, extend or crop its canvas, and edit individual pixels under a magnifier. The left panel shows the image at actual size. The right panel shows a magnified detail. You can draw in either panel.

[Image size](#size) · [Canvas size](#canvas) · [Editing under the magnifier](#lens) · [Colour and opacity](#colour) · [Converting images](#save) · [GIF](#gif) · [PDF and TIFF pages](#pages) · [Asking the agent](#agent)

In the graphical edition of [LMX Commander](commander.en.md#view), select a local image or PDF and press **F4**. If you opened the image with **F3**, press **F4** in the viewer.

To start a new drawing, select a directory and choose [**Alt+Y → Applications → LMX Paint**](read.html?doc=tools&lang=en#applications). This opens a transparent 256 × 256 canvas. If you select an image instead, the same command opens it.

<a id="size"></a>
## Resizing the image

Suppose you have a 16 × 16 pixel icon with a blue border one pixel thick. A button needs a 32 × 32 pixel icon. Should the border get thicker too?

If so, press **F5 (Image)**, enter `32` and press **Enter**. A single number sets the width. Paint calculates the height to preserve the proportions. To change the proportions, type the width and height separated by a space, for example `32 24`.

Doubling both dimensions turns each pixel into a 2 × 2 square of the same colour. The blue border is now two pixels thick. The canvas grows with the image. It is the entire rectangular area that Paint saves to the file.

<a id="canvas"></a>
## Resizing the canvas

If you have already enlarged the icon, press **Ctrl+Z** to undo the change. Now press **F6 (Canvas)**, enter `32 32` and press **Enter**. The icon stays at 16 × 16 and the border stays one pixel thick.

By default Paint centres the icon with a transparent margin of eight pixels on each side. To choose another of the nine anchor positions, use the arrow keys before confirming. For example, **↓** and **→** anchor the icon in the bottom right corner, leaving the extra space above and to the left.

Shrinking the canvas crops anything outside its new edges. To shrink the icon while keeping the canvas dimensions, press **F5**, enter the new image size and press **Tab**. Use the arrow keys to position the image and press **Enter**.

<a id="lens"></a>
## Editing under the magnifier

Suppose the right side of the blue border has a one-pixel gap. Point at the gap in the left panel. The magnifier in the right panel centres on it.

1. Move the pointer into the magnifier. The area stays put while the marker on the actual-size icon follows the pointer.
2. Right-click a blue pixel beside the gap to pick up its colour.
3. Left-click the gap to fill it. Look at the other panel to see whether the border is even.

Turn the mouse wheel or press **PgUp** and **PgDn** to change the magnification. At eight times magnification, one image pixel occupies an 8 × 8 square on screen. The image dimensions stay the same. To pan a large image, drag with the middle mouse button in the left panel.

Each press of an arrow key moves the marker by one image pixel at any magnification. Press **F8** to pick up the colour under the marker and **F9** to set the pixel. The top left pixel is at (0, 0). The bottom right pixel of a 16 × 16 icon is at (15, 15).

<a id="colour"></a>
## Colour and opacity

The status line shows the coordinates, the colour under the pointer and the brush colour. Press **F7 (RGBA)** and enter four numbers from 0 to 255 separated by spaces. They give the red, green and blue components and the opacity.

For example, enter `0 0 255 128`, press **Enter** and set a pixel. It becomes translucent blue. Clicking again leaves the opacity at 128. Set it to zero and the pixel becomes transparent, retaining its three colour components. The chequered background appears only on screen.

<a id="save"></a>
## Converting images

Press **F4**, then **F2**. Type a filename with the desired extension, or change the extension with **Tab** or **← →**. To convert `photo.jpg` to WebP, enter `photo.webp` and press **Enter**. You can convert the image without editing it first.

Paint saves a copy in the same directory. If the name is taken, choose another. The suggested name for `photo.jpg` is `photo-paint.png`. **Ctrl+Z** undoes the last edit, including changes to the image or canvas size.

Paint reads and writes the following formats.

- **PNG, WebP, BMP, TGA, QOI and PAM** support colour images with transparency. Paint writes lossless WebP.
- **JPEG** loses detail when recompressed. Paint copies an unchanged JPEG as is. When converting to JPEG, transparent areas appear on a white background.
- **GIF** uses a palette of up to 256 colours. In 230-r1 Paint opens and saves [all GIF frames](#gif). WebP and GIF in 229-r3 are limited to the first frame.
- **ICO** opens at the largest available size. To save an icon, use a canvas of up to 256 × 256 pixels.
- **PBM** stores black and white, **PGM** stores greyscale, and **PPM** and **PNM** output colour without transparency.
- **PSD** opens and saves as a single flattened image. **HDR** uses the editor’s precision of eight bits per colour channel.
- **SVG** can contain a single embedded JPEG, PNG, GIF, WebP or BMP. Paint extracts the image at its original size. When saving an SVG, Paint embeds the original JPEG or a PNG.

<a id="gif"></a>
## Making a GIF animation

In the **230-r1** window edition select a picture and press **F4**. To start with a blank canvas, choose **Alt+Y → LMX Paint** on a directory. Inside Paint, **F3** switches between drawing and frame controls. Each frame has its own delay, displayed in milliseconds next to the frame number.

1. Draw a dot. Press **F3**, then **Insert** to put a copy after the current frame.
2. Press **F3** to draw a second dot. Both frames retain the first dot. **Ctrl+Z** undoes the last drawing operation until you switch frames.
3. Press **F3**, then **F4** and enter `25`. That means 25 hundredths of a second, or 250 ms. Press **Enter**.
4. **←** and **→** select a frame, **↑** and **↓** move it. **Delete** removes the current frame while at least one other frame remains. Press **Space** to play and again to pause.
5. Press **F2**, give the copy a new name ending in `.gif` and press **Enter**. Press **Esc** twice, select the copy and reopen it with **F4** to check it.

To export a single frame, select it, press **F2** and use **Tab** to change .gif to .png. Only the selected frame is saved as RGBA8. The animation edits remain pending until you save the GIF separately.

All frames share the same canvas. You can resize it while there is only one frame. The limits are 512 frames, 128 MiB of uncompressed frames and a 64 MiB file. GIF uses fully transparent or opaque pixels. Export recalculates the palette and loops the animation.

<a id="pages"></a>
## PDF and TIFF pages

To put a photo in a PDF, open `photo.jpg` with **F4**, press **F2** and enter `photo.pdf`. Open the new PDF and save `copy.jpg` the same way. If you leave the image unchanged, the copy of an RGB or greyscale JPEG matches the original byte for byte, including its metadata.

For other images, Paint creates a single-page PDF with lossless compression. Transparent areas appear on a white background.

To extract a scan from the second page of `plan.pdf`, open the file with **F3**, press **PgDn**, then **F4** and **F2**. Paint suggests `plan-p2.png`. If the scan is a JPEG, use the `.jpg` extension to save it without recompression. Press **Esc** to return to the viewer and **PgUp** to go back one page.

Paint extracts a single raster image from the selected page. The pixel dimensions are independent of the page margins and the scale of the image on the page. Use **PgUp** and **PgDn** to skip pages with text, vector graphics or multiple images.

Select a page of a multipage TIFF in the same way. The copy contains just the selected page. Paint writes TIFF with lossless Deflate compression. JPEG-compressed TIFF is unsupported.

Commander includes everything needed to extract embedded images from PDF and SVG files.

**Esc** takes you back to the viewer or file list. If you have unsaved changes, press **Y** to discard them or **Esc** to return to the drawing.

<a id="agent"></a>
## Why is the pixel invisible?

Note the coordinates and the four RGBA values under the marker. Save your drawing and return to the file list with **Esc**. Press **Alt+A** and include the values in your [question to the agent](chat.en.md#question). For example, “The pixel at (15, 8) has RGBA 255 0 0 0. Why do I see a chequered background instead of red?”
