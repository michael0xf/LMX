# graphics:gifdec — method reference

Pinned source version: `1dcbae193635`. License: Public-domain dedication in upstream README.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_4de055fe79192dc9"></a>
## `gd_close_gif`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `gd_GIF *` | Parameter of the source C declaration. |

```c
void gd_close_gif ( gd_GIF * gif )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\gifdec\gd_close_gif(gif := input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gifdec.h:50](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4936fc32c91ea9e"></a>
## `gd_get_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `gd_GIF *` | Parameter of the source C declaration. |

```c
int gd_get_frame ( gd_GIF * gif )
```

Return 1 if got a frame; 0 if got GIF trailer; -1 if error.

**Native result:** `int`.

**Call shape:**

```lm2
image\gifdec\gd_get_frame(gif := input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gifdec.c:484](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.c#L484) · [gifdec.h:46](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)


<a id="method-capi_f3edcc8f2606fd75"></a>
## `gd_is_bgcolor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `gd_GIF *` | Parameter of the source C declaration. |
| `color` | `uint8_t [ 3 ]` | Parameter of the source C declaration. |

```c
int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\gifdec\gd_is_bgcolor(gif := input_gif; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gifdec.h:48](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f53eb9c0fa1f275"></a>
## `gd_open_gif`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fname` | `const char *` | Parameter of the source C declaration. |

```c
gd_GIF * gd_open_gif ( const char * fname )
```

**Native result:** `gd_GIF *`.

**Call shape:**

```lm2
image\gifdec\gd_open_gif(fname := input_fname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gifdec.h:45](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7201a249ce2ea2f3"></a>
## `gd_render_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `gd_GIF *` | Parameter of the source C declaration. |
| `buffer` | `uint8_t *` | Parameter of the source C declaration. |

```c
void gd_render_frame ( gd_GIF * gif , uint8_t * buffer )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\gifdec\gd_render_frame(gif := input_gif; buffer := input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gifdec.h:47](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_873df9178571cf2c"></a>
## `gd_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `gd_GIF *` | Parameter of the source C declaration. |

```c
void gd_rewind ( gd_GIF * gif )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\gifdec\gd_rewind(gif := input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gifdec.h:49](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
