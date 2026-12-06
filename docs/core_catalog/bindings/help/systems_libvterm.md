# systems:libvterm — method reference

Pinned source version: `v0.3.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_f1bdb717b32b3dfe"></a>
## `vterm_build`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `builder` | `const struct VTermBuilder *` | Parameter of the source C declaration. |

```c
VTerm * vterm_build ( const struct VTermBuilder * builder )
```

A handy macro for defaulting values out of builder fields

**Native result:** `VTerm *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_build(builder := input_builder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)


<a id="method-capi_f67aa59dbb9b9df8"></a>
## `vterm_check_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `major` | `int` | Parameter of the source C declaration. |
| `minor` | `int` | Parameter of the source C declaration. |

```c
void vterm_check_version ( int major , int minor )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_check_version(major := input_major; minor := input_minor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be609c042b02976e"></a>
## `vterm_color_indexed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `VTermColor *` | Parameter of the source C declaration. |
| `idx` | `uint8_t` | Parameter of the source C declaration. |

```c
static inline void vterm_color_indexed ( VTermColor * col , uint8_t idx )
```

Construct a new VTermColor instance representing an indexed color with the given index.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_color_indexed(col := input_col; idx := input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)


<a id="method-capi_227a9c57f3389ea0"></a>
## `vterm_color_is_equal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const VTermColor *` | Parameter of the source C declaration. |
| `b` | `const VTermColor *` | Parameter of the source C declaration. |

```c
int vterm_color_is_equal ( const VTermColor * a , const VTermColor * b )
```

Compares two colours. Returns true if the colors are equal, false otherwise.

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_color_is_equal(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)


<a id="method-capi_83ea1f683507bbe2"></a>
## `vterm_color_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `VTermColor *` | Parameter of the source C declaration. |
| `red` | `uint8_t` | Parameter of the source C declaration. |
| `green` | `uint8_t` | Parameter of the source C declaration. |
| `blue` | `uint8_t` | Parameter of the source C declaration. |

```c
static inline void vterm_color_rgb ( VTermColor * col , uint8_t red , uint8_t green , uint8_t blue )
```

Constructs a new VTermColor instance representing the given RGB values.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_color_rgb(col := input_col; red := input_red; green := input_green; blue := input_blue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)


<a id="method-capi_019a709477c59251"></a>
## `vterm_copy_cells`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `VTermRect` | Parameter of the source C declaration. |
| `src` | `VTermRect` | Parameter of the source C declaration. |
| `copycell` | `void ( * ) ( VTermPos dest , VTermPos src , void * user )` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_copy_cells ( VTermRect dest , VTermRect src , void ( * copycell ) ( VTermPos dest , VTermPos src , void * user ) , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_copy_cells(dest := input_dest; src := input_src; copycell := input_copycell; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07121186a227ba91"></a>
## `vterm_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |

```c
void vterm_free ( VTerm * vt )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  }

  printf("\n");

  close(fd);
  vterm_free(vt);

  return 0;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_free(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f01f95274566fd96"></a>
## `vterm_get_attr_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `VTermAttr` | Parameter of the source C declaration. |

```c
VTermValueType vterm_get_attr_type ( VTermAttr attr )
```

**Native result:** `VTermValueType`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_get_attr_type(attr := input_attr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_30fadd04f31dc713"></a>
## `vterm_get_prop_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `prop` | `VTermProp` | Parameter of the source C declaration. |

```c
VTermValueType vterm_get_prop_type ( VTermProp prop )
```

**Native result:** `VTermValueType`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_get_prop_type(prop := input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_04ecb73768a778a9"></a>
## `vterm_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `const VTerm *` | Parameter of the source C declaration. |
| `rowsp` | `int *` | Parameter of the source C declaration. |
| `colsp` | `int *` | Parameter of the source C declaration. |

```c
void vterm_get_size ( const VTerm * vt , int * rowsp , int * colsp )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_get_size(vt := input_vt; rowsp := input_rowsp; colsp := input_colsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a997d3a3397f5c92"></a>
## `vterm_get_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `const VTerm *` | Parameter of the source C declaration. |

```c
int vterm_get_utf8 ( const VTerm * vt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_get_utf8(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c04d5e5b12cc7e6"></a>
## `vterm_input_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `bytes` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
size_t vterm_input_write ( VTerm * vt , const char * bytes , size_t len )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
}

printf("\n");

close(fd);
vterm_free(vt);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_input_write(vt := input_vt; bytes := input_bytes; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90536870260477b1"></a>
## `vterm_keyboard_end_paste`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |

```c
void vterm_keyboard_end_paste ( VTerm * vt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_keyboard_end_paste(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f505fd0f1bb22226"></a>
## `vterm_keyboard_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `key` | `VTermKey` | Parameter of the source C declaration. |
| `mod` | `VTermModifier` | Parameter of the source C declaration. |

```c
void vterm_keyboard_key ( VTerm * vt , VTermKey key , VTermModifier mod )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_keyboard_key(vt := input_vt; key := input_key; mod := input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7aa2b2b1cb10b997"></a>
## `vterm_keyboard_start_paste`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |

```c
void vterm_keyboard_start_paste ( VTerm * vt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_keyboard_start_paste(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ba2589fb922ce4e"></a>
## `vterm_keyboard_unichar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `c` | `uint32_t` | Parameter of the source C declaration. |
| `mod` | `VTermModifier` | Parameter of the source C declaration. |

```c
void vterm_keyboard_unichar ( VTerm * vt , uint32_t c , VTermModifier mod )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_keyboard_unichar(vt := input_vt; c := input_c; mod := input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efd529beb786bf8f"></a>
## `vterm_mouse_button`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `button` | `int` | Parameter of the source C declaration. |
| `pressed` | `bool` | Parameter of the source C declaration. |
| `mod` | `VTermModifier` | Parameter of the source C declaration. |

```c
void vterm_mouse_button ( VTerm * vt , int button , bool pressed , VTermModifier mod )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_mouse_button(vt := input_vt; button := input_button; pressed := input_pressed; mod := input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e384bf9a2a1a9ce"></a>
## `vterm_mouse_move`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `row` | `int` | Parameter of the source C declaration. |
| `col` | `int` | Parameter of the source C declaration. |
| `mod` | `VTermModifier` | Parameter of the source C declaration. |

```c
void vterm_mouse_move ( VTerm * vt , int row , int col , VTermModifier mod )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_mouse_move(vt := input_vt; row := input_row; col := input_col; mod := input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89640449f9e1bbb3"></a>
## `vterm_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rows` | `int` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |

```c
VTerm * vterm_new ( int rows , int cols )
```

A convenient shortcut for default cases

**Native result:** `VTerm *`.

**Upstream usage excerpt:**

```c
  special_begin = "\x1b[7m{";
  special_end   = "}\x1b[m";
}

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_new(rows := input_rows; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341) · [vterm-dump.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L228)


<a id="method-capi_492ac9a7dec72247"></a>
## `vterm_new_with_allocator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rows` | `int` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |
| `funcs` | `VTermAllocatorFunctions *` | Parameter of the source C declaration. |
| `allocdata` | `void *` | Parameter of the source C declaration. |

```c
VTerm * vterm_new_with_allocator ( int rows , int cols , VTermAllocatorFunctions * funcs , void * allocdata )
```

This shortcuts are generally discouraged in favour of just using vterm_build()

**Native result:** `VTerm *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_new_with_allocator(rows := input_rows; cols := input_cols; funcs := input_funcs; allocdata := input_allocdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)


<a id="method-capi_1a9f4034070d4c76"></a>
## `vterm_obtain_screen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |

```c
VTermScreen * vterm_obtain_screen ( VTerm * vt )
```

**Native result:** `VTermScreen *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_obtain_screen(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1da4cd62d5f5846"></a>
## `vterm_obtain_state`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |

```c
VTermState * vterm_obtain_state ( VTerm * vt )
```

**Native result:** `VTermState *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_obtain_state(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc77f92f848ea8a1"></a>
## `vterm_output_get_buffer_current`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `const VTerm *` | Parameter of the source C declaration. |

```c
size_t vterm_output_get_buffer_current ( const VTerm * vt )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_current(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e940cdd92a9508d"></a>
## `vterm_output_get_buffer_remaining`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `const VTerm *` | Parameter of the source C declaration. |

```c
size_t vterm_output_get_buffer_remaining ( const VTerm * vt )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_remaining(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4189fea112c1b213"></a>
## `vterm_output_get_buffer_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `const VTerm *` | Parameter of the source C declaration. |

```c
size_t vterm_output_get_buffer_size ( const VTerm * vt )
```

These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

**Native result:** `size_t`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_size(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)


<a id="method-capi_2f4df65fd6cac47e"></a>
## `vterm_output_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
size_t vterm_output_read ( VTerm * vt , char * buffer , size_t len )
```

This too

**Native result:** `size_t`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_output_read(vt := input_vt; buffer := input_buffer; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)


<a id="method-capi_fcb66b4b84a3f48b"></a>
## `vterm_output_set_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `func` | `VTermOutputCallback *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_output_set_callback ( VTerm * vt , VTermOutputCallback * func , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_output_set_callback(vt := input_vt; func := input_func; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b56507befabaa18b"></a>
## `vterm_parser_get_cbdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |

```c
void * vterm_parser_get_cbdata ( VTerm * vt )
```

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_parser_get_cbdata(vt := input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73924eec648e5832"></a>
## `vterm_parser_set_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `callbacks` | `const VTermParserCallbacks *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_parser_set_callbacks ( VTerm * vt , const VTermParserCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
}

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_parser_set_callbacks(vt := input_vt; callbacks := input_callbacks; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4452c67a1ff86acb"></a>
## `vterm_parser_set_emit_nul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `emit` | `bool` | Parameter of the source C declaration. |

```c
void vterm_parser_set_emit_nul ( VTerm * vt , bool emit )
```

Normally NUL, CAN, SUB and DEL are ignored. Setting this true causes them to be emitted by the 'control' callback

**Native result:** `void`.

**Upstream usage excerpt:**

```c

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_parser_set_emit_nul(vt := input_vt; emit := input_emit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421) · [vterm-dump.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L231)


<a id="method-capi_e5cf20a7d347d0f6"></a>
## `vterm_pos_cmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `VTermPos` | Parameter of the source C declaration. |
| `b` | `VTermPos` | Parameter of the source C declaration. |

```c
static inline int vterm_pos_cmp ( VTermPos a , VTermPos b )
```

order points by on-screen flow order

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_pos_cmp(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)


<a id="method-capi_eaa1e66a9ccf2476"></a>
## `vterm_rect_contains`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `VTermRect` | Parameter of the source C declaration. |
| `p` | `VTermPos` | Parameter of the source C declaration. |

```c
static inline int vterm_rect_contains ( VTermRect r , VTermPos p )
```

true if the rect contains the point

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_rect_contains(r := input_r; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)


<a id="method-capi_458aa5ed4a42d0b0"></a>
## `vterm_rect_move`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rect` | `VTermRect *` | Parameter of the source C declaration. |
| `row_delta` | `int` | Parameter of the source C declaration. |
| `col_delta` | `int` | Parameter of the source C declaration. |

```c
static inline void vterm_rect_move ( VTermRect * rect , int row_delta , int col_delta )
```

move a rect

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_rect_move(rect := input_rect; row_delta := input_row_delta; col_delta := input_col_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)


<a id="method-capi_045d2378cdbcc563"></a>
## `vterm_screen_convert_color_to_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `const VTermScreen *` | Parameter of the source C declaration. |
| `col` | `VTermColor *` | Parameter of the source C declaration. |

```c
void vterm_screen_convert_color_to_rgb ( const VTermScreen * screen , VTermColor * col )
```

Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(screen := input_screen; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)


<a id="method-capi_05c683806eaffc60"></a>
## `vterm_screen_enable_altscreen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `altscreen` | `int` | Parameter of the source C declaration. |

```c
void vterm_screen_enable_altscreen ( VTermScreen * screen , int altscreen )
```

Back-compat alias for the brief time it was in 0.3-RC1

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_enable_altscreen(screen := input_screen; altscreen := input_altscreen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)


<a id="method-capi_ed1341e7a5f773e4"></a>
## `vterm_screen_enable_reflow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `reflow` | `bool` | Parameter of the source C declaration. |

```c
void vterm_screen_enable_reflow ( VTermScreen * screen , bool reflow )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_enable_reflow(screen := input_screen; reflow := input_reflow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd754292cb5c7dd3"></a>
## `vterm_screen_flush_damage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |

```c
void vterm_screen_flush_damage ( VTermScreen * screen )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_flush_damage(screen := input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_683b0a4f8e541da8"></a>
## `vterm_screen_get_attrs_extent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `const VTermScreen *` | Parameter of the source C declaration. |
| `extent` | `VTermRect *` | Parameter of the source C declaration. |
| `pos` | `VTermPos` | Parameter of the source C declaration. |
| `attrs` | `VTermAttrMask` | Parameter of the source C declaration. |

```c
int vterm_screen_get_attrs_extent ( const VTermScreen * screen , VTermRect * extent , VTermPos pos , VTermAttrMask attrs )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_get_attrs_extent(screen := input_screen; extent := input_extent; pos := input_pos; attrs := input_attrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0e2b2ac90c6fc92"></a>
## `vterm_screen_get_cbdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |

```c
void * vterm_screen_get_cbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_get_cbdata(screen := input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_785d273718067876"></a>
## `vterm_screen_get_cell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `const VTermScreen *` | Parameter of the source C declaration. |
| `pos` | `VTermPos` | Parameter of the source C declaration. |
| `cell` | `VTermScreenCell *` | Parameter of the source C declaration. |

```c
int vterm_screen_get_cell ( const VTermScreen * screen , VTermPos pos , VTermScreenCell * cell )
```

Copy internal to external representation of a screen cell

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_get_cell(screen := input_screen; pos := input_pos; cell := input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)


<a id="method-capi_7fa46852b5b4ab83"></a>
## `vterm_screen_get_chars`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `const VTermScreen *` | Parameter of the source C declaration. |
| `chars` | `uint32_t *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `rect` | `const VTermRect` | Parameter of the source C declaration. |

```c
size_t vterm_screen_get_chars ( const VTermScreen * screen , uint32_t * chars , size_t len , const VTermRect rect )
```

Neither of these functions NUL-terminate the buffer

**Native result:** `size_t`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_get_chars(screen := input_screen; chars := input_chars; len := input_len; rect := input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)


<a id="method-capi_b3d6ef158424b050"></a>
## `vterm_screen_get_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `const VTermScreen *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `rect` | `const VTermRect` | Parameter of the source C declaration. |

```c
size_t vterm_screen_get_text ( const VTermScreen * screen , char * str , size_t len , const VTermRect rect )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_get_text(screen := input_screen; str := input_str; len := input_len; rect := input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd6e95f0fd7d1944"></a>
## `vterm_screen_get_unrecognised_fbdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |

```c
void * vterm_screen_get_unrecognised_fbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(screen := input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1efba1fdf20de5cb"></a>
## `vterm_screen_is_eol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `const VTermScreen *` | Parameter of the source C declaration. |
| `pos` | `VTermPos` | Parameter of the source C declaration. |

```c
int vterm_screen_is_eol ( const VTermScreen * screen , VTermPos pos )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_is_eol(screen := input_screen; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ce61d39f0b6a75b"></a>
## `vterm_screen_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `hard` | `int` | Parameter of the source C declaration. |

```c
void vterm_screen_reset ( VTermScreen * screen , int hard )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_reset(screen := input_screen; hard := input_hard)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0098d09cae5d12a"></a>
## `vterm_screen_set_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `callbacks` | `const VTermScreenCallbacks *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_screen_set_callbacks ( VTermScreen * screen , const VTermScreenCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_set_callbacks(screen := input_screen; callbacks := input_callbacks; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aee53d16e0045d42"></a>
## `vterm_screen_set_damage_merge`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `size` | `VTermDamageSize` | Parameter of the source C declaration. |

```c
void vterm_screen_set_damage_merge ( VTermScreen * screen , VTermDamageSize size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_set_damage_merge(screen := input_screen; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cffd7d8c381b9e0"></a>
## `vterm_screen_set_default_colors`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `default_fg` | `const VTermColor *` | Parameter of the source C declaration. |
| `default_bg` | `const VTermColor *` | Parameter of the source C declaration. |

```c
void vterm_screen_set_default_colors ( VTermScreen * screen , const VTermColor * default_fg , const VTermColor * default_bg )
```

Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_set_default_colors(screen := input_screen; default_fg := input_default_fg; default_bg := input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)


<a id="method-capi_886cfa9f8a24aec6"></a>
## `vterm_screen_set_unrecognised_fallbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `screen` | `VTermScreen *` | Parameter of the source C declaration. |
| `fallbacks` | `const VTermStateFallbacks *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_screen_set_unrecognised_fallbacks ( VTermScreen * screen , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(screen := input_screen; fallbacks := input_fallbacks; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fccd963344d5302c"></a>
## `vterm_scroll_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rect` | `VTermRect` | Parameter of the source C declaration. |
| `downward` | `int` | Parameter of the source C declaration. |
| `rightward` | `int` | Parameter of the source C declaration. |
| `moverect` | `int ( * ) ( VTermRect src , VTermRect dest , void * user )` | Parameter of the source C declaration. |
| `eraserect` | `int ( * ) ( VTermRect rect , int selective , void * user )` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_scroll_rect ( VTermRect rect , int downward , int rightward , int ( * moverect ) ( VTermRect src , VTermRect dest , void * user ) , int ( * eraserect ) ( VTermRect rect , int selective , void * user ) , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_scroll_rect(rect := input_rect; downward := input_downward; rightward := input_rightward; moverect := input_moverect; eraserect := input_eraserect; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7a6ef968218c237"></a>
## `vterm_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `rows` | `int` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |

```c
void vterm_set_size ( VTerm * vt , int rows , int cols )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_set_size(vt := input_vt; rows := input_rows; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca8bfde612dab884"></a>
## `vterm_set_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vt` | `VTerm *` | Parameter of the source C declaration. |
| `is_utf8` | `int` | Parameter of the source C declaration. |

```c
void vterm_set_utf8 ( VTerm * vt , int is_utf8 )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  special_end   = "}\x1b[m";
}

/* Size matters not for the parser */
VTerm *vt = vterm_new(25, 80);
vterm_set_utf8(vt, 1);
vterm_parser_set_callbacks(vt, &parser_cbs, NULL);
vterm_parser_set_emit_nul(vt, true);

int len;
char buffer[1024];
while((len = read(fd, buffer, sizeof(buffer))) > 0) {
  vterm_input_write(vt, buffer, len);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Файл с текстом/escape sequences либо stdin; binary/media fixtures не требуются.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_set_utf8(vt := input_vt; is_utf8 := input_is_utf8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c9ee29f273bbf0e"></a>
## `vterm_state_convert_color_to_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `const VTermState *` | is the VTermState instance from which the colour palette should be extracted. |
| `col` | `VTermColor *` | is a pointer at the VTermColor instance that should be converted to an RGB colour. |

```c
void vterm_state_convert_color_to_rgb ( const VTermState * state , VTermColor * col )
```

Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_convert_color_to_rgb(state := input_state; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)


<a id="method-capi_faf312a9966e23c4"></a>
## `vterm_state_focus_in`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |

```c
void vterm_state_focus_in ( VTermState * state )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_focus_in(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a14240399b2d9956"></a>
## `vterm_state_focus_out`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |

```c
void vterm_state_focus_out ( VTermState * state )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_focus_out(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c137b70e854df2ee"></a>
## `vterm_state_get_cbdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |

```c
void * vterm_state_get_cbdata ( VTermState * state )
```

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_cbdata(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34ca528ffcc31c4e"></a>
## `vterm_state_get_cursorpos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `const VTermState *` | Parameter of the source C declaration. |
| `cursorpos` | `VTermPos *` | Parameter of the source C declaration. |

```c
void vterm_state_get_cursorpos ( const VTermState * state , VTermPos * cursorpos )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_cursorpos(state := input_state; cursorpos := input_cursorpos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e04f86b8912a23e"></a>
## `vterm_state_get_default_colors`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `const VTermState *` | Parameter of the source C declaration. |
| `default_fg` | `VTermColor *` | Parameter of the source C declaration. |
| `default_bg` | `VTermColor *` | Parameter of the source C declaration. |

```c
void vterm_state_get_default_colors ( const VTermState * state , VTermColor * default_fg , VTermColor * default_bg )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb542d4f37658ab1"></a>
## `vterm_state_get_lineinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `const VTermState *` | Parameter of the source C declaration. |
| `row` | `int` | Parameter of the source C declaration. |

```c
const VTermLineInfo * vterm_state_get_lineinfo ( const VTermState * state , int row )
```

**Native result:** `const VTermLineInfo *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_lineinfo(state := input_state; row := input_row)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf437423a05bbe50"></a>
## `vterm_state_get_palette_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `const VTermState *` | Parameter of the source C declaration. |
| `index` | `int` | Parameter of the source C declaration. |
| `col` | `VTermColor *` | Parameter of the source C declaration. |

```c
void vterm_state_get_palette_color ( const VTermState * state , int index , VTermColor * col )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_palette_color(state := input_state; index := input_index; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa8c8c1620e2089c"></a>
## `vterm_state_get_penattr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `const VTermState *` | Parameter of the source C declaration. |
| `attr` | `VTermAttr` | Parameter of the source C declaration. |
| `val` | `VTermValue *` | Parameter of the source C declaration. |

```c
int vterm_state_get_penattr ( const VTermState * state , VTermAttr attr , VTermValue * val )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_penattr(state := input_state; attr := input_attr; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4a6ca7ba3adeca6"></a>
## `vterm_state_get_unrecognised_fbdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |

```c
void * vterm_state_get_unrecognised_fbdata ( VTermState * state )
```

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19941ef2b7805c22"></a>
## `vterm_state_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `hard` | `int` | Parameter of the source C declaration. |

```c
void vterm_state_reset ( VTermState * state , int hard )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_reset(state := input_state; hard := input_hard)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28bf56124e7472eb"></a>
## `vterm_state_send_selection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `mask` | `VTermSelectionMask` | Parameter of the source C declaration. |
| `frag` | `VTermStringFragment` | Parameter of the source C declaration. |

```c
void vterm_state_send_selection ( VTermState * state , VTermSelectionMask mask , VTermStringFragment frag )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_send_selection(state := input_state; mask := input_mask; frag := input_frag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11e3f68f71657fea"></a>
## `vterm_state_set_bold_highbright`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `bold_is_highbright` | `int` | Parameter of the source C declaration. |

```c
void vterm_state_set_bold_highbright ( VTermState * state , int bold_is_highbright )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_bold_highbright(state := input_state; bold_is_highbright := input_bold_is_highbright)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63fc385ca2cbf368"></a>
## `vterm_state_set_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `callbacks` | `const VTermStateCallbacks *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_state_set_callbacks ( VTermState * state , const VTermStateCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_callbacks(state := input_state; callbacks := input_callbacks; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d26dc0bcdfb03b0"></a>
## `vterm_state_set_default_colors`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `default_fg` | `const VTermColor *` | Parameter of the source C declaration. |
| `default_bg` | `const VTermColor *` | Parameter of the source C declaration. |

```c
void vterm_state_set_default_colors ( VTermState * state , const VTermColor * default_fg , const VTermColor * default_bg )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_default_colors(state := input_state; default_fg := input_default_fg; default_bg := input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_487c619a32b5f535"></a>
## `vterm_state_set_palette_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `index` | `int` | Parameter of the source C declaration. |
| `col` | `const VTermColor *` | Parameter of the source C declaration. |

```c
void vterm_state_set_palette_color ( VTermState * state , int index , const VTermColor * col )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_palette_color(state := input_state; index := input_index; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da1727c93f89e1a5"></a>
## `vterm_state_set_selection_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `callbacks` | `const VTermSelectionCallbacks *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |

```c
void vterm_state_set_selection_callbacks ( VTermState * state , const VTermSelectionCallbacks * callbacks , void * user , char * buffer , size_t buflen )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_selection_callbacks(state := input_state; callbacks := input_callbacks; user := input_user; buffer := input_buffer; buflen := input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c3ccc8ff2f4f1e0"></a>
## `vterm_state_set_termprop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `prop` | `VTermProp` | Parameter of the source C declaration. |
| `val` | `VTermValue *` | Parameter of the source C declaration. |

```c
int vterm_state_set_termprop ( VTermState * state , VTermProp prop , VTermValue * val )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_termprop(state := input_state; prop := input_prop; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea995af0b7f35903"></a>
## `vterm_state_set_unrecognised_fallbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `VTermState *` | Parameter of the source C declaration. |
| `fallbacks` | `const VTermStateFallbacks *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void vterm_state_set_unrecognised_fallbacks ( VTermState * state , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(state := input_state; fallbacks := input_fallbacks; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
