# bundles_extra:cute_png — method reference

Pinned source version: `1.06`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_9686327f68b1fc15"></a>
## `cp_default_save_atlas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_path_image` | `c.lmx_bundles_extra_cute_png_readonly_char_2ed46b7225` | — |
| `out_path_atlas_txt` | `c.lmx_bundles_extra_cute_png_readonly_char_2ed46b7225` | — |
| `atlas` | `c.lmx_bundles_extra_cute_png_readonly_cp_image_t_37037462b3` | — |
| `imgs` | `c.lmx_bundles_extra_cute_png_readonly_cp_atlas_image_t_8eb6a894fe` | — |
| `img_count` | `int` | — |
| `names` | `c.lmx_bundles_extra_cute_png_readonly_char_2693f862b6` | — |

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

**Native result:** `int`.

**Call shape [`cp_default_save_atlas`](../image.lm2#L2056):**

```lm2
image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)


<a id="method-capi_97f6352b0124b7f7"></a>
## `cp_depallete_indexed_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@c.cp_indexed_image_t` | — |

```c
cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )
```

converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

**Native result:** `cp_image_t`.

**Call shape [`cp_depallete_indexed_image`](../image.lm2#L2166):**

```lm2
image\cute_png\cp_depallete_indexed_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)


<a id="method-capi_87b5c4379f0af786"></a>
## `cp_flip_image_horizontal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@c.cp_image_t` | — |

```c
void cp_flip_image_horizontal ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_flip_image_horizontal`](../image.lm2#L2143):**

```lm2
image\cute_png\cp_flip_image_horizontal(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abf6533300e25000"></a>
## `cp_free_indexed_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@c.cp_indexed_image_t` | — |

```c
void cp_free_indexed_png ( cp_indexed_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_free_indexed_png`](../image.lm2#L2174):**

```lm2
image\cute_png\cp_free_indexed_png(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f6ded70ef9f9e9e"></a>
## `cp_free_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@c.cp_image_t` | — |

```c
void cp_free_png ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_free_png`](../image.lm2#L2148):**

```lm2
image\cute_png\cp_free_png(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aaeba1d4aaa853bc"></a>
## `cp_inflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@` | — |
| `in_bytes` | `int` | — |
| `out` | `@` | — |
| `out_bytes` | `int` | — |

```c
int cp_inflate ( void * in , int in_bytes , void * out , int out_bytes )
```

return 1 for success, 0 for failures

**Native result:** `int`.

**Call shape [`cp_inflate`](../image.lm2#L2134):**

```lm2
image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)


<a id="method-capi_c045a2adb353bc95"></a>
## `cp_load_blank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `int` | — |
| `h` | `int` | — |

```c
cp_image_t cp_load_blank ( int w , int h )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_blank`](../image.lm2#L2022):**

```lm2
image\cute_png\cp_load_blank(input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `c.lmx_bundles_extra_cute_png_readonly_char_2ed46b7225` | — |

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

loads indexed (paletted) pngs, but does not depalette the image into RGBA pixels these two functions return cp_indexed_image_t::pix as 0 in event of errors call free on cp_indexed_image_t::pix when done, or call cp_free_indexed_png

**Native result:** `cp_indexed_image_t`.

**Call shape [`cp_load_indexed_png`](../image.lm2#L1999):**

```lm2
image\cute_png\cp_load_indexed_png(input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `c.lmx_bundles_extra_cute_png_readonly_void_d14e4fac31` | — |
| `png_length` | `int` | — |

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_indexed_image_t`.

**Call shape [`cp_load_indexed_png_mem`](../image.lm2#L2079):**

```lm2
image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `c.lmx_bundles_extra_cute_png_readonly_char_2ed46b7225` | — |

```c
cp_image_t cp_load_png ( const char * file_name )
```

these two functions return cp_image_t::pix as 0 in event of errors call free on cp_image_t::pix when done, or call cp_free_png

**Native result:** `cp_image_t`.

**Call shape [`cp_load_png`](../image.lm2#L1987):**

```lm2
image\cute_png\cp_load_png(input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `c.lmx_bundles_extra_cute_png_readonly_void_d14e4fac31` | — |
| `png_length` | `int` | — |

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_png_mem`](../image.lm2#L2068):**

```lm2
image\cute_png\cp_load_png_mem(input_png_data input_png_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `c.lmx_bundles_extra_cute_png_readonly_void_d14e4fac31` | — |
| `png_length` | `int` | — |
| `w` | `@int` | — |
| `h` | `@int` | — |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

Reads the w/h of the png without doing any other decompression or parsing.

**Native result:** `void`.

**Call shape [`cp_load_png_wh`](../image.lm2#L2095):**

```lm2
image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atlasWidth` | `int` | — |
| `atlasHeight` | `int` | — |
| `pngs` | `c.lmx_bundles_extra_cute_png_readonly_cp_image_t_37037462b3` | — |
| `png_count` | `int` | — |
| `imgs_out` | `@c.cp_atlas_image_t` | — |

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

Constructs an atlas image in-memory. The atlas pixels are stored in the returned image. free the pixels when done with them. The user must provide an array of cp_atlas_image_t for the `imgs` param. `imgs` holds information about uv coordinates for an associated image in the `pngs` array. Output image has NULL pixels buffer in the event of errors.

**Native result:** `cp_image_t`.

**Call shape [`cp_make_atlas`](../image.lm2#L2117):**

```lm2
image\cute_png\cp_make_atlas(input_atlasWidth input_atlasHeight input_pngs input_png_count input_imgs_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L157) · [cute_png.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161)


<a id="method-capi_1a750512c208ee2c"></a>
## `cp_premultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@c.cp_image_t` | — |

```c
void cp_premultiply ( cp_image_t * img )
```

Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

**Native result:** `void`.

**Call shape [`cp_premultiply`](../image.lm2#L2155):**

```lm2
image\cute_png\cp_premultiply(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `c.lmx_bundles_extra_cute_png_readonly_char_2ed46b7225` | — |
| `img` | `c.lmx_bundles_extra_cute_png_readonly_cp_image_t_37037462b3` | — |

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Native result:** `int`.

**Call shape [`cp_save_png`](../image.lm2#L2034):**

```lm2
image\cute_png\cp_save_png(input_file_name input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `c.lmx_bundles_extra_cute_png_readonly_cp_image_t_37037462b3` | — |

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

**Native result:** `cp_saved_png_t`.

**Call shape [`cp_save_png_to_memory`](../image.lm2#L2010):**

```lm2
image\cute_png\cp_save_png_to_memory(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)
