# graphics:nanojpeg — method reference

Pinned source version: `1.3.6 (2026-11-03), SVN r21`. License: MIT.

<a id="example"></a>
## LMX example · `njGetWidth`

After `njInit`, decode a 16 × 8 JPEG successfully. Find the horizontal boundary between the two halves.

```lm2
ImageCentre:
    return: int
    run:
        int: width image\nanojpeg\njGetWidth()
        return: width / 2
```

The decoder reports a width of 16. The right half starts at zero-based column 8.

[`njGetWidth`](#method-capi_ce856e10ad48ded1)

## Practical examples

- [Decode a grey JPEG image](#scenario-more_systems_jpeg_gray)

## Function examples

[`njGetHeight`](#worked-capi_37f50cffca86a3bb)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_1fe68c07d348c766"></a>
## `njDecode`

njDecode: Decode a JPEG image. Decodes a memory dump of a JPEG file into internal buffers. Parameters: jpeg = The pointer to the memory dump. size = The size of the JPEG file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jpeg` | `const_void_ptr` | Encoded JPEG input data. † |
| `size` | `const_int` | Length of the encoded JPEG data in bytes. † |

**LMX result type:** `nj_result_t`.

```c
nj_result_t njDecode ( const void * jpeg , const int size )
```

**Result:** The error code in case of failure, or NJ_OK (zero) on success.

**Call shape [`njDecode`](../image.lm2#L73196):**

```lm2
image\nanojpeg\njDecode(input_jpeg input_size)
```

**C implementation:** [nanojpeg.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-881)

Source: [nanojpeg.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L132) · [nanojpeg.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_7ebc52cc054eafed"></a>
## `njDone`

njDone: Uninitialize NanoJPEG. Resets NanoJPEG's internal state and frees all memory that has been allocated at run-time by NanoJPEG. It is still possible to decode another image after a njDone() call.

### Arguments

No arguments.

```c
void njDone ( void )
```

**Native result:** `void`.

**Call shape [`njDone`](../image.lm2#L73259):**

```lm2
image\nanojpeg\njDone()
```

**C implementation:** [nanojpeg.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-873)

Source: [nanojpeg.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L167) · [nanojpeg.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_37f50cffca86a3bb"></a>
## `njGetHeight`

njGetHeight: Return the height (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetHeight() is undefined.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njGetHeight ( void )
```

**Native result:** `int`.

**Call shape [`njGetHeight`](../image.lm2#L73217):**

```lm2
image\nanojpeg\njGetHeight()
```

<a id="worked-capi_37f50cffca86a3bb"></a>
**LMX example · `njGetHeight`**

Compare the result of `njGetHeight` with a threshold of 16, including the boundary.

```lm2
int: measured image\nanojpeg\njGetHeight()
int: atLeast16 measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [nanojpeg.c:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-912)

Source: [nanojpeg.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L144) · [nanojpeg.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_837502caa5cd4d3b"></a>
## `njGetImage`

njGetImage: Returns the decoded image data. Returns a pointer to the most recently image. The memory layout it byte- oriented, top-down, without any padding between lines. Pixels of color images will be stored as three consecutive bytes for the red, green and blue channels. This data format is thus compatible with the PGM or PPM file formats and the OpenGL texture formats GL_LUMINANCE8 or GL_RGB8. If njDecode() failed, the result of njGetImage() is undefined.

### Arguments

No arguments.

**LMX result type:** `@uchar`.

```c
unsigned char * njGetImage ( void )
```

**Native result:** `unsigned char *`.

**Call shape [`njGetImage`](../image.lm2#L73250):**

```lm2
image\nanojpeg\njGetImage()
```

**C implementation:** [nanojpeg.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-914)

Source: [nanojpeg.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L153) · [nanojpeg.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_6f2a7ce8bcc9359a"></a>
## `njGetImageSize`

njGetImageSize: Returns the size (in bytes) of the image data returned by njGetImage(). If njDecode() failed, the result of njGetImageSize() is undefined.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njGetImageSize ( void )
```

**Native result:** `int`.

**Call shape [`njGetImageSize`](../image.lm2#L73224):**

```lm2
image\nanojpeg\njGetImageSize()
```

**C implementation:** [nanojpeg.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-915)

Source: [nanojpeg.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L162) · [nanojpeg.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_ce856e10ad48ded1"></a>
## `njGetWidth`

njGetWidth: Return the width (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetWidth() is undefined.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njGetWidth ( void )
```

**Native result:** `int`.

**Call shape [`njGetWidth`](../image.lm2#L73231):**

```lm2
image\nanojpeg\njGetWidth()
```

**C implementation:** [nanojpeg.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-911)

Source: [nanojpeg.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L140) · [nanojpeg.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_c0e83c8c0708b7a8"></a>
## `njInit`

njInit: Initialize NanoJPEG. For safety reasons, this should be called at least one time before using using any of the other NanoJPEG functions.

### Arguments

No arguments.

```c
void njInit ( void )
```

**Native result:** `void`.

**Call shape [`njInit`](../image.lm2#L73266):**

```lm2
image\nanojpeg\njInit()
```

**C implementation:** [nanojpeg.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-869)

Source: [nanojpeg.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L127) · [nanojpeg.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

<a id="scenario-more_systems_jpeg_gray"></a>
**Decode a grey JPEG image**

Decode an 8 × 8 JPEG of constant intensity 128 from memory. A greyscale image produces one output byte per pixel.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_nanojpeg.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsJpegGray:
    return: int
    run:
        image\nanojpeg\njInit()
        Standard\assert(image\nanojpeg\njDecode(@SystemsFixtures\jpeg[0] length(SystemsFixtures\jpeg)) = NanojpegNative\NJ_OK())
        Standard\assert(image\nanojpeg\njGetWidth() = 8 && image\nanojpeg\njGetHeight() = 8 && image\nanojpeg\njIsColor() = 0)
        Standard\assert(image\nanojpeg\njGetImageSize() = 64)
        @uchar: pixels image\nanojpeg\njGetImage()
        Standard\assert(pixels != 0)
        int: i 0
        while: i < 64
            Standard\assert(pixels[i] = 128)
            i += 1
        image\nanojpeg\njDone()
        Standard\puts("JPEG: 8x8 grey, all pixels = 128")
        return: 0
```

The output contains 64 bytes, all equal to 128. Finishing releases the decoder’s internal image.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.lm3&lang=en&ref=main#line-1)


<a id="method-capi_782971db28315e2c"></a>
## `njIsColor`

njIsColor: Return 1 if the most recently decoded image is a color image (RGB) or 0 if it is a grayscale image. If njDecode() failed, the result of njGetWidth() is undefined.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njIsColor ( void )
```

**Native result:** `int`.

**Call shape [`njIsColor`](../image.lm2#L73238):**

```lm2
image\nanojpeg\njIsColor()
```

**C implementation:** [nanojpeg.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-913)

Source: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)
