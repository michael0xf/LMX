# systems:libvterm — method reference

Pinned source version: `v0.3.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_f1bdb717b32b3dfe"></a>
## `vterm_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `builder` | `c.lmx_systems_libvterm_readonly_struct_VTermBuilder_a300f84264` | — |

```c
VTerm * vterm_build ( const struct VTermBuilder * builder )
```

A handy macro for defaulting values out of builder fields

**Native result:** `VTerm *`.

**Call shape [`vterm_build`](../ui.lm2#L10775):**

```lm2
ui\terminal\libvterm\vterm_build(input_builder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)


<a id="method-capi_f67aa59dbb9b9df8"></a>
## `vterm_check_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `major` | `int` | — |
| `minor` | `int` | — |

```c
void vterm_check_version ( int major , int minor )
```

**Native result:** `void`.

**Call shape [`vterm_check_version`](../ui.lm2#L10786):**

```lm2
ui\terminal\libvterm\vterm_check_version(input_major input_minor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be609c042b02976e"></a>
## `vterm_color_indexed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `@c.VTermColor` | — |
| `idx` | `c.uint8_t` | — |

```c
static inline void vterm_color_indexed ( VTermColor * col , uint8_t idx )
```

Construct a new VTermColor instance representing an indexed color with the given index.

**Native result:** `void`.

**Call shape [`vterm_color_indexed`](../ui.lm2#L11051):**

```lm2
ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)


<a id="method-capi_227a9c57f3389ea0"></a>
## `vterm_color_is_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |
| `b` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |

```c
int vterm_color_is_equal ( const VTermColor * a , const VTermColor * b )
```

Compares two colours. Returns true if the colors are equal, false otherwise.

**Native result:** `int`.

**Call shape [`vterm_color_is_equal`](../ui.lm2#L10733):**

```lm2
ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)


<a id="method-capi_83ea1f683507bbe2"></a>
## `vterm_color_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `@c.VTermColor` | — |
| `red` | `c.uint8_t` | — |
| `green` | `c.uint8_t` | — |
| `blue` | `c.uint8_t` | — |

```c
static inline void vterm_color_rgb ( VTermColor * col , uint8_t red , uint8_t green , uint8_t blue )
```

Constructs a new VTermColor instance representing the given RGB values.

**Native result:** `void`.

**Call shape [`vterm_color_rgb`](../ui.lm2#L11067):**

```lm2
ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)


<a id="method-capi_019a709477c59251"></a>
## `vterm_copy_cells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `c.VTermRect` | — |
| `src` | `c.VTermRect` | — |
| `copycell` | `c.lmx_systems_libvterm_void_VTermPos_dest_VTermPos_src_void_user_7ad30b8e87` | — |
| `user` | `@` | — |

```c
void vterm_copy_cells ( VTermRect dest , VTermRect src , void ( * copycell ) ( VTermPos dest , VTermPos src , void * user ) , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_copy_cells`](../ui.lm2#L10826):**

```lm2
ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07121186a227ba91"></a>
## `vterm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |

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

**Call shape [`vterm_free`](../ui.lm2#L11466):**

```lm2
ui\terminal\libvterm\vterm_free(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f01f95274566fd96"></a>
## `vterm_get_attr_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `c.VTermAttr` | — |

```c
VTermValueType vterm_get_attr_type ( VTermAttr attr )
```

**Native result:** `VTermValueType`.

**Call shape [`vterm_get_attr_type`](../ui.lm2#L10697):**

```lm2
ui\terminal\libvterm\vterm_get_attr_type(input_attr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_30fadd04f31dc713"></a>
## `vterm_get_prop_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prop` | `c.VTermProp` | — |

```c
VTermValueType vterm_get_prop_type ( VTermProp prop )
```

**Native result:** `VTermValueType`.

**Call shape [`vterm_get_prop_type`](../ui.lm2#L10720):**

```lm2
ui\terminal\libvterm\vterm_get_prop_type(input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_04ecb73768a778a9"></a>
## `vterm_get_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `c.lmx_systems_libvterm_readonly_VTerm_45aa829726` | — |
| `rowsp` | `@int` | — |
| `colsp` | `@int` | — |

```c
void vterm_get_size ( const VTerm * vt , int * rowsp , int * colsp )
```

**Native result:** `void`.

**Call shape [`vterm_get_size`](../ui.lm2#L11022):**

```lm2
ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a997d3a3397f5c92"></a>
## `vterm_get_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `c.lmx_systems_libvterm_readonly_VTerm_45aa829726` | — |

```c
int vterm_get_utf8 ( const VTerm * vt )
```

**Native result:** `int`.

**Call shape [`vterm_get_utf8`](../ui.lm2#L10743):**

```lm2
ui\terminal\libvterm\vterm_get_utf8(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c04d5e5b12cc7e6"></a>
## `vterm_input_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `bytes` | `c.lmx_systems_libvterm_readonly_char_397309c12c` | — |
| `len` | `size_t` | — |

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

**Call shape [`vterm_input_write`](../ui.lm2#L11335):**

```lm2
ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90536870260477b1"></a>
## `vterm_keyboard_end_paste`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |

```c
void vterm_keyboard_end_paste ( VTerm * vt )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_end_paste`](../ui.lm2#L11471):**

```lm2
ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f505fd0f1bb22226"></a>
## `vterm_keyboard_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `key` | `c.VTermKey` | — |
| `mod` | `c.VTermModifier` | — |

```c
void vterm_keyboard_key ( VTerm * vt , VTermKey key , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_key`](../ui.lm2#L11295):**

```lm2
ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7aa2b2b1cb10b997"></a>
## `vterm_keyboard_start_paste`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |

```c
void vterm_keyboard_start_paste ( VTerm * vt )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_start_paste`](../ui.lm2#L11476):**

```lm2
ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ba2589fb922ce4e"></a>
## `vterm_keyboard_unichar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `c` | `c.uint32_t` | — |
| `mod` | `c.VTermModifier` | — |

```c
void vterm_keyboard_unichar ( VTerm * vt , uint32_t c , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_unichar`](../ui.lm2#L11348):**

```lm2
ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efd529beb786bf8f"></a>
## `vterm_mouse_button`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `button` | `int` | — |
| `pressed` | `c.bool` | — |
| `mod` | `c.VTermModifier` | — |

```c
void vterm_mouse_button ( VTerm * vt , int button , bool pressed , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_mouse_button`](../ui.lm2#L11374):**

```lm2
ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e384bf9a2a1a9ce"></a>
## `vterm_mouse_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `row` | `int` | — |
| `col` | `int` | — |
| `mod` | `c.VTermModifier` | — |

```c
void vterm_mouse_move ( VTerm * vt , int row , int col , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_mouse_move`](../ui.lm2#L11402):**

```lm2
ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89640449f9e1bbb3"></a>
## `vterm_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rows` | `int` | — |
| `cols` | `int` | — |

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

**Call shape [`vterm_new`](../ui.lm2#L10798):**

```lm2
ui\terminal\libvterm\vterm_new(input_rows input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341) · [vterm-dump.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L228)


<a id="method-capi_492ac9a7dec72247"></a>
## `vterm_new_with_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rows` | `int` | — |
| `cols` | `int` | — |
| `funcs` | `@c.VTermAllocatorFunctions` | — |
| `allocdata` | `@` | — |

```c
VTerm * vterm_new_with_allocator ( int rows , int cols , VTermAllocatorFunctions * funcs , void * allocdata )
```

This shortcuts are generally discouraged in favour of just using vterm_build()

**Native result:** `VTerm *`.

**Call shape [`vterm_new_with_allocator`](../ui.lm2#L11039):**

```lm2
ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)


<a id="method-capi_1a9f4034070d4c76"></a>
## `vterm_obtain_screen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |

```c
VTermScreen * vterm_obtain_screen ( VTerm * vt )
```

**Native result:** `VTermScreen *`.

**Call shape [`vterm_obtain_screen`](../ui.lm2#L11449):**

```lm2
ui\terminal\libvterm\vterm_obtain_screen(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1da4cd62d5f5846"></a>
## `vterm_obtain_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |

```c
VTermState * vterm_obtain_state ( VTerm * vt )
```

**Native result:** `VTermState *`.

**Call shape [`vterm_obtain_state`](../ui.lm2#L11458):**

```lm2
ui\terminal\libvterm\vterm_obtain_state(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc77f92f848ea8a1"></a>
## `vterm_output_get_buffer_current`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `c.lmx_systems_libvterm_readonly_VTerm_45aa829726` | — |

```c
size_t vterm_output_get_buffer_current ( const VTerm * vt )
```

**Native result:** `size_t`.

**Call shape [`vterm_output_get_buffer_current`](../ui.lm2#L10752):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e940cdd92a9508d"></a>
## `vterm_output_get_buffer_remaining`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `c.lmx_systems_libvterm_readonly_VTerm_45aa829726` | — |

```c
size_t vterm_output_get_buffer_remaining ( const VTerm * vt )
```

**Native result:** `size_t`.

**Call shape [`vterm_output_get_buffer_remaining`](../ui.lm2#L10757):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4189fea112c1b213"></a>
## `vterm_output_get_buffer_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `c.lmx_systems_libvterm_readonly_VTerm_45aa829726` | — |

```c
size_t vterm_output_get_buffer_size ( const VTerm * vt )
```

These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

**Native result:** `size_t`.

**Call shape [`vterm_output_get_buffer_size`](../ui.lm2#L10764):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)


<a id="method-capi_2f4df65fd6cac47e"></a>
## `vterm_output_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `buffer` | `@char` | — |
| `len` | `size_t` | — |

```c
size_t vterm_output_read ( VTerm * vt , char * buffer , size_t len )
```

This too

**Native result:** `size_t`.

**Call shape [`vterm_output_read`](../ui.lm2#L11430):**

```lm2
ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)


<a id="method-capi_fcb66b4b84a3f48b"></a>
## `vterm_output_set_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `func` | `@c.VTermOutputCallback` | — |
| `user` | `@` | — |

```c
void vterm_output_set_callback ( VTerm * vt , VTermOutputCallback * func , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_output_set_callback`](../ui.lm2#L11415):**

```lm2
ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b56507befabaa18b"></a>
## `vterm_parser_get_cbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |

```c
void * vterm_parser_get_cbdata ( VTerm * vt )
```

**Native result:** `void *`.

**Call shape [`vterm_parser_get_cbdata`](../ui.lm2#L11440):**

```lm2
ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73924eec648e5832"></a>
## `vterm_parser_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `callbacks` | `c.lmx_systems_libvterm_readonly_VTermParserCallbacks_2bd0a4d1b5` | — |
| `user` | `@` | — |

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

**Call shape [`vterm_parser_set_callbacks`](../ui.lm2#L11321):**

```lm2
ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4452c67a1ff86acb"></a>
## `vterm_parser_set_emit_nul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `emit` | `c.bool` | — |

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

**Call shape [`vterm_parser_set_emit_nul`](../ui.lm2#L11308):**

```lm2
ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421) · [vterm-dump.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L231)


<a id="method-capi_e5cf20a7d347d0f6"></a>
## `vterm_pos_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.VTermPos` | — |
| `b` | `c.VTermPos` | — |

```c
static inline int vterm_pos_cmp ( VTermPos a , VTermPos b )
```

order points by on-screen flow order

**Native result:** `int`.

**Call shape [`vterm_pos_cmp`](../ui.lm2#L10710):**

```lm2
ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)


<a id="method-capi_eaa1e66a9ccf2476"></a>
## `vterm_rect_contains`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `c.VTermRect` | — |
| `p` | `c.VTermPos` | — |

```c
static inline int vterm_rect_contains ( VTermRect r , VTermPos p )
```

true if the rect contains the point

**Native result:** `int`.

**Call shape [`vterm_rect_contains`](../ui.lm2#L10811):**

```lm2
ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)


<a id="method-capi_458aa5ed4a42d0b0"></a>
## `vterm_rect_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rect` | `@c.VTermRect` | — |
| `row_delta` | `int` | — |
| `col_delta` | `int` | — |

```c
static inline void vterm_rect_move ( VTermRect * rect , int row_delta , int col_delta )
```

move a rect

**Native result:** `void`.

**Call shape [`vterm_rect_move`](../ui.lm2#L11081):**

```lm2
ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)


<a id="method-capi_045d2378cdbcc563"></a>
## `vterm_screen_convert_color_to_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `c.lmx_systems_libvterm_readonly_VTermScreen_ec2b3bcfd6` | — |
| `col` | `@c.VTermColor` | — |

```c
void vterm_screen_convert_color_to_rgb ( const VTermScreen * screen , VTermColor * col )
```

Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

**Native result:** `void`.

**Call shape [`vterm_screen_convert_color_to_rgb`](../ui.lm2#L10884):**

```lm2
ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)


<a id="method-capi_05c683806eaffc60"></a>
## `vterm_screen_enable_altscreen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `altscreen` | `int` | — |

```c
void vterm_screen_enable_altscreen ( VTermScreen * screen , int altscreen )
```

Back-compat alias for the brief time it was in 0.3-RC1

**Native result:** `void`.

**Call shape [`vterm_screen_enable_altscreen`](../ui.lm2#L11155):**

```lm2
ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)


<a id="method-capi_ed1341e7a5f773e4"></a>
## `vterm_screen_enable_reflow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `reflow` | `c.bool` | — |

```c
void vterm_screen_enable_reflow ( VTermScreen * screen , bool reflow )
```

**Native result:** `void`.

**Call shape [`vterm_screen_enable_reflow`](../ui.lm2#L11103):**

```lm2
ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd754292cb5c7dd3"></a>
## `vterm_screen_flush_damage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |

```c
void vterm_screen_flush_damage ( VTermScreen * screen )
```

**Native result:** `void`.

**Call shape [`vterm_screen_flush_damage`](../ui.lm2#L11499):**

```lm2
ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_683b0a4f8e541da8"></a>
## `vterm_screen_get_attrs_extent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `c.lmx_systems_libvterm_readonly_VTermScreen_ec2b3bcfd6` | — |
| `extent` | `@c.VTermRect` | — |
| `pos` | `c.VTermPos` | — |
| `attrs` | `c.VTermAttrMask` | — |

```c
int vterm_screen_get_attrs_extent ( const VTermScreen * screen , VTermRect * extent , VTermPos pos , VTermAttrMask attrs )
```

**Native result:** `int`.

**Call shape [`vterm_screen_get_attrs_extent`](../ui.lm2#L10900):**

```lm2
ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0e2b2ac90c6fc92"></a>
## `vterm_screen_get_cbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |

```c
void * vterm_screen_get_cbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Call shape [`vterm_screen_get_cbdata`](../ui.lm2#L11486):**

```lm2
ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_785d273718067876"></a>
## `vterm_screen_get_cell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `c.lmx_systems_libvterm_readonly_VTermScreen_ec2b3bcfd6` | — |
| `pos` | `c.VTermPos` | — |
| `cell` | `@c.VTermScreenCell` | — |

```c
int vterm_screen_get_cell ( const VTermScreen * screen , VTermPos pos , VTermScreenCell * cell )
```

Copy internal to external representation of a screen cell

**Native result:** `int`.

**Call shape [`vterm_screen_get_cell`](../ui.lm2#L10872):**

```lm2
ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)


<a id="method-capi_7fa46852b5b4ab83"></a>
## `vterm_screen_get_chars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `c.lmx_systems_libvterm_readonly_VTermScreen_ec2b3bcfd6` | — |
| `chars` | `@c.uint32_t` | — |
| `len` | `size_t` | — |
| `rect` | `c.lmx_systems_libvterm_readonly_VTermRect_8b72588425` | — |

```c
size_t vterm_screen_get_chars ( const VTermScreen * screen , uint32_t * chars , size_t len , const VTermRect rect )
```

Neither of these functions NUL-terminate the buffer

**Native result:** `size_t`.

**Call shape [`vterm_screen_get_chars`](../ui.lm2#L10917):**

```lm2
ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)


<a id="method-capi_b3d6ef158424b050"></a>
## `vterm_screen_get_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `c.lmx_systems_libvterm_readonly_VTermScreen_ec2b3bcfd6` | — |
| `str` | `@char` | — |
| `len` | `size_t` | — |
| `rect` | `c.lmx_systems_libvterm_readonly_VTermRect_8b72588425` | — |

```c
size_t vterm_screen_get_text ( const VTermScreen * screen , char * str , size_t len , const VTermRect rect )
```

**Native result:** `size_t`.

**Call shape [`vterm_screen_get_text`](../ui.lm2#L10933):**

```lm2
ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd6e95f0fd7d1944"></a>
## `vterm_screen_get_unrecognised_fbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |

```c
void * vterm_screen_get_unrecognised_fbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Call shape [`vterm_screen_get_unrecognised_fbdata`](../ui.lm2#L11491):**

```lm2
ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1efba1fdf20de5cb"></a>
## `vterm_screen_is_eol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `c.lmx_systems_libvterm_readonly_VTermScreen_ec2b3bcfd6` | — |
| `pos` | `c.VTermPos` | — |

```c
int vterm_screen_is_eol ( const VTermScreen * screen , VTermPos pos )
```

**Native result:** `int`.

**Call shape [`vterm_screen_is_eol`](../ui.lm2#L10857):**

```lm2
ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ce61d39f0b6a75b"></a>
## `vterm_screen_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `hard` | `int` | — |

```c
void vterm_screen_reset ( VTermScreen * screen , int hard )
```

**Native result:** `void`.

**Call shape [`vterm_screen_reset`](../ui.lm2#L11165):**

```lm2
ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0098d09cae5d12a"></a>
## `vterm_screen_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `callbacks` | `c.lmx_systems_libvterm_readonly_VTermScreenCallbacks_3ac22c13c6` | — |
| `user` | `@` | — |

```c
void vterm_screen_set_callbacks ( VTermScreen * screen , const VTermScreenCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_screen_set_callbacks`](../ui.lm2#L11130):**

```lm2
ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aee53d16e0045d42"></a>
## `vterm_screen_set_damage_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `size` | `c.VTermDamageSize` | — |

```c
void vterm_screen_set_damage_merge ( VTermScreen * screen , VTermDamageSize size )
```

**Native result:** `void`.

**Call shape [`vterm_screen_set_damage_merge`](../ui.lm2#L11092):**

```lm2
ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cffd7d8c381b9e0"></a>
## `vterm_screen_set_default_colors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `default_fg` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |
| `default_bg` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |

```c
void vterm_screen_set_default_colors ( VTermScreen * screen , const VTermColor * default_fg , const VTermColor * default_bg )
```

Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

**Native result:** `void`.

**Call shape [`vterm_screen_set_default_colors`](../ui.lm2#L11117):**

```lm2
ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)


<a id="method-capi_886cfa9f8a24aec6"></a>
## `vterm_screen_set_unrecognised_fallbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@c.VTermScreen` | — |
| `fallbacks` | `c.lmx_systems_libvterm_readonly_VTermStateFallbacks_cd2049faaa` | — |
| `user` | `@` | — |

```c
void vterm_screen_set_unrecognised_fallbacks ( VTermScreen * screen , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_screen_set_unrecognised_fallbacks`](../ui.lm2#L11143):**

```lm2
ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fccd963344d5302c"></a>
## `vterm_scroll_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rect` | `c.VTermRect` | — |
| `downward` | `int` | — |
| `rightward` | `int` | — |
| `moverect` | `c.lmx_systems_libvterm_int_VTermRect_src_VTermRect_dest_void_user_c0d333cc58` | — |
| `eraserect` | `c.lmx_systems_libvterm_int_VTermRect_rect_int_selective_void_user_fa025860b8` | — |
| `user` | `@` | — |

```c
void vterm_scroll_rect ( VTermRect rect , int downward , int rightward , int ( * moverect ) ( VTermRect src , VTermRect dest , void * user ) , int ( * eraserect ) ( VTermRect rect , int selective , void * user ) , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_scroll_rect`](../ui.lm2#L10845):**

```lm2
ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7a6ef968218c237"></a>
## `vterm_set_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `rows` | `int` | — |
| `cols` | `int` | — |

```c
void vterm_set_size ( VTerm * vt , int rows , int cols )
```

**Native result:** `void`.

**Call shape [`vterm_set_size`](../ui.lm2#L11387):**

```lm2
ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca8bfde612dab884"></a>
## `vterm_set_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@c.VTerm` | — |
| `is_utf8` | `int` | — |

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

**Call shape [`vterm_set_utf8`](../ui.lm2#L11359):**

```lm2
ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c9ee29f273bbf0e"></a>
## `vterm_state_convert_color_to_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `c.lmx_systems_libvterm_readonly_VTermState_a62c68f072` | is the VTermState instance from which the colour palette should be extracted. |
| `col` | `@c.VTermColor` | is a pointer at the VTermColor instance that should be converted to an RGB colour. |

```c
void vterm_state_convert_color_to_rgb ( const VTermState * state , VTermColor * col )
```

Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

**Native result:** `void`.

**Call shape [`vterm_state_convert_color_to_rgb`](../ui.lm2#L10998):**

```lm2
ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)


<a id="method-capi_faf312a9966e23c4"></a>
## `vterm_state_focus_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |

```c
void vterm_state_focus_in ( VTermState * state )
```

**Native result:** `void`.

**Call shape [`vterm_state_focus_in`](../ui.lm2#L11522):**

```lm2
ui\terminal\libvterm\vterm_state_focus_in(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a14240399b2d9956"></a>
## `vterm_state_focus_out`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |

```c
void vterm_state_focus_out ( VTermState * state )
```

**Native result:** `void`.

**Call shape [`vterm_state_focus_out`](../ui.lm2#L11527):**

```lm2
ui\terminal\libvterm\vterm_state_focus_out(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c137b70e854df2ee"></a>
## `vterm_state_get_cbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |

```c
void * vterm_state_get_cbdata ( VTermState * state )
```

**Native result:** `void *`.

**Call shape [`vterm_state_get_cbdata`](../ui.lm2#L11509):**

```lm2
ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34ca528ffcc31c4e"></a>
## `vterm_state_get_cursorpos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `c.lmx_systems_libvterm_readonly_VTermState_a62c68f072` | — |
| `cursorpos` | `@c.VTermPos` | — |

```c
void vterm_state_get_cursorpos ( const VTermState * state , VTermPos * cursorpos )
```

**Native result:** `void`.

**Call shape [`vterm_state_get_cursorpos`](../ui.lm2#L11009):**

```lm2
ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e04f86b8912a23e"></a>
## `vterm_state_get_default_colors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `c.lmx_systems_libvterm_readonly_VTermState_a62c68f072` | — |
| `default_fg` | `@c.VTermColor` | — |
| `default_bg` | `@c.VTermColor` | — |

```c
void vterm_state_get_default_colors ( const VTermState * state , VTermColor * default_fg , VTermColor * default_bg )
```

**Native result:** `void`.

**Call shape [`vterm_state_get_default_colors`](../ui.lm2#L10985):**

```lm2
ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb542d4f37658ab1"></a>
## `vterm_state_get_lineinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `c.lmx_systems_libvterm_readonly_VTermState_a62c68f072` | — |
| `row` | `int` | — |

```c
const VTermLineInfo * vterm_state_get_lineinfo ( const VTermState * state , int row )
```

**Native result:** `const VTermLineInfo *`.

**Call shape [`vterm_state_get_lineinfo`](../ui.lm2#L10959):**

```lm2
ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf437423a05bbe50"></a>
## `vterm_state_get_palette_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `c.lmx_systems_libvterm_readonly_VTermState_a62c68f072` | — |
| `index` | `int` | — |
| `col` | `@c.VTermColor` | — |

```c
void vterm_state_get_palette_color ( const VTermState * state , int index , VTermColor * col )
```

**Native result:** `void`.

**Call shape [`vterm_state_get_palette_color`](../ui.lm2#L10972):**

```lm2
ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa8c8c1620e2089c"></a>
## `vterm_state_get_penattr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `c.lmx_systems_libvterm_readonly_VTermState_a62c68f072` | — |
| `attr` | `c.VTermAttr` | — |
| `val` | `@c.VTermValue` | — |

```c
int vterm_state_get_penattr ( const VTermState * state , VTermAttr attr , VTermValue * val )
```

**Native result:** `int`.

**Call shape [`vterm_state_get_penattr`](../ui.lm2#L10947):**

```lm2
ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4a6ca7ba3adeca6"></a>
## `vterm_state_get_unrecognised_fbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |

```c
void * vterm_state_get_unrecognised_fbdata ( VTermState * state )
```

**Native result:** `void *`.

**Call shape [`vterm_state_get_unrecognised_fbdata`](../ui.lm2#L11514):**

```lm2
ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19941ef2b7805c22"></a>
## `vterm_state_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `hard` | `int` | — |

```c
void vterm_state_reset ( VTermState * state , int hard )
```

**Native result:** `void`.

**Call shape [`vterm_state_reset`](../ui.lm2#L11269):**

```lm2
ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28bf56124e7472eb"></a>
## `vterm_state_send_selection`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `mask` | `c.VTermSelectionMask` | — |
| `frag` | `c.VTermStringFragment` | — |

```c
void vterm_state_send_selection ( VTermState * state , VTermSelectionMask mask , VTermStringFragment frag )
```

**Native result:** `void`.

**Call shape [`vterm_state_send_selection`](../ui.lm2#L11192):**

```lm2
ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11e3f68f71657fea"></a>
## `vterm_state_set_bold_highbright`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `bold_is_highbright` | `int` | — |

```c
void vterm_state_set_bold_highbright ( VTermState * state , int bold_is_highbright )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_bold_highbright`](../ui.lm2#L11259):**

```lm2
ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63fc385ca2cbf368"></a>
## `vterm_state_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `callbacks` | `c.lmx_systems_libvterm_readonly_VTermStateCallbacks_e8732e562f` | — |
| `user` | `@` | — |

```c
void vterm_state_set_callbacks ( VTermState * state , const VTermStateCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_callbacks`](../ui.lm2#L11235):**

```lm2
ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d26dc0bcdfb03b0"></a>
## `vterm_state_set_default_colors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `default_fg` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |
| `default_bg` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |

```c
void vterm_state_set_default_colors ( VTermState * state , const VTermColor * default_fg , const VTermColor * default_bg )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_default_colors`](../ui.lm2#L11205):**

```lm2
ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_487c619a32b5f535"></a>
## `vterm_state_set_palette_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `index` | `int` | — |
| `col` | `c.lmx_systems_libvterm_readonly_VTermColor_ee44e2df15` | — |

```c
void vterm_state_set_palette_color ( VTermState * state , int index , const VTermColor * col )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_palette_color`](../ui.lm2#L11282):**

```lm2
ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da1727c93f89e1a5"></a>
## `vterm_state_set_selection_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `callbacks` | `c.lmx_systems_libvterm_readonly_VTermSelectionCallbacks_210dcf155b` | — |
| `user` | `@` | — |
| `buffer` | `@char` | — |
| `buflen` | `size_t` | — |

```c
void vterm_state_set_selection_callbacks ( VTermState * state , const VTermSelectionCallbacks * callbacks , void * user , char * buffer , size_t buflen )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_selection_callbacks`](../ui.lm2#L11222):**

```lm2
ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c3ccc8ff2f4f1e0"></a>
## `vterm_state_set_termprop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `prop` | `c.VTermProp` | — |
| `val` | `@c.VTermValue` | — |

```c
int vterm_state_set_termprop ( VTermState * state , VTermProp prop , VTermValue * val )
```

**Native result:** `int`.

**Call shape [`vterm_state_set_termprop`](../ui.lm2#L11179):**

```lm2
ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea995af0b7f35903"></a>
## `vterm_state_set_unrecognised_fallbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@c.VTermState` | — |
| `fallbacks` | `c.lmx_systems_libvterm_readonly_VTermStateFallbacks_cd2049faaa` | — |
| `user` | `@` | — |

```c
void vterm_state_set_unrecognised_fallbacks ( VTermState * state , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_unrecognised_fallbacks`](../ui.lm2#L11248):**

```lm2
ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
