# bundles_extra:cute_png — method reference

Pinned source version: `1.06`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_9686327f68b1fc15"></a>
## `cp_default_save_atlas`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_path_image` | `const char *` | Parameter of the source C declaration. |
| `out_path_atlas_txt` | `const char *` | Parameter of the source C declaration. |
| `atlas` | `const cp_image_t *` | Parameter of the source C declaration. |
| `imgs` | `const cp_atlas_image_t *` | Parameter of the source C declaration. |
| `img_count` | `int` | Parameter of the source C declaration. |
| `names` | `const char * *` | Parameter of the source C declaration. |

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

**Native result:** `int`.

**Call shape:**

```lm2
image\cute_png\cp_default_save_atlas(out_path_image := input_out_path_image; out_path_atlas_txt := input_out_path_atlas_txt; atlas := input_atlas; imgs := input_imgs; img_count := input_img_count; names := input_names)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)


<a id="method-capi_97f6352b0124b7f7"></a>
## `cp_depallete_indexed_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `cp_indexed_image_t *` | Parameter of the source C declaration. |

```c
cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )
```

converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

**Native result:** `cp_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_depallete_indexed_image(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)


<a id="method-capi_87b5c4379f0af786"></a>
## `cp_flip_image_horizontal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `cp_image_t *` | Parameter of the source C declaration. |

```c
void cp_flip_image_horizontal ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\cute_png\cp_flip_image_horizontal(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abf6533300e25000"></a>
## `cp_free_indexed_png`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `cp_indexed_image_t *` | Parameter of the source C declaration. |

```c
void cp_free_indexed_png ( cp_indexed_image_t * img )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\cute_png\cp_free_indexed_png(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f6ded70ef9f9e9e"></a>
## `cp_free_png`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `cp_image_t *` | Parameter of the source C declaration. |

```c
void cp_free_png ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\cute_png\cp_free_png(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aaeba1d4aaa853bc"></a>
## `cp_inflate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `void *` | Parameter of the source C declaration. |
| `in_bytes` | `int` | Parameter of the source C declaration. |
| `out` | `void *` | Parameter of the source C declaration. |
| `out_bytes` | `int` | Parameter of the source C declaration. |

```c
int cp_inflate ( void * in , int in_bytes , void * out , int out_bytes )
```

return 1 for success, 0 for failures

**Native result:** `int`.

**Call shape:**

```lm2
image\cute_png\cp_inflate(in := input_in; in_bytes := input_in_bytes; out := input_out; out_bytes := input_out_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)


<a id="method-capi_c045a2adb353bc95"></a>
## `cp_load_blank`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
cp_image_t cp_load_blank ( int w , int h )
```

**Native result:** `cp_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_load_blank(w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const char *` | Parameter of the source C declaration. |

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

loads indexed (paletted) pngs, but does not depalette the image into RGBA pixels these two functions return cp_indexed_image_t::pix as 0 in event of errors call free on cp_indexed_image_t::pix when done, or call cp_free_indexed_png

**Native result:** `cp_indexed_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_load_indexed_png(file_name := input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `png_data` | `const void *` | Parameter of the source C declaration. |
| `png_length` | `int` | Parameter of the source C declaration. |

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_indexed_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_load_indexed_png_mem(png_data := input_png_data; png_length := input_png_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const char *` | Parameter of the source C declaration. |

```c
cp_image_t cp_load_png ( const char * file_name )
```

these two functions return cp_image_t::pix as 0 in event of errors call free on cp_image_t::pix when done, or call cp_free_png

**Native result:** `cp_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_load_png(file_name := input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `png_data` | `const void *` | Parameter of the source C declaration. |
| `png_length` | `int` | Parameter of the source C declaration. |

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_load_png_mem(png_data := input_png_data; png_length := input_png_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `png_data` | `const void *` | Parameter of the source C declaration. |
| `png_length` | `int` | Parameter of the source C declaration. |
| `w` | `int *` | Parameter of the source C declaration. |
| `h` | `int *` | Parameter of the source C declaration. |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

Reads the w/h of the png without doing any other decompression or parsing.

**Native result:** `void`.

**Call shape:**

```lm2
image\cute_png\cp_load_png_wh(png_data := input_png_data; png_length := input_png_length; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `atlasWidth` | `int` | Parameter of the source C declaration. |
| `atlasHeight` | `int` | Parameter of the source C declaration. |
| `pngs` | `const cp_image_t *` | Parameter of the source C declaration. |
| `png_count` | `int` | Parameter of the source C declaration. |
| `imgs_out` | `cp_atlas_image_t *` | Parameter of the source C declaration. |

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

Constructs an atlas image in-memory. The atlas pixels are stored in the returned image. free the pixels when done with them. The user must provide an array of cp_atlas_image_t for the `imgs` param. `imgs` holds information about uv coordinates for an associated image in the `pngs` array. Output image has NULL pixels buffer in the event of errors.

**Native result:** `cp_image_t`.

**Call shape:**

```lm2
image\cute_png\cp_make_atlas(atlasWidth := input_atlasWidth; atlasHeight := input_atlasHeight; pngs := input_pngs; png_count := input_png_count; imgs_out := input_imgs_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L157) · [cute_png.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161)


<a id="method-capi_1a750512c208ee2c"></a>
## `cp_premultiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `cp_image_t *` | Parameter of the source C declaration. |

```c
void cp_premultiply ( cp_image_t * img )
```

Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

**Native result:** `void`.

**Call shape:**

```lm2
image\cute_png\cp_premultiply(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const char *` | Parameter of the source C declaration. |
| `img` | `const cp_image_t *` | Parameter of the source C declaration. |

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\cute_png\cp_save_png(file_name := input_file_name; img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `const cp_image_t *` | Parameter of the source C declaration. |

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

**Native result:** `cp_saved_png_t`.

**Call shape:**

```lm2
image\cute_png\cp_save_png_to_memory(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)
