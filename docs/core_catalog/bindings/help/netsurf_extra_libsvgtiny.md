# netsurf_extra:libsvgtiny — method reference

Pinned source version: `0.1.8`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_6cf4d2e35be6982c"></a>
## `svgtiny_create`

### Arguments

No arguments.

```c
struct svgtiny_diagram * svgtiny_create ( void )
```

Create a new svgtiny_diagram structure.

**Native result:** `struct svgtiny_diagram *`.

**Call shape:**

```lm2
image\svg\libsvgtiny\svgtiny_create()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [svgtiny.c:1297](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1297) · [svgtiny.h:66](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)


<a id="method-capi_352a1c0fb5fe6ac7"></a>
## `svgtiny_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `svg` | `struct svgtiny_diagram *` | Parameter of the source C declaration. |

```c
void svgtiny_free ( struct svgtiny_diagram * svg )
```

Free all memory used by a diagram.

**Native result:** `void`.

**Call shape:**

```lm2
image\svg\libsvgtiny\svgtiny_free(svg := input_svg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [svgtiny.c:1353](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1353) · [svgtiny.h:70](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)


<a id="method-capi_58bd4a7e8160fa7a"></a>
## `svgtiny_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `diagram` | `struct svgtiny_diagram *` | Parameter of the source C declaration. |
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `url` | `const char *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |

```c
svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )
```

Parse a block of memory into a svgtiny_diagram.

**Native result:** `svgtiny_code`.

**Call shape:**

```lm2
image\svg\libsvgtiny\svgtiny_parse(diagram := input_diagram; buffer := input_buffer; size := input_size; url := input_url; width := input_width; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [svgtiny.c:1310](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1310) · [svgtiny.h:67](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)
