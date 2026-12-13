# graphics:qoi — method reference

Pinned source version: `ffb2d2cb74a1`. License: MIT.

<a id="example"></a>
## LMX example · `qoi_decode`

Supply the QOI decoder with 22 zero bytes, space for an image descriptor and a request for four output channels.

```lm2
DecodeInvalidHeader:
    const: @: data
    @image\qoi\qoi_desc: descriptor
    return: @
    run:
        int: size := 22
        int: channels := 4
        return: image\qoi\qoi_decode(data size descriptor channels)
```

With no QOI signature, decoding returns a null pointer. Discard the descriptor fields on this error path.

[`qoi_decode`](#method-capi_3d56ff4bdb00c6eb)

## Practical examples

- [Preserve transparent pixels in QOI](#scenario-more_systems_qoi_pixels)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_3d56ff4bdb00c6eb"></a>
## `qoi_decode`

Decode a QOI image from memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Encoded QOI byte stream to decode. † |
| `size` | `int` | Size of the encoded QOI input in bytes. † |
| `desc` | `@qoi_desc` | Result structure receiving the QOI header image description. † |
| `channels` | `int` | Number of audio or image channels used by the operation. † |

**LMX result type:** `@`.

```c
void * qoi_decode ( const void * data , int size , qoi_desc * desc , int channels )
```

**Native result:** `void *`.

**Call shape [`qoi_decode`](../image.lm2#L73193):**

```lm2
image\qoi\qoi_decode(input_data input_size input_desc input_channels)
```

<details>
<summary>Details from the library documentation</summary>

The function either returns NULL on failure (invalid parameters or malloc
failed) or a pointer to the decoded pixels. On success, the qoi_desc struct
is filled with the description from the file header.

The returned pixel data should be free()d after use.

</details>

**Implementation in header:** [qoi.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-488) · [LMX adapter: image.lm2:73181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181)

Source: [qoi.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-281) · [LMX adapter: image.lm2:73181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181) · [qoi.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-289) · [LMX adapter: image.lm2:73181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181) · [qoi.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-289) · [LMX adapter: image.lm2:73181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:289 (qoi: qoi_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-289) · [LMX adapter: image.lm2:73181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73181)


<a id="method-capi_de18374fa8b80584"></a>
## `qoi_encode`

Encode raw RGB or RGBA pixels into a QOI image in memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Raw RGB or RGBA pixel data to encode as QOI. † |
| `desc` | `const: @qoi_desc` | Input image dimensions, channel count and color-space description. † |
| `out_len` | `@int` | Result location for the encoded QOI byte count. † |

**LMX result type:** `@`.

```c
void * qoi_encode ( const void * data , const qoi_desc * desc , int * out_len )
```

**Native result:** `void *`.

**Call shape [`qoi_encode`](../image.lm2#L73208):**

```lm2
image\qoi\qoi_encode(input_data input_desc input_out_len)
```

<details>
<summary>Details from the library documentation</summary>

The function either returns NULL on failure (invalid parameters or malloc
failed) or a pointer to the encoded data on success. On success the out_len
is set to the size in bytes of the encoded data.

The returned qoi data should be free()d after use.

</details>

**Implementation in header:** [qoi.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-356) · [LMX adapter: image.lm2:73198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73198)

Source: [qoi.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-270) · [LMX adapter: image.lm2:73198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73198) · [qoi.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-278) · [LMX adapter: image.lm2:73198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73198) · [qoi.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-278) · [LMX adapter: image.lm2:73198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:278 (qoi: qoi_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-278) · [LMX adapter: image.lm2:73198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73198)

<a id="scenario-more_systems_qoi_pixels"></a>
**Preserve transparent pixels in QOI**

Encode three RGBA pixels in memory. RGBA stores red, green, blue and opacity as separate bytes.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_qoi.lm2"

MoreSystemsQoiPixels:
    return: int
    run:
        []uchar: pixels := [255 0 0 255 0 255 0 128 0 0 255 0]
        image\qoi\qoi_desc: format
        image\qoi\qoi_desc: restored
        format\width := 3
        format\height := 1
        format\channels := 4
        format\colorspace := QoiNative\QOI_SRGB()
        int: size := 0
        @: encoded := image\qoi\qoi_encode(@pixels[0] @format @size)
        Standard\assert(encoded != 0 && size > 0)
        @: decoded := image\qoi\qoi_decode(encoded size @restored 4)
        Standard\assert(decoded != 0 && restored\width = 3 && restored\height = 1 && restored\channels = 4)
        Standard\assert(Standard\memcmp(decoded @pixels[0] 12) = 0)
        Standard\free(decoded)
        Standard\free(encoded)
        Standard\puts("QOI: 3 RGBA pixels preserved")
        return: 0
```

Decoding preserves the dimensions, channel count and all 12 bytes. Release both buffers allocated by the library.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.lm3&lang=en&ref=main#line-1)


<a id="method-capi_0f9e4e5c78e5c435"></a>
## `qoi_read`

Read and decode a QOI image from the file system. If channels is 0, the number of channels from the file header is used. If channels is 3 or 4 the output format will be forced into this number of channels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `desc` | `@qoi_desc` | Result structure receiving the QOI header image description. † |
| `channels` | `int` | Number of audio or image channels used by the operation. † |

**LMX result type:** `@`.

```c
void * qoi_read ( const char * filename , qoi_desc * desc , int channels )
```

**Native result:** `void *`.

**Upstream usage excerpt:**

```c

	pixels = (void *)stbi_load(argv[1], &w, &h, NULL, channels);
}
else if (STR_ENDS_WITH(argv[1], ".qoi")) {
	qoi_desc desc;
	pixels = qoi_read(argv[1], &desc, 0);
	channels = desc.channels;
	w = desc.width;
	h = desc.height;
}

if (pixels == NULL) {
	printf("Couldn't load/decode %s\n", argv[1]);
```

Supply a PNG or QOI input and an output filename ending in .png or .qoi. Example license — MIT.

**Call shape [`qoi_read`](../image.lm2#L73176):**

```lm2
image\qoi\qoi_read(input_filename input_desc input_channels)
```

<details>
<summary>Details from the library documentation</summary>

The function either returns NULL on failure (invalid data, or malloc or fopen
failed) or a pointer to the decoded pixels. On success, the qoi_desc struct
will be filled with the description from the file header.

The returned pixel data should be free()d after use.

</details>

**Implementation in header:** [qoi.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-619) · [LMX adapter: image.lm2:73165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165)

Source: [qoi.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-255) · [LMX adapter: image.lm2:73165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165) · [qoi.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-265) · [LMX adapter: image.lm2:73165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165) · [qoiconv.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqoi%2Fqoiconv.c&lang=en#line-60) · [qoi.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-265) · [LMX adapter: image.lm2:73165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:265 (qoi: qoi_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-265) · [LMX adapter: image.lm2:73165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73165)


<a id="method-capi_fcd773a6b86139d2"></a>
## `qoi_write`

Encode raw RGB or RGBA pixels into a QOI image and write it to the file system. The qoi_desc struct must be filled with the image width, height, number of channels (3 = RGB, 4 = RGBA) and the colorspace.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `data` | `const: @` | Raw RGB or RGBA pixel data to encode as QOI. † |
| `desc` | `const: @qoi_desc` | Input image dimensions, channel count and color-space description. † |

**LMX result type:** `int`.

```c
int qoi_write ( const char * filename , const void * data , const qoi_desc * desc )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
int encoded = 0;
if (STR_ENDS_WITH(argv[2], ".png")) {
	encoded = stbi_write_png(argv[2], w, h, channels, pixels, 0);
}
else if (STR_ENDS_WITH(argv[2], ".qoi")) {
	encoded = qoi_write(argv[2], pixels, &(qoi_desc){
		.width = w,
		.height = h,
		.channels = channels,
		.colorspace = QOI_SRGB
	});
}

```

Supply a PNG or QOI input and an output filename ending in .png or .qoi. Example license — MIT.

**Call shape [`qoi_write`](../image.lm2#L73160):**

```lm2
image\qoi\qoi_write(input_filename input_data input_desc)
```

<details>
<summary>Details from the library documentation</summary>

The function returns 0 on failure (invalid parameters, or fopen or malloc
failed) or the number of bytes written on success.

</details>

**Implementation in header:** [qoi.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-595) · [LMX adapter: image.lm2:73149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73149)

Source: [qoi.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-245) · [LMX adapter: image.lm2:73149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73149) · [qoi.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-252) · [LMX adapter: image.lm2:73149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73149) · [qoiconv.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqoi%2Fqoiconv.c&lang=en#line-76) · [qoi.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-252) · [LMX adapter: image.lm2:73149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [C source: qoi.h:252 (qoi: qoi_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-252) · [LMX adapter: image.lm2:73149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73149)
