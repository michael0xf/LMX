# graphics:nanojpeg — method reference

Pinned source version: `1.3.6 (2026-11-03), SVN r21`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_1fe68c07d348c766"></a>
## `njDecode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jpeg` | `const_void_ptr` | Encoded JPEG input data. † |
| `size` | `const_int` | Length of the encoded JPEG data in bytes. † |

**LMX result type:** `nj_result_t`.

```c
nj_result_t njDecode ( const void * jpeg , const int size )
```

njDecode: Decode a JPEG image. Decodes a memory dump of a JPEG file into internal buffers. Parameters: jpeg = The pointer to the memory dump. size = The size of the JPEG file.

**Result:** The error code in case of failure, or NJ_OK (zero) on success.

**Call shape [`njDecode`](../image.lm2#L73196):**

```lm2
image\nanojpeg\njDecode(input_jpeg input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nanojpeg.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-881)

Source: [nanojpeg.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L132) · [nanojpeg.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_7ebc52cc054eafed"></a>
## `njDone`

### Arguments

No arguments.

```c
void njDone ( void )
```

njDone: Uninitialize NanoJPEG. Resets NanoJPEG's internal state and frees all memory that has been allocated at run-time by NanoJPEG. It is still possible to decode another image after a njDone() call.

**Native result:** `void`.

**Call shape [`njDone`](../image.lm2#L73259):**

```lm2
image\nanojpeg\njDone()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-873)

Source: [nanojpeg.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L167) · [nanojpeg.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_37f50cffca86a3bb"></a>
## `njGetHeight`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njGetHeight ( void )
```

njGetHeight: Return the height (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetHeight() is undefined.

**Native result:** `int`.

**Call shape [`njGetHeight`](../image.lm2#L73217):**

```lm2
image\nanojpeg\njGetHeight()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-912)

Source: [nanojpeg.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L144) · [nanojpeg.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_837502caa5cd4d3b"></a>
## `njGetImage`

### Arguments

No arguments.

**LMX result type:** `@uchar`.

```c
unsigned char * njGetImage ( void )
```

njGetImage: Returns the decoded image data. Returns a pointer to the most recently image. The memory layout it byte- oriented, top-down, without any padding between lines. Pixels of color images will be stored as three consecutive bytes for the red, green and blue channels. This data format is thus compatible with the PGM or PPM file formats and the OpenGL texture formats GL_LUMINANCE8 or GL_RGB8. If njDecode() failed, the result of njGetImage() is undefined.

**Native result:** `unsigned char *`.

**Call shape [`njGetImage`](../image.lm2#L73250):**

```lm2
image\nanojpeg\njGetImage()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-914)

Source: [nanojpeg.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L153) · [nanojpeg.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_6f2a7ce8bcc9359a"></a>
## `njGetImageSize`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njGetImageSize ( void )
```

njGetImageSize: Returns the size (in bytes) of the image data returned by njGetImage(). If njDecode() failed, the result of njGetImageSize() is undefined.

**Native result:** `int`.

**Call shape [`njGetImageSize`](../image.lm2#L73224):**

```lm2
image\nanojpeg\njGetImageSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-915)

Source: [nanojpeg.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L162) · [nanojpeg.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_ce856e10ad48ded1"></a>
## `njGetWidth`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njGetWidth ( void )
```

njGetWidth: Return the width (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetWidth() is undefined.

**Native result:** `int`.

**Call shape [`njGetWidth`](../image.lm2#L73231):**

```lm2
image\nanojpeg\njGetWidth()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-911)

Source: [nanojpeg.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L140) · [nanojpeg.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_c0e83c8c0708b7a8"></a>
## `njInit`

### Arguments

No arguments.

```c
void njInit ( void )
```

njInit: Initialize NanoJPEG. For safety reasons, this should be called at least one time before using using any of the other NanoJPEG functions.

**Native result:** `void`.

**Call shape [`njInit`](../image.lm2#L73266):**

```lm2
image\nanojpeg\njInit()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-869)

Source: [nanojpeg.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L127) · [nanojpeg.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)


<a id="method-capi_782971db28315e2c"></a>
## `njIsColor`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int njIsColor ( void )
```

njIsColor: Return 1 if the most recently decoded image is a color image (RGB) or 0 if it is a grayscale image. If njDecode() failed, the result of njGetWidth() is undefined.

**Native result:** `int`.

**Call shape [`njIsColor`](../image.lm2#L73238):**

```lm2
image\nanojpeg\njIsColor()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nanojpeg.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-913)

Source: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)
