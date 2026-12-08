# systems:libvterm — method reference

Pinned source version: `v0.3.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_f1bdb717b32b3dfe"></a>
## `vterm_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `builder` | `@const_struct_VTermBuilder` | Terminal-construction settings containing dimensions, allocation hooks and builder options. † |

**LMX result type:** `@VTerm`.

```c
VTerm * vterm_build ( const struct VTermBuilder * builder )
```

A handy macro for defaulting values out of builder fields

**Native result:** `VTerm *`.

**Call shape [`vterm_build`](../ui.lm2#L13521):**

```lm2
ui\terminal\libvterm\vterm_build(input_builder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-51)

Source: [vterm.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/vterm.c#L48) · [vterm.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f67aa59dbb9b9df8"></a>
## `vterm_check_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `major` | `int` | Major API version expected by the caller. † |
| `minor` | `int` | Minor API version expected by the caller. † |

```c
void vterm_check_version ( int major , int minor )
```

**Native result:** `void`.

**Call shape [`vterm_check_version`](../ui.lm2#L12725):**

```lm2
ui\terminal\libvterm\vterm_check_version(input_major input_minor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-415)

Source: [vterm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_be609c042b02976e"></a>
## `vterm_color_indexed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `@VTermColor` | Destination colour descriptor initialized as indexed or RGB. † |
| `idx` | `uint8_t` | Terminal colour-palette index. † |

```c
static inline void vterm_color_indexed ( VTermColor * col , uint8_t idx )
```

Construct a new VTermColor instance representing an indexed color with the given index.

**Native result:** `void`.

**Call shape [`vterm_color_indexed`](../ui.lm2#L12813):**

```lm2
ui\terminal\libvterm\vterm_color_indexed(input_col input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vterm.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-199)

Source: [vterm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L195) · [vterm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_227a9c57f3389ea0"></a>
## `vterm_color_is_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_VTermColor` | One of the two terminal colour descriptions compared for equality. † |
| `b` | `@const_VTermColor` | One of the two terminal colour descriptions compared for equality. † |

**LMX result type:** `int`.

```c
int vterm_color_is_equal ( const VTermColor * a , const VTermColor * b )
```

Compares two colours. Returns true if the colors are equal, false otherwise.

**Native result:** `int`.

**Call shape [`vterm_color_is_equal`](../ui.lm2#L13510):**

```lm2
ui\terminal\libvterm\vterm_color_is_equal(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-211)

Source: [vterm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L205) · [vterm.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_83ea1f683507bbe2"></a>
## `vterm_color_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `@VTermColor` | Destination colour descriptor initialized as indexed or RGB. † |
| `red` | `uint8_t` | Red component from 0 to 255. † |
| `green` | `uint8_t` | Green component from 0 to 255. † |
| `blue` | `uint8_t` | Blue component from 0 to 255. † |

```c
static inline void vterm_color_rgb ( VTermColor * col , uint8_t red , uint8_t green , uint8_t blue )
```

Constructs a new VTermColor instance representing the given RGB values.

**Native result:** `void`.

**Call shape [`vterm_color_rgb`](../ui.lm2#L12829):**

```lm2
ui\terminal\libvterm\vterm_color_rgb(input_col input_red input_green input_blue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vterm.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-186)

Source: [vterm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L183) · [vterm.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_019a709477c59251"></a>
## `vterm_copy_cells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `VTermRect` | Destination cell rectangle receiving the copied contents. † |
| `src` | `VTermRect` | Source cell rectangle whose contents are copied. † |
| `copycell` | `vterm_copy_cells_copycell_callback` | Callback copying one cell from a source position to a destination position. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_copy_cells ( VTermRect dest , VTermRect src , void ( * copycell ) ( VTermPos dest , VTermPos src , void * user ) , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_copy_cells`](../ui.lm2#L12765):**

```lm2
ui\terminal\libvterm\vterm_copy_cells(input_dest input_src input_copycell input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-374)

Source: [vterm.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_07121186a227ba91"></a>
## `vterm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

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

**Call shape [`vterm_free`](../ui.lm2#L13405):**

```lm2
ui\terminal\libvterm\vterm_free(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-84)

Source: [vterm.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) · [vterm-dump.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L242)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f01f95274566fd96"></a>
## `vterm_get_attr_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `VTermAttr` | Text-pen attribute identifier, such as bold, underline or foreground colour. † |

**LMX result type:** `VTermValueType`.

```c
VTermValueType vterm_get_attr_type ( VTermAttr attr )
```

**Native result:** `VTermValueType`.

**Call shape [`vterm_get_attr_type`](../ui.lm2#L12421):**

```lm2
ui\terminal\libvterm\vterm_get_attr_type(input_attr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-266)

Source: [vterm.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_30fadd04f31dc713"></a>
## `vterm_get_prop_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prop` | `VTermProp` | Terminal-property identifier selecting cursor, title, alternate-screen or another terminal property. † |

**LMX result type:** `VTermValueType`.

```c
VTermValueType vterm_get_prop_type ( VTermProp prop )
```

**Native result:** `VTermValueType`.

**Call shape [`vterm_get_prop_type`](../ui.lm2#L12514):**

```lm2
ui\terminal\libvterm\vterm_get_prop_type(input_prop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-287)

Source: [vterm.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_04ecb73768a778a9"></a>
## `vterm_get_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@const_VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `rowsp` | `@int` | Receives the terminal height in character-cell rows. † |
| `colsp` | `@int` | Receives the terminal width in character-cell columns. † |

```c
void vterm_get_size ( const VTerm * vt , int * rowsp , int * colsp )
```

**Native result:** `void`.

**Call shape [`vterm_get_size`](../ui.lm2#L13369):**

```lm2
ui\terminal\libvterm\vterm_get_size(input_vt input_rowsp input_colsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-108)

Source: [vterm.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_a997d3a3397f5c92"></a>
## `vterm_get_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@const_VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `int`.

```c
int vterm_get_utf8 ( const VTerm * vt )
```

**Native result:** `int`.

**Call shape [`vterm_get_utf8`](../ui.lm2#L13476):**

```lm2
ui\terminal\libvterm\vterm_get_utf8(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-128)

Source: [vterm.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1c04d5e5b12cc7e6"></a>
## `vterm_input_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `bytes` | `const_char_ptr` | Terminal input bytes, including text and escape sequences, to parse. † |
| `len` | `size_t` | Number of supplied input bytes. † |

**LMX result type:** `size_t`.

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

**Call shape [`vterm_input_write`](../ui.lm2#L13071):**

```lm2
ui\terminal\libvterm\vterm_input_write(input_vt input_bytes input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [parser.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-111)

Source: [vterm.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) · [vterm-dump.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L236)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_90536870260477b1"></a>
## `vterm_keyboard_end_paste`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

```c
void vterm_keyboard_end_paste ( VTerm * vt )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_end_paste`](../ui.lm2#L13410):**

```lm2
ui\terminal\libvterm\vterm_keyboard_end_paste(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keyboard.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-222)

Source: [vterm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f505fd0f1bb22226"></a>
## `vterm_keyboard_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `key` | `VTermKey` | Symbolic non-character key identifier to encode for the terminal. † |
| `mod` | `VTermModifier` | Active Shift, Alt and Control modifier-key mask. † |

```c
void vterm_keyboard_key ( VTerm * vt , VTermKey key , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_key`](../ui.lm2#L13057):**

```lm2
ui\terminal\libvterm\vterm_keyboard_key(input_vt input_key input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keyboard.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-128)

Source: [vterm.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_7aa2b2b1cb10b997"></a>
## `vterm_keyboard_start_paste`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

```c
void vterm_keyboard_start_paste ( VTerm * vt )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_start_paste`](../ui.lm2#L13415):**

```lm2
ui\terminal\libvterm\vterm_keyboard_start_paste(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keyboard.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-216)

Source: [vterm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_8ba2589fb922ce4e"></a>
## `vterm_keyboard_unichar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `c` | `uint32_t` | Unicode code point of the typed character. † |
| `mod` | `VTermModifier` | Active Shift, Alt and Control modifier-key mask. † |

```c
void vterm_keyboard_unichar ( VTerm * vt , uint32_t c , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_keyboard_unichar`](../ui.lm2#L13192):**

```lm2
ui\terminal\libvterm\vterm_keyboard_unichar(input_vt input_c input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keyboard.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fkeyboard.c&lang=en#line-7)

Source: [vterm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_efd529beb786bf8f"></a>
## `vterm_mouse_button`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `button` | `int` | Mouse-button number whose state is reported. † |
| `pressed` | `native_bool` | True reports a button press and false reports a release. † |
| `mod` | `VTermModifier` | Active Shift, Alt and Control modifier-key mask. † |

```c
void vterm_mouse_button ( VTerm * vt , int button , bool pressed , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_mouse_button`](../ui.lm2#L13125):**

```lm2
ui\terminal\libvterm\vterm_mouse_button(input_vt input_button input_pressed input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mouse.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=en#line-73)

Source: [vterm.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_3e384bf9a2a1a9ce"></a>
## `vterm_mouse_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `row` | `int` | Mouse position in terminal-cell rows. † |
| `col` | `int` | Mouse position in terminal-cell columns. † |
| `mod` | `VTermModifier` | Active Shift, Alt and Control modifier-key mask. † |

```c
void vterm_mouse_move ( VTerm * vt , int row , int col , VTermModifier mod )
```

**Native result:** `void`.

**Call shape [`vterm_mouse_move`](../ui.lm2#L13110):**

```lm2
ui\terminal\libvterm\vterm_mouse_move(input_vt input_row input_col input_mod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mouse.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fmouse.c&lang=en#line-54)

Source: [vterm.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_89640449f9e1bbb3"></a>
## `vterm_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rows` | `int` | Terminal height measured in character-cell rows. † |
| `cols` | `int` | Terminal width measured in character-cell columns. † |

**LMX result type:** `@VTerm`.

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

**Call shape [`vterm_new`](../ui.lm2#L12737):**

```lm2
ui\terminal\libvterm\vterm_new(input_rows input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-30)

Source: [vterm.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L340) · [vterm.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341) · [vterm-dump.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L228)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_492ac9a7dec72247"></a>
## `vterm_new_with_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rows` | `int` | Terminal height measured in character-cell rows. † |
| `cols` | `int` | Terminal width measured in character-cell columns. † |
| `funcs` | `@VTermAllocatorFunctions` | Custom allocation and deallocation callback table. † |
| `allocdata` | `@` | Application context passed to the memory-allocation callbacks. † |

**LMX result type:** `@VTerm`.

```c
VTerm * vterm_new_with_allocator ( int rows , int cols , VTermAllocatorFunctions * funcs , void * allocdata )
```

This shortcuts are generally discouraged in favour of just using vterm_build()

**Native result:** `VTerm *`.

**Call shape [`vterm_new_with_allocator`](../ui.lm2#L12801):**

```lm2
ui\terminal\libvterm\vterm_new_with_allocator(input_rows input_cols input_funcs input_allocdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-38)

Source: [vterm.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L342) · [vterm.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1a9f4034070d4c76"></a>
## `vterm_obtain_screen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `@VTermScreen`.

```c
VTermScreen * vterm_obtain_screen ( VTerm * vt )
```

**Native result:** `VTermScreen *`.

**Call shape [`vterm_obtain_screen`](../ui.lm2#L13388):**

```lm2
ui\terminal\libvterm\vterm_obtain_screen(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1021)

Source: [vterm.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_d1da4cd62d5f5846"></a>
## `vterm_obtain_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `@VTermState`.

```c
VTermState * vterm_obtain_state ( VTerm * vt )
```

**Native result:** `VTermState *`.

**Call shape [`vterm_obtain_state`](../ui.lm2#L13397):**

```lm2
ui\terminal\libvterm\vterm_obtain_state(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2059)

Source: [vterm.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_bc77f92f848ea8a1"></a>
## `vterm_output_get_buffer_current`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@const_VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `size_t`.

```c
size_t vterm_output_get_buffer_current ( const VTerm * vt )
```

**Native result:** `size_t`.

**Call shape [`vterm_output_get_buffer_current`](../ui.lm2#L13485):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_current(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-241)

Source: [vterm.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1e940cdd92a9508d"></a>
## `vterm_output_get_buffer_remaining`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@const_VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `size_t`.

```c
size_t vterm_output_get_buffer_remaining ( const VTerm * vt )
```

**Native result:** `size_t`.

**Call shape [`vterm_output_get_buffer_remaining`](../ui.lm2#L13490):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_remaining(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-246)

Source: [vterm.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_4189fea112c1b213"></a>
## `vterm_output_get_buffer_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@const_VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `size_t`.

```c
size_t vterm_output_get_buffer_size ( const VTerm * vt )
```

These buffer functions only work if output callback is NOT set These are deprecated and will be removed in a later version

**Native result:** `size_t`.

**Call shape [`vterm_output_get_buffer_size`](../ui.lm2#L13497):**

```lm2
ui\terminal\libvterm\vterm_output_get_buffer_size(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-236)

Source: [vterm.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L359) · [vterm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_2f4df65fd6cac47e"></a>
## `vterm_output_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `buffer` | `@char` | Destination for bytes generated by terminal keyboard, mouse or response handling. † |
| `len` | `size_t` | Maximum number of queued output bytes to copy. † |

**LMX result type:** `size_t`.

```c
size_t vterm_output_read ( VTerm * vt , char * buffer , size_t len )
```

This too

**Native result:** `size_t`.

**Call shape [`vterm_output_read`](../ui.lm2#L13166):**

```lm2
ui\terminal\libvterm\vterm_output_read(input_vt input_buffer input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-251)

Source: [vterm.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L365) · [vterm.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fcb66b4b84a3f48b"></a>
## `vterm_output_set_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `func` | `@VTermOutputCallback` | Callback receiving bytes generated for the terminal's external peer. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_output_set_callback ( VTerm * vt , VTermOutputCallback * func , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_output_set_callback`](../ui.lm2#L13151):**

```lm2
ui\terminal\libvterm\vterm_output_set_callback(input_vt input_func input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-138)

Source: [vterm.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_b56507befabaa18b"></a>
## `vterm_parser_get_cbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |

**LMX result type:** `@`.

```c
void * vterm_parser_get_cbdata ( VTerm * vt )
```

**Native result:** `void *`.

**Call shape [`vterm_parser_get_cbdata`](../ui.lm2#L13379):**

```lm2
ui\terminal\libvterm\vterm_parser_get_cbdata(input_vt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [parser.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-394)

Source: [vterm.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_73924eec648e5832"></a>
## `vterm_parser_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `callbacks` | `@const_VTermParserCallbacks` | Parser callback table handling text, controls and escape-sequence events. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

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

**Call shape [`vterm_parser_set_callbacks`](../ui.lm2#L13179):**

```lm2
ui\terminal\libvterm\vterm_parser_set_callbacks(input_vt input_callbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [parser.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-388)

Source: [vterm.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) · [vterm-dump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L230)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_4452c67a1ff86acb"></a>
## `vterm_parser_set_emit_nul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `emit` | `native_bool` | True requests parser events for NUL bytes instead of silently ignoring them. † |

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

**Call shape [`vterm_parser_set_emit_nul`](../ui.lm2#L13138):**

```lm2
ui\terminal\libvterm\vterm_parser_set_emit_nul(input_vt input_emit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [parser.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fparser.c&lang=en#line-399)

Source: [vterm.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L418) · [vterm.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421) · [vterm-dump.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L231)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_e5cf20a7d347d0f6"></a>
## `vterm_pos_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `VTermPos` | One of two terminal row/column positions compared in reading order. † |
| `b` | `VTermPos` | One of two terminal row/column positions compared in reading order. † |

**LMX result type:** `int`.

```c
static inline int vterm_pos_cmp ( VTermPos a , VTermPos b )
```

order points by on-screen flow order

**Native result:** `int`.

**Call shape [`vterm_pos_cmp`](../ui.lm2#L12494):**

```lm2
ui\terminal\libvterm\vterm_pos_cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vterm.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-38)

Source: [vterm.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L37) · [vterm.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_eaa1e66a9ccf2476"></a>
## `vterm_rect_contains`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `VTermRect` | Cell rectangle whose containment is tested. † |
| `p` | `VTermPos` | Row/column position tested for lying inside the rectangle. † |

**LMX result type:** `int`.

```c
static inline int vterm_rect_contains ( VTermRect r , VTermPos p )
```

true if the rect contains the point

**Native result:** `int`.

**Call shape [`vterm_rect_contains`](../ui.lm2#L12750):**

```lm2
ui\terminal\libvterm\vterm_rect_contains(input_r input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vterm.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-51)

Source: [vterm.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L50) · [vterm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_458aa5ed4a42d0b0"></a>
## `vterm_rect_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rect` | `@VTermRect` | In/out cell rectangle translated by the specified offsets. † |
| `row_delta` | `int` | Signed vertical translation in cell rows. † |
| `col_delta` | `int` | Signed horizontal translation in cell columns. † |

```c
static inline void vterm_rect_move ( VTermRect * rect , int row_delta , int col_delta )
```

move a rect

**Native result:** `void`.

**Call shape [`vterm_rect_move`](../ui.lm2#L12843):**

```lm2
ui\terminal\libvterm\vterm_rect_move(input_rect input_row_delta input_col_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [vterm.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Finclude%2Fvterm.h&lang=en#line-58)

Source: [vterm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L57) · [vterm.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_045d2378cdbcc563"></a>
## `vterm_screen_convert_color_to_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@const_VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `col` | `@VTermColor` | In/out colour whose palette-index representation is resolved to RGB. † |

```c
void vterm_screen_convert_color_to_rgb ( const VTermScreen * screen , VTermColor * col )
```

Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.

**Native result:** `void`.

**Call shape [`vterm_screen_convert_color_to_rgb`](../ui.lm2#L13231):**

```lm2
ui\terminal\libvterm\vterm_screen_convert_color_to_rgb(input_screen input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1155)

Source: [vterm.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L602) · [vterm.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_05c683806eaffc60"></a>
## `vterm_screen_enable_altscreen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `altscreen` | `int` | Nonzero enables support for a separate alternate screen buffer. † |

```c
void vterm_screen_enable_altscreen ( VTermScreen * screen , int altscreen )
```

Back-compat alias for the brief time it was in 0.3-RC1

**Native result:** `void`.

**Call shape [`vterm_screen_enable_altscreen`](../ui.lm2#L12866):**

```lm2
ui\terminal\libvterm\vterm_screen_enable_altscreen(input_screen input_altscreen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1043)

Source: [vterm.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L556) · [vterm.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_ed1341e7a5f773e4"></a>
## `vterm_screen_enable_reflow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `reflow` | `native_bool` | True enables rewrapping screen content when terminal width changes. † |

```c
void vterm_screen_enable_reflow ( VTermScreen * screen , bool reflow )
```

**Native result:** `void`.

**Call shape [`vterm_screen_enable_reflow`](../ui.lm2#L12887):**

```lm2
ui\terminal\libvterm\vterm_screen_enable_reflow(input_screen input_reflow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1032)

Source: [vterm.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fd754292cb5c7dd3"></a>
## `vterm_screen_flush_damage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |

```c
void vterm_screen_flush_damage ( VTermScreen * screen )
```

**Native result:** `void`.

**Call shape [`vterm_screen_flush_damage`](../ui.lm2#L13438):**

```lm2
ui\terminal\libvterm\vterm_screen_flush_damage(input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1074)

Source: [vterm.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_683b0a4f8e541da8"></a>
## `vterm_screen_get_attrs_extent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@const_VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `extent` | `@VTermRect` | Receives the cell rectangle sharing the selected attributes around the position. † |
| `pos` | `VTermPos` | Screen-cell row and column to inspect. † |
| `attrs` | `VTermAttrMask` | Attribute mask selecting which text properties define the matching extent. † |

**LMX result type:** `int`.

```c
int vterm_screen_get_attrs_extent ( const VTermScreen * screen , VTermRect * extent , VTermPos pos , VTermAttrMask attrs )
```

**Native result:** `int`.

**Call shape [`vterm_screen_get_attrs_extent`](../ui.lm2#L13247):**

```lm2
ui\terminal\libvterm\vterm_screen_get_attrs_extent(input_screen input_extent input_pos input_attrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1127)

Source: [vterm.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_c0e2b2ac90c6fc92"></a>
## `vterm_screen_get_cbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |

**LMX result type:** `@`.

```c
void * vterm_screen_get_cbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Call shape [`vterm_screen_get_cbdata`](../ui.lm2#L13425):**

```lm2
ui\terminal\libvterm\vterm_screen_get_cbdata(input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1059)

Source: [vterm.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_785d273718067876"></a>
## `vterm_screen_get_cell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@const_VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `pos` | `VTermPos` | Screen-cell row and column to inspect. † |
| `cell` | `@VTermScreenCell` | Receives the cell's characters, width, text attributes and colours. † |

**LMX result type:** `int`.

```c
int vterm_screen_get_cell ( const VTermScreen * screen , VTermPos pos , VTermScreenCell * cell )
```

Copy internal to external representation of a screen cell

**Native result:** `int`.

**Call shape [`vterm_screen_get_cell`](../ui.lm2#L13219):**

```lm2
ui\terminal\libvterm\vterm_screen_get_cell(input_screen input_pos input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-971)

Source: [screen.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/src/screen.c#L970) · [vterm.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_7fa46852b5b4ab83"></a>
## `vterm_screen_get_chars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@const_VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `chars` | `@uint32_t` | Destination array for Unicode code points extracted from the screen region. † |
| `len` | `size_t` | Capacity of the destination array in Unicode code points. † |
| `rect` | `const_VTermRect` | Cell rectangle from which text is extracted. † |

**LMX result type:** `size_t`.

```c
size_t vterm_screen_get_chars ( const VTermScreen * screen , uint32_t * chars , size_t len , const VTermRect rect )
```

Neither of these functions NUL-terminate the buffer

**Native result:** `size_t`.

**Call shape [`vterm_screen_get_chars`](../ui.lm2#L13280):**

```lm2
ui\terminal\libvterm\vterm_screen_get_chars(input_screen input_chars input_len input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-960)

Source: [vterm.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L575) · [vterm.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_b3d6ef158424b050"></a>
## `vterm_screen_get_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@const_VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `len` | `size_t` | Capacity in bytes of the destination UTF-8 text buffer. † |
| `rect` | `const_VTermRect` | Cell rectangle from which text is extracted. † |

**LMX result type:** `size_t`.

```c
size_t vterm_screen_get_text ( const VTermScreen * screen , char * str , size_t len , const VTermRect rect )
```

**Native result:** `size_t`.

**Call shape [`vterm_screen_get_text`](../ui.lm2#L13263):**

```lm2
ui\terminal\libvterm\vterm_screen_get_text(input_screen input_str input_len input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-965)

Source: [vterm.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_cd6e95f0fd7d1944"></a>
## `vterm_screen_get_unrecognised_fbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |

**LMX result type:** `@`.

```c
void * vterm_screen_get_unrecognised_fbdata ( VTermScreen * screen )
```

**Native result:** `void *`.

**Call shape [`vterm_screen_get_unrecognised_fbdata`](../ui.lm2#L13430):**

```lm2
ui\terminal\libvterm\vterm_screen_get_unrecognised_fbdata(input_screen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1069)

Source: [vterm.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_1efba1fdf20de5cb"></a>
## `vterm_screen_is_eol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@const_VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `pos` | `VTermPos` | Screen-cell row and column to inspect. † |

**LMX result type:** `int`.

```c
int vterm_screen_is_eol ( const VTermScreen * screen , VTermPos pos )
```

**Native result:** `int`.

**Call shape [`vterm_screen_is_eol`](../ui.lm2#L13204):**

```lm2
ui\terminal\libvterm\vterm_screen_is_eol(input_screen input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1009)

Source: [vterm.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_5ce61d39f0b6a75b"></a>
## `vterm_screen_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `hard` | `int` | Nonzero requests a full reset, while zero performs a soft reset. † |

```c
void vterm_screen_reset ( VTermScreen * screen , int hard )
```

**Native result:** `void`.

**Call shape [`vterm_screen_reset`](../ui.lm2#L12876):**

```lm2
ui\terminal\libvterm\vterm_screen_reset(input_screen input_hard)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-902)

Source: [vterm.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_f0098d09cae5d12a"></a>
## `vterm_screen_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `callbacks` | `@const_VTermScreenCallbacks` | Screen callback table handling damage, scrolling, cursor movement and screen properties. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_screen_set_callbacks ( VTermScreen * screen , const VTermScreenCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_screen_set_callbacks`](../ui.lm2#L12914):**

```lm2
ui\terminal\libvterm\vterm_screen_set_callbacks(input_screen input_callbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1053)

Source: [vterm.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_aee53d16e0045d42"></a>
## `vterm_screen_set_damage_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `size` | `VTermDamageSize` | Granularity used to merge damaged screen regions before notification. † |

```c
void vterm_screen_set_damage_merge ( VTermScreen * screen , VTermDamageSize size )
```

**Native result:** `void`.

**Call shape [`vterm_screen_set_damage_merge`](../ui.lm2#L12854):**

```lm2
ui\terminal\libvterm\vterm_screen_set_damage_merge(input_screen input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1091)

Source: [vterm.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_2cffd7d8c381b9e0"></a>
## `vterm_screen_set_default_colors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `default_fg` | `@const_VTermColor` | Default foreground colour used by terminal text. † |
| `default_bg` | `@const_VTermColor` | Default background colour used by terminal cells. † |

```c
void vterm_screen_set_default_colors ( VTermScreen * screen , const VTermColor * default_fg , const VTermColor * default_bg )
```

Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)

**Native result:** `void`.

**Call shape [`vterm_screen_set_default_colors`](../ui.lm2#L12901):**

```lm2
ui\terminal\libvterm\vterm_screen_set_default_colors(input_screen input_default_fg input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1172)

Source: [vterm.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L608) · [vterm.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_886cfa9f8a24aec6"></a>
## `vterm_screen_set_unrecognised_fallbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `screen` | `@VTermScreen` | Terminal-screen layer retaining cells, damage tracking and screen callbacks. † |
| `fallbacks` | `@const_VTermStateFallbacks` | Fallback callback table for escape sequences not handled by the normal state parser. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_screen_set_unrecognised_fallbacks ( VTermScreen * screen , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_screen_set_unrecognised_fallbacks`](../ui.lm2#L12927):**

```lm2
ui\terminal\libvterm\vterm_screen_set_unrecognised_fallbacks(input_screen input_fallbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [screen.c:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fscreen.c&lang=en#line-1064)

Source: [vterm.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fccd963344d5302c"></a>
## `vterm_scroll_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rect` | `VTermRect` | Cell rectangle within which scrolling and exposed-area erasure occur. † |
| `downward` | `int` | Signed vertical scroll displacement in rows. † |
| `rightward` | `int` | Signed horizontal scroll displacement in columns. † |
| `moverect` | `vterm_scroll_rect_moverect_callback` | Callback moving the preserved cell rectangle to its new position. † |
| `eraserect` | `vterm_scroll_rect_eraserect_callback` | Callback clearing the rectangle exposed by scrolling. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_scroll_rect ( VTermRect rect , int downward , int rightward , int ( * moverect ) ( VTermRect src , VTermRect dest , void * user ) , int ( * eraserect ) ( VTermRect rect , int selective , void * user ) , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_scroll_rect`](../ui.lm2#L12784):**

```lm2
ui\terminal\libvterm\vterm_scroll_rect(input_rect input_downward input_rightward input_moverect input_eraserect input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-305)

Source: [vterm.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_b7a6ef968218c237"></a>
## `vterm_set_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `rows` | `int` | Terminal height measured in character-cell rows. † |
| `cols` | `int` | Terminal width measured in character-cell columns. † |

```c
void vterm_set_size ( VTerm * vt , int rows , int cols )
```

**Native result:** `void`.

**Call shape [`vterm_set_size`](../ui.lm2#L13095):**

```lm2
ui\terminal\libvterm\vterm_set_size(input_vt input_rows input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-116)

Source: [vterm.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_ca8bfde612dab884"></a>
## `vterm_set_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vt` | `@VTerm` | Virtual terminal instance retaining its dimensions, parser and input/output state. † |
| `is_utf8` | `int` | Nonzero selects UTF-8 input decoding and zero selects the terminal's byte mode. † |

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

**Call shape [`vterm_set_utf8`](../ui.lm2#L13082):**

```lm2
ui\terminal\libvterm\vterm_set_utf8(input_vt input_is_utf8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [vterm.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fvterm.c&lang=en#line-133)

Source: [vterm.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) · [vterm-dump.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libvterm/bin/vterm-dump.c#L229)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_8c9ee29f273bbf0e"></a>
## `vterm_state_convert_color_to_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_VTermState` | is the VTermState instance from which the colour palette should be extracted. |
| `col` | `@VTermColor` | is a pointer at the VTermColor instance that should be converted to an RGB colour. |

```c
void vterm_state_convert_color_to_rgb ( const VTermState * state , VTermColor * col )
```

Makes sure that the given color `col` is indeed an RGB colour. After this function returns, VTERM_COLOR_IS_RGB(col) will return true, while all other flags stored in `col->type` will have been reset.

**Native result:** `void`.

**Call shape [`vterm_state_convert_color_to_rgb`](../ui.lm2#L13332):**

```lm2
ui\terminal\libvterm\vterm_state_convert_color_to_rgb(input_state input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-263)

Source: [vterm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L478) · [vterm.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_faf312a9966e23c4"></a>
## `vterm_state_focus_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |

```c
void vterm_state_focus_in ( VTermState * state )
```

**Native result:** `void`.

**Call shape [`vterm_state_focus_in`](../ui.lm2#L13461):**

```lm2
ui\terminal\libvterm\vterm_state_focus_in(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2239)

Source: [vterm.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_a14240399b2d9956"></a>
## `vterm_state_focus_out`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |

```c
void vterm_state_focus_out ( VTermState * state )
```

**Native result:** `void`.

**Call shape [`vterm_state_focus_out`](../ui.lm2#L13466):**

```lm2
ui\terminal\libvterm\vterm_state_focus_out(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2245)

Source: [vterm.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_c137b70e854df2ee"></a>
## `vterm_state_get_cbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |

**LMX result type:** `@`.

```c
void * vterm_state_get_cbdata ( VTermState * state )
```

**Native result:** `void *`.

**Call shape [`vterm_state_get_cbdata`](../ui.lm2#L13448):**

```lm2
ui\terminal\libvterm\vterm_state_get_cbdata(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2159)

Source: [vterm.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_34ca528ffcc31c4e"></a>
## `vterm_state_get_cursorpos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `cursorpos` | `@VTermPos` | Receives the current cursor row and column. † |

```c
void vterm_state_get_cursorpos ( const VTermState * state , VTermPos * cursorpos )
```

**Native result:** `void`.

**Call shape [`vterm_state_get_cursorpos`](../ui.lm2#L13356):**

```lm2
ui\terminal\libvterm\vterm_state_get_cursorpos(input_state input_cursorpos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2139)

Source: [vterm.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_3e04f86b8912a23e"></a>
## `vterm_state_get_default_colors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `default_fg` | `@VTermColor` | Receives the default foreground colour. † |
| `default_bg` | `@VTermColor` | Receives the default background colour. † |

```c
void vterm_state_get_default_colors ( const VTermState * state , VTermColor * default_fg , VTermColor * default_bg )
```

**Native result:** `void`.

**Call shape [`vterm_state_get_default_colors`](../ui.lm2#L13345):**

```lm2
ui\terminal\libvterm\vterm_state_get_default_colors(input_state input_default_fg input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-231)

Source: [vterm.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fb542d4f37658ab1"></a>
## `vterm_state_get_lineinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `row` | `int` | Zero-based row whose line-mode information is queried. † |

**LMX result type:** `@const_VTermLineInfo`.

```c
const VTermLineInfo * vterm_state_get_lineinfo ( const VTermState * state , int row )
```

**Native result:** `const VTermLineInfo *`.

**Call shape [`vterm_state_get_lineinfo`](../ui.lm2#L13306):**

```lm2
ui\terminal\libvterm\vterm_state_get_lineinfo(input_state input_row)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2251)

Source: [vterm.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_bf437423a05bbe50"></a>
## `vterm_state_get_palette_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `index` | `int` | Colour-palette entry index. † |
| `col` | `@VTermColor` | Receives the colour stored at the requested palette index. † |

```c
void vterm_state_get_palette_color ( const VTermState * state , int index , VTermColor * col )
```

**Native result:** `void`.

**Call shape [`vterm_state_get_palette_color`](../ui.lm2#L13319):**

```lm2
ui\terminal\libvterm\vterm_state_get_palette_color(input_state input_index input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-237)

Source: [vterm.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_fa8c8c1620e2089c"></a>
## `vterm_state_get_penattr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@const_VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `attr` | `VTermAttr` | Text-pen attribute identifier, such as bold, underline or foreground colour. † |
| `val` | `@VTermValue` | Receives the selected text attribute in its corresponding value representation. † |

**LMX result type:** `int`.

```c
int vterm_state_get_penattr ( const VTermState * state , VTermAttr attr , VTermValue * val )
```

**Native result:** `int`.

**Call shape [`vterm_state_get_penattr`](../ui.lm2#L13294):**

```lm2
ui\terminal\libvterm\vterm_state_get_penattr(input_state input_attr input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-551)

Source: [vterm.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_c4a6ca7ba3adeca6"></a>
## `vterm_state_get_unrecognised_fbdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |

**LMX result type:** `@`.

```c
void * vterm_state_get_unrecognised_fbdata ( VTermState * state )
```

**Native result:** `void *`.

**Call shape [`vterm_state_get_unrecognised_fbdata`](../ui.lm2#L13453):**

```lm2
ui\terminal\libvterm\vterm_state_get_unrecognised_fbdata(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2176)

Source: [vterm.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_19941ef2b7805c22"></a>
## `vterm_state_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `hard` | `int` | Nonzero requests a full reset, while zero performs a soft reset. † |

```c
void vterm_state_reset ( VTermState * state , int hard )
```

**Native result:** `void`.

**Call shape [`vterm_state_reset`](../ui.lm2#L12975):**

```lm2
ui\terminal\libvterm\vterm_state_reset(input_state input_hard)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2072)

Source: [vterm.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_28bf56124e7472eb"></a>
## `vterm_state_send_selection`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `mask` | `VTermSelectionMask` | Selection-target mask identifying the clipboard or other selection destination. † |
| `frag` | `VTermStringFragment` | Text fragment and continuation flags forming the transmitted selection content. † |

```c
void vterm_state_send_selection ( VTermState * state , VTermSelectionMask mask , VTermStringFragment frag )
```

**Native result:** `void`.

**Call shape [`vterm_state_send_selection`](../ui.lm2#L12954):**

```lm2
ui\terminal\libvterm\vterm_state_send_selection(input_state input_mask input_frag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2268)

Source: [vterm.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_11e3f68f71657fea"></a>
## `vterm_state_set_bold_highbright`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `bold_is_highbright` | `int` | Nonzero maps bold low-index colours to the bright palette range. † |

```c
void vterm_state_set_bold_highbright ( VTermState * state , int bold_is_highbright )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_bold_highbright`](../ui.lm2#L12965):**

```lm2
ui\terminal\libvterm\vterm_state_set_bold_highbright(input_state input_bold_is_highbright)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-271)

Source: [vterm.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_63fc385ca2cbf368"></a>
## `vterm_state_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `callbacks` | `@const_VTermStateCallbacks` | State callback table for cursor, text, mode, property and scrolling changes. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_state_set_callbacks ( VTermState * state , const VTermStateCallbacks * callbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_callbacks`](../ui.lm2#L13031):**

```lm2
ui\terminal\libvterm\vterm_state_set_callbacks(input_state input_callbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2144)

Source: [vterm.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_6d26dc0bcdfb03b0"></a>
## `vterm_state_set_default_colors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `default_fg` | `@const_VTermColor` | Default foreground colour used by terminal text. † |
| `default_bg` | `@const_VTermColor` | Default background colour used by terminal cells. † |

```c
void vterm_state_set_default_colors ( VTermState * state , const VTermColor * default_fg , const VTermColor * default_bg )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_default_colors`](../ui.lm2#L13001):**

```lm2
ui\terminal\libvterm\vterm_state_set_default_colors(input_state input_default_fg input_default_bg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-242)

Source: [vterm.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_487c619a32b5f535"></a>
## `vterm_state_set_palette_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `index` | `int` | Colour-palette entry index. † |
| `col` | `@const_VTermColor` | New colour assigned to the selected palette entry. † |

```c
void vterm_state_set_palette_color ( VTermState * state , int index , const VTermColor * col )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_palette_color`](../ui.lm2#L12988):**

```lm2
ui\terminal\libvterm\vterm_state_set_palette_color(input_state input_index input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pen.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fpen.c&lang=en#line-257)

Source: [vterm.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_da1727c93f89e1a5"></a>
## `vterm_state_set_selection_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `callbacks` | `@const_VTermSelectionCallbacks` | Callback table for terminal selection and clipboard operations. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |
| `buffer` | `@char` | Caller-provided working buffer for selection text processing. † |
| `buflen` | `size_t` | Selection working-buffer capacity in bytes. † |

```c
void vterm_state_set_selection_callbacks ( VTermState * state , const VTermSelectionCallbacks * callbacks , void * user , char * buffer , size_t buflen )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_selection_callbacks`](../ui.lm2#L13018):**

```lm2
ui\terminal\libvterm\vterm_state_set_selection_callbacks(input_state input_callbacks input_user input_buffer input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2256)

Source: [vterm.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_8c3ccc8ff2f4f1e0"></a>
## `vterm_state_set_termprop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `prop` | `VTermProp` | Terminal-property identifier selecting cursor, title, alternate-screen or another terminal property. † |
| `val` | `@VTermValue` | New property value in the representation required by the selected property. † |

**LMX result type:** `int`.

```c
int vterm_state_set_termprop ( VTermState * state , VTermProp prop , VTermValue * val )
```

**Native result:** `int`.

**Call shape [`vterm_state_set_termprop`](../ui.lm2#L12941):**

```lm2
ui\terminal\libvterm\vterm_state_set_termprop(input_state input_prop input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2181)

Source: [vterm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)


<a id="method-capi_ea995af0b7f35903"></a>
## `vterm_state_set_unrecognised_fallbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@VTermState` | Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. † |
| `fallbacks` | `@const_VTermStateFallbacks` | Fallback callback table for escape sequences not handled by the normal state parser. † |
| `user` | `@` | Application context passed unchanged to the installed terminal callbacks. † |

```c
void vterm_state_set_unrecognised_fallbacks ( VTermState * state , const VTermStateFallbacks * fallbacks , void * user )
```

**Native result:** `void`.

**Call shape [`vterm_state_set_unrecognised_fallbacks`](../ui.lm2#L13044):**

```lm2
ui\terminal\libvterm\vterm_state_set_unrecognised_fallbacks(input_state input_fallbacks input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [state.c:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibvterm%2Fsrc%2Fstate.c&lang=en#line-2164)

Source: [vterm.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) · [Author's source: libvterm](https://www.leonerd.org.uk/code/libvterm/)
