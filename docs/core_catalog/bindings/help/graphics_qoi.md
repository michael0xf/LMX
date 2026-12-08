# graphics:qoi — method reference

Pinned source version: `ffb2d2cb74a1`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_3d56ff4bdb00c6eb"></a>
## `qoi_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Encoded QOI byte stream to decode. † |
| `size` | `int` | Size of the encoded QOI input in bytes. † |
| `desc` | `@qoi_desc` | Result structure receiving the QOI header image description. † |
| `channels` | `int` | Number of audio or image channels used by the operation. † |

**LMX result type:** `@`.

```c
void * qoi_decode ( const void * data , int size , qoi_desc * desc , int channels )
```

Decode a QOI image from memory.

The function either returns NULL on failure (invalid parameters or malloc
failed) or a pointer to the decoded pixels. On success, the qoi_desc struct
is filled with the description from the file header.

The returned pixel data should be free()d after use.

**Native result:** `void *`.

**Call shape [`qoi_decode`](../image.lm2#L73883):**

```lm2
image\qoi\qoi_decode(input_data input_size input_desc input_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qoi.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-488)

Source: [qoi.h:281](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L281) · [qoi.h:289](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L289) · [qoi.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qoi/qoi.h#L289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Repository: qoi: qoi_decode](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L289)


<a id="method-capi_de18374fa8b80584"></a>
## `qoi_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Raw RGB or RGBA pixel data to encode as QOI. † |
| `desc` | `@const_qoi_desc` | Input image dimensions, channel count and color-space description. † |
| `out_len` | `@int` | Result location for the encoded QOI byte count. † |

**LMX result type:** `@`.

```c
void * qoi_encode ( const void * data , const qoi_desc * desc , int * out_len )
```

Encode raw RGB or RGBA pixels into a QOI image in memory.

The function either returns NULL on failure (invalid parameters or malloc
failed) or a pointer to the encoded data on success. On success the out_len
is set to the size in bytes of the encoded data.

The returned qoi data should be free()d after use.

**Native result:** `void *`.

**Call shape [`qoi_encode`](../image.lm2#L73898):**

```lm2
image\qoi\qoi_encode(input_data input_desc input_out_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qoi.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-356)

Source: [qoi.h:270](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L270) · [qoi.h:278](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L278) · [qoi.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qoi/qoi.h#L278)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Repository: qoi: qoi_encode](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L278)


<a id="method-capi_0f9e4e5c78e5c435"></a>
## `qoi_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `desc` | `@qoi_desc` | Result structure receiving the QOI header image description. † |
| `channels` | `int` | Number of audio or image channels used by the operation. † |

**LMX result type:** `@`.

```c
void * qoi_read ( const char * filename , qoi_desc * desc , int channels )
```

Read and decode a QOI image from the file system. If channels is 0, the number of channels from the file header is used. If channels is 3 or 4 the output format will be forced into this number of channels.

The function either returns NULL on failure (invalid data, or malloc or fopen
failed) or a pointer to the decoded pixels. On success, the qoi_desc struct
will be filled with the description from the file header.

The returned pixel data should be free()d after use.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Входной PNG/QOI и выходное имя с расширением .png либо .qoi.

**Call shape [`qoi_read`](../image.lm2#L73866):**

```lm2
image\qoi\qoi_read(input_filename input_desc input_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qoi.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-619)

Source: [qoi.h:255](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L255) · [qoi.h:265](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L265) · [qoiconv.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qoi/qoiconv.c#L60) · [qoi.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qoi/qoi.h#L265)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Repository: qoi: qoi_read](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L265)


<a id="method-capi_fcd773a6b86139d2"></a>
## `qoi_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `data` | `const_void_ptr` | Raw RGB or RGBA pixel data to encode as QOI. † |
| `desc` | `@const_qoi_desc` | Input image dimensions, channel count and color-space description. † |

**LMX result type:** `int`.

```c
int qoi_write ( const char * filename , const void * data , const qoi_desc * desc )
```

Encode raw RGB or RGBA pixels into a QOI image and write it to the file system. The qoi_desc struct must be filled with the image width, height, number of channels (3 = RGB, 4 = RGBA) and the colorspace.

The function returns 0 on failure (invalid parameters, or fopen or malloc
failed) or the number of bytes written on success.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Входной PNG/QOI и выходное имя с расширением .png либо .qoi.

**Call shape [`qoi_write`](../image.lm2#L73850):**

```lm2
image\qoi\qoi_write(input_filename input_data input_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [qoi.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=en#line-595)

Source: [qoi.h:245](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L245) · [qoi.h:252](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L252) · [qoiconv.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qoi/qoiconv.c#L76) · [qoi.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qoi/qoi.h#L252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QOI (image format)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Repository: qoi: qoi_write](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L252)
