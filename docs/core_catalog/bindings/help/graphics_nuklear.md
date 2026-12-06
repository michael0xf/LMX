# graphics:nuklear — method reference

Pinned source version: `v4.13.4`. License: MIT OR Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_4751e2be561dd940"></a>
## `nk__begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_command * nk__begin ( struct nk_context * )
```

Returns a draw command list iterator to iterate all draw commands accumulated over one frame.

```c
const struct nk_command* nk__begin(struct nk_context*);
```

**Result:** draw command pointer pointing to the first command inside the draw command list

**Call shape:**

```lm2
ui\nuklear\nk__begin(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1226](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1226) · [nuklear.h:1239](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239)


<a id="method-capi_0a5c906e0133d699"></a>
## `nk__draw_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_draw_command * nk__draw_begin ( const struct nk_context * , const struct nk_buffer * )
```

Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer

```c
const struct nk_draw_command* nk__draw_begin(const struct nk_context*, const struct nk_buffer*);
```

**Result:** vertex draw command pointer pointing to the first command inside the vertex draw command buffer

**Call shape:**

```lm2
ui\nuklear\nk__draw_begin(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1301](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1301) · [nuklear.h:1314](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1314)


<a id="method-capi_090abb47290cb244"></a>
## `nk__draw_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_draw_command * nk__draw_end ( const struct nk_context * , const struct nk_buffer * )
```

# # nk__draw_end

**Result:** the vertex draw command at the end of the vertex draw command buffer

```c
const struct nk_draw_command* nk__draw_end(const struct nk_context *ctx, const struct nk_buffer *buf);
```

Parameter   | Description
------------|-----------------------------------------------------------
vertex draw command pointer pointing to the end of the last vertex draw command inside the vertex draw command buffer

**Call shape:**

```lm2
ui\nuklear\nk__draw_end(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1316](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1316) · [nuklear.h:1333](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1333)


<a id="method-capi_c66e3e7d0f41a2f9"></a>
## `nk__draw_list_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_draw_list *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_draw_command * nk__draw_list_begin ( const struct nk_draw_list * , const struct nk_buffer * )
```

drawing

**Native result:** `const struct nk_draw_command *`.

**Call shape:**

```lm2
ui\nuklear\nk__draw_list_begin(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5094](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5094) · [nuklear.h:5096](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5096)


<a id="method-capi_fe1690feace5f35e"></a>
## `nk__draw_list_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_draw_list *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_draw_command * nk__draw_list_end ( const struct nk_draw_list * , const struct nk_buffer * )
```

**Native result:** `const struct nk_draw_command *`.

**Call shape:**

```lm2
ui\nuklear\nk__draw_list_end(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5098](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5098)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4f45640f3264e72"></a>
## `nk__draw_list_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_draw_command *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_draw_list *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_draw_command * nk__draw_list_next ( const struct nk_draw_command * , const struct nk_buffer * , const struct nk_draw_list * )
```

**Native result:** `const struct nk_draw_command *`.

**Call shape:**

```lm2
ui\nuklear\nk__draw_list_next(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5097](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5097)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dd132601429835f"></a>
## `nk__draw_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_draw_command *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_draw_command * nk__draw_next ( const struct nk_draw_command * , const struct nk_buffer * , const struct nk_context * )
```

# # nk__draw_next Increments the vertex draw command buffer iterator

```c
const struct nk_draw_command* nk__draw_next(const struct nk_draw_command*, const struct nk_buffer*, const struct nk_context*);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** vertex draw command pointer pointing to the end of the last vertex draw command inside the vertex draw command buffer

**Call shape:**

```lm2
ui\nuklear\nk__draw_next(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1335](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1335) · [nuklear.h:1352](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1352)


<a id="method-capi_e1d2945d4acfb543"></a>
## `nk__next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_command *` | Parameter of the source C declaration. |

```c
NK_API const struct nk_command * nk__next ( struct nk_context * , const struct nk_command * )
```

Returns draw command pointer pointing to the next command inside the draw command list

```c
const struct nk_command* nk__next(struct nk_context*, const struct nk_command*);
```

**Result:** draw command pointer pointing to the next command inside the draw command list

**Call shape:**

```lm2
ui\nuklear\nk__next(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1241](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1241) · [nuklear.h:1254](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254)


<a id="method-capi_1781e192a863ac77"></a>
## `nk_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `title` | `const char *` | [in] \| Window title and identifier. Needs to be persistent over frames to identify the window |
| `bounds` | `struct nk_rect` | [in] \| Initial position and window size. However if you do not define `NK_WINDOW_SCALABLE` or `NK_WINDOW_MOVABLE` you can set window position and size every frame |
| `flags` | `nk_flags` | [in] \| Window flags defined in the nk_panel_flags section with a number of different window behaviors |

```c
NK_API nk_bool nk_begin ( struct nk_context * ctx , const char * title , struct nk_rect bounds , nk_flags flags )
```

# # nk_begin Starts a new window; needs to be called every frame for every window (unless hidden) or otherwise the window gets removed

```c
nk_bool nk_begin(struct nk_context *ctx, const char *title, struct nk_rect bounds, nk_flags flags);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if the window can be filled up with widgets from this point
until `nk_end` or `false(0)` otherwise for example if minimized

**Upstream usage excerpt:**

```c
/* nuklear - v1.00 - public domain */
static void
calculator(struct nk_context *ctx)
{
    if (nk_begin(ctx, "Calculator", nk_rect(10, 10, 180, 250),
        NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE))
    {
        static int set = 0, prev = 0, op = 0;
        static const char numbers[] = "789456123";
        static const char ops[] = "+-*/";
        static double a = 0, b = 0;
        static double *current = &a;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_begin(ctx := input_ctx; title := input_title; bounds := input_bounds; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1539](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1539) · [nuklear.h:1559](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559) · [calculator.c:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L5)


<a id="method-capi_401c05d6bc0b40fc"></a>
## `nk_begin_titled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Window identifier. Needs to be persistent over frames to identify the window |
| `title` | `const char *` | [in] \| Window title displayed inside header if flag `NK_WINDOW_TITLE` or either `NK_WINDOW_CLOSABLE` or `NK_WINDOW_MINIMIZED` was set |
| `bounds` | `struct nk_rect` | [in] \| Initial position and window size. However if you do not define `NK_WINDOW_SCALABLE` or `NK_WINDOW_MOVABLE` you can set window position and size every frame |
| `flags` | `nk_flags` | [in] \| Window flags defined in the nk_panel_flags section with a number of different window behaviors |

```c
NK_API nk_bool nk_begin_titled ( struct nk_context * ctx , const char * name , const char * title , struct nk_rect bounds , nk_flags flags )
```

# # nk_begin_titled Extended window start with separated title and identifier to allow multiple windows with same title but not name

```c
nk_bool nk_begin_titled(struct nk_context *ctx, const char *name, const char *title, struct nk_rect bounds, nk_flags flags);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if the window can be filled up with widgets from this point
until `nk_end` or `false(0)` otherwise for example if minimized

**Call shape:**

```lm2
ui\nuklear\nk_begin_titled(ctx := input_ctx; name := input_name; title := input_title; bounds := input_bounds; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1561](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1561) · [nuklear.h:1582](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)


<a id="method-capi_e76474596bd4cfc3"></a>
## `nk_buffer_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_clear ( struct nk_buffer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_clear(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62b3da4a532fcdc9"></a>
## `nk_buffer_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_free ( struct nk_buffer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99edc7a4026c9623"></a>
## `nk_buffer_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_memory_status *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_info ( struct nk_memory_status * , const struct nk_buffer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_info(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02a7b11c0ca4fdf3"></a>
## `nk_buffer_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_allocator *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_init ( struct nk_buffer * , const struct nk_allocator * , nk_size size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_init(arg1 := input_arg1; arg2 := input_arg2; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5896db6b37bc2a1c"></a>
## `nk_buffer_init_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_init_default ( struct nk_buffer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_init_default(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4458](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46ccd7f699686cfc"></a>
## `nk_buffer_init_fixed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `memory` | `void *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_init_fixed ( struct nk_buffer * , void * memory , nk_size size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_init_fixed(arg1 := input_arg1; memory := input_memory; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89300d788921dd2e"></a>
## `nk_buffer_mark`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `type` | `enum nk_buffer_allocation_type` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_mark ( struct nk_buffer * , enum nk_buffer_allocation_type type )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_mark(arg1 := input_arg1; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13e4844b579162fe"></a>
## `nk_buffer_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API void * nk_buffer_memory ( struct nk_buffer * )
```

**Native result:** `void *`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_memory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64ee602cbaa3f5d6"></a>
## `nk_buffer_memory_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API const void * nk_buffer_memory_const ( const struct nk_buffer * )
```

**Native result:** `const void *`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_memory_const(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fea6a344238ea4a7"></a>
## `nk_buffer_push`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `type` | `enum nk_buffer_allocation_type` | Parameter of the source C declaration. |
| `memory` | `const void *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |
| `align` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_push ( struct nk_buffer * , enum nk_buffer_allocation_type type , const void * memory , nk_size size , nk_size align )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_push(arg1 := input_arg1; type := input_type; memory := input_memory; size := input_size; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73b1e58aecc9daae"></a>
## `nk_buffer_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `type` | `enum nk_buffer_allocation_type` | Parameter of the source C declaration. |

```c
NK_API void nk_buffer_reset ( struct nk_buffer * , enum nk_buffer_allocation_type type )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_reset(arg1 := input_arg1; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4465](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e0d237b60e208c44"></a>
## `nk_buffer_total`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_buffer *` | Parameter of the source C declaration. |

```c
NK_API nk_size nk_buffer_total ( const struct nk_buffer * )
```

**Native result:** `nk_size`.

**Call shape:**

```lm2
ui\nuklear\nk_buffer_total(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2aadb8d339da16d"></a>
## `nk_button_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_color ( struct nk_context * , struct nk_color )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        updated = it;
    }

    /* ================= NODE CONTENT =====================*/
    nk_layout_row_dynamic(ctx, 25, 1);
    nk_button_color(ctx, it->color);
    it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
    it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
    it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
    it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
    /* ====================================================*/
    nk_group_end(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_button_color(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3407](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3407) · [node_editor.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_669a3ac3f8f755da"></a>
## `nk_button_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_image ( struct nk_context * , struct nk_image img )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_image(arg1 := input_arg1; img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3409](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3409)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2ca9534610702bb"></a>
## `nk_button_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_image_label ( struct nk_context * , struct nk_image img , const char * , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_image_label(arg1 := input_arg1; img := input_img; arg3 := input_arg3; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3412](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3412)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a53d326aed207009"></a>
## `nk_button_image_label_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |
| `arg4` | `const char *` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_image_label_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img , const char * , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_image_label_styled(arg1 := input_arg1; arg2 := input_arg2; img := input_img; arg4 := input_arg4; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3420](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3420)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd62c03b54494562"></a>
## `nk_button_image_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_image_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_image_styled(arg1 := input_arg1; arg2 := input_arg2; img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3417](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3417)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a79b53754dffbc6"></a>
## `nk_button_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_image_text ( struct nk_context * , struct nk_image img , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_image_text(arg1 := input_arg1; img := input_img; arg3 := input_arg3; arg4 := input_arg4; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3413](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3413)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1ee757b274b5182"></a>
## `nk_button_image_text_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |
| `arg4` | `const char *` | Parameter of the source C declaration. |
| `arg5` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_image_text_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_image_text_styled(arg1 := input_arg1; arg2 := input_arg2; img := input_img; arg4 := input_arg4; arg5 := input_arg5; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3421](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3421)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5540182530b783ad"></a>
## `nk_button_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_label ( struct nk_context * , const char * title )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

nk_layout_row_dynamic(ctx, 35, 4);
for (i = 0; i < 16; ++i) {
    if (i >= 12 && i < 15) {
        if (i > 12) continue;
        if (nk_button_label(ctx, "C")) {
            a = b = op = 0; current = &a; set = 0;
        } if (nk_button_label(ctx, "0")) {
            *current = *current*10.0f; set = 0;
        } if (nk_button_label(ctx, "=")) {
            solve = 1; prev = op; op = 0;
        }
    } else if (((i+1) % 4)) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_button_label(arg1 := input_arg1; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3406](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3406) · [calculator.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a49bda552f27b8d"></a>
## `nk_button_label_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_label_styled ( struct nk_context * , const struct nk_style_button * , const char * title )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_label_styled(arg1 := input_arg1; arg2 := input_arg2; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3415](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3415)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2e8a8b76dcd5aee"></a>
## `nk_button_pop_behavior`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_pop_behavior ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_pop_behavior(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3424](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3424)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_29170fb70026f651"></a>
## `nk_button_push_behavior`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_button_behavior` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_push_behavior ( struct nk_context * , enum nk_button_behavior )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_push_behavior(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3423](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3423)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42dd631e3aa3ca11"></a>
## `nk_button_set_behavior`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_button_behavior` | Parameter of the source C declaration. |

```c
NK_API void nk_button_set_behavior ( struct nk_context * , enum nk_button_behavior )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
{
    /* Buttons Widgets */
    nk_layout_row_static(ctx, 30, 100, 3);
    if (nk_button_label(ctx, "Button"))
        fprintf(stdout, "Button pressed!\n");
    nk_button_set_behavior(ctx, NK_BUTTON_REPEATER);
    if (nk_button_label(ctx, "Repeater"))
        fprintf(stdout, "Repeater is being pressed!\n");
    nk_button_set_behavior(ctx, NK_BUTTON_DEFAULT);
    nk_button_color(ctx, nk_rgb(0,0,255));

    nk_layout_row_static(ctx, 25, 25, 8);
    nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_SOLID);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_button_set_behavior(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3422](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3422) · [overview.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_190b7df37937f621"></a>
## `nk_button_symbol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_symbol ( struct nk_context * , enum nk_symbol_type )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    fprintf(stdout, "Repeater is being pressed!\n");
nk_button_set_behavior(ctx, NK_BUTTON_DEFAULT);
nk_button_color(ctx, nk_rgb(0,0,255));

nk_layout_row_static(ctx, 25, 25, 8);
nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_SOLID);
nk_button_symbol(ctx, NK_SYMBOL_RECT_SOLID);
nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_OUTLINE);
nk_button_symbol(ctx, NK_SYMBOL_RECT_OUTLINE);
nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_UP);
nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_RIGHT);
nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_DOWN);
nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_button_symbol(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3408](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3408) · [overview.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6116f36634073d55"></a>
## `nk_button_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    nk_button_symbol(ctx, NK_SYMBOL_UNDERSCORE);
    nk_button_symbol(ctx, NK_SYMBOL_PLUS);
    nk_button_symbol(ctx, NK_SYMBOL_MINUS);

    nk_layout_row_static(ctx, 30, 100, 2);
    nk_button_symbol_label(ctx, NK_SYMBOL_TRIANGLE_LEFT, "prev", NK_TEXT_RIGHT);
    nk_button_symbol_label(ctx, NK_SYMBOL_TRIANGLE_RIGHT, "next", NK_TEXT_LEFT);

    nk_tree_pop(ctx);
}

if (nk_tree_push(ctx, NK_TREE_NODE, "Basic", NK_MINIMIZED))
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_button_symbol_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3410](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3410) · [overview.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_385de5a965399f1b"></a>
## `nk_button_symbol_label_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `style` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `symbol` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_symbol_label_styled ( struct nk_context * ctx , const struct nk_style_button * style , enum nk_symbol_type symbol , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_symbol_label_styled(ctx := input_ctx; style := input_style; symbol := input_symbol; title := input_title; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3419](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3419)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e27ea3ac1b836cde"></a>
## `nk_button_symbol_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `arg3` | `enum nk_symbol_type` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_symbol_styled ( struct nk_context * , const struct nk_style_button * , enum nk_symbol_type )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_symbol_styled(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3416](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3416)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f84ab1d01417d6ac"></a>
## `nk_button_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3411](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3411)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac6fe29bf7bb8123"></a>
## `nk_button_symbol_text_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `arg3` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg4` | `const char *` | Parameter of the source C declaration. |
| `arg5` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_symbol_text_styled ( struct nk_context * , const struct nk_style_button * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_symbol_text_styled(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3418](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3418)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d0fbf4f5f440f9f"></a>
## `nk_button_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_text ( struct nk_context * , const char * title , int len )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        *current = *current*10.0f; set = 0;
    } if (nk_button_label(ctx, "=")) {
        solve = 1; prev = op; op = 0;
    }
} else if (((i+1) % 4)) {
    if (nk_button_text(ctx, &numbers[(i/4)*3+i%4], 1)) {
        *current = *current * 10.0f + numbers[(i/4)*3+i%4] - '0';
        set = 0;
    }
} else if (nk_button_text(ctx, &ops[i/4], 1)) {
    if (!set) {
        if (current != &b) {
            current = &b;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_button_text(arg1 := input_arg1; title := input_title; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3405](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3405) · [calculator.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d097665d9fa6207d"></a>
## `nk_button_text_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_button *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_button_text_styled ( struct nk_context * , const struct nk_style_button * , const char * title , int len )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_button_text_styled(arg1 := input_arg1; arg2 := input_arg2; title := input_title; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3414](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3414)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27bd45722d95311d"></a>
## `nk_chart_add_slot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const enum nk_chart_type` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `min_value` | `float` | Parameter of the source C declaration. |
| `max_value` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_chart_add_slot ( struct nk_context * ctx , const enum nk_chart_type , int count , float min_value , float max_value )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
}

/* mixed chart */
nk_layout_row_dynamic(ctx, 100, 1);
if (nk_chart_begin(ctx, NK_CHART_COLUMN, 32, 0.0f, 1.0f)) {
    nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
    nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
    for (id = 0, i = 0; i < 32; ++i) {
        nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
        nk_chart_push_slot(ctx, (float)cos(id), 1);
        nk_chart_push_slot(ctx, (float)sin(id), 2);
        id += step;
    }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_add_slot(ctx := input_ctx; arg2 := input_arg2; count := input_count; min_value := input_min_value; max_value := input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3768](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3768) · [overview.c:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L769)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b3316e9131ee8ee"></a>
## `nk_chart_add_slot_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const enum nk_chart_type` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |
| `active` | `struct nk_color` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `min_value` | `float` | Parameter of the source C declaration. |
| `max_value` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_chart_add_slot_colored ( struct nk_context * ctx , const enum nk_chart_type , struct nk_color , struct nk_color active , int count , float min_value , float max_value )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_chart_end(ctx);

/* mixed colored chart */
nk_layout_row_dynamic(ctx, 100, 1);
if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
    nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
    nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,255,0), nk_rgb(0,150,0), 32, -1.0f, 1.0f);
    for (id = 0, i = 0; i < 32; ++i) {
        nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
        nk_chart_push_slot(ctx, (float)cos(id), 1);
        nk_chart_push_slot(ctx, (float)sin(id), 2);
        id += step;
    }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_add_slot_colored(ctx := input_ctx; arg2 := input_arg2; arg3 := input_arg3; active := input_active; count := input_count; min_value := input_min_value; max_value := input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3769](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3769) · [overview.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L783)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_865053a488ca5a0b"></a>
## `nk_chart_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_chart_type` | Parameter of the source C declaration. |
| `num` | `int` | Parameter of the source C declaration. |
| `min` | `float` | Parameter of the source C declaration. |
| `max` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_chart_begin ( struct nk_context * , enum nk_chart_type , int num , float min , float max )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    if (nk_tree_state_push(ctx, NK_TREE_TAB, "CHART", &state)) {
        size_t i = 0;
        const float values[]={26.0f,13.0f,30.0f,15.0f,25.0f,10.0f,20.0f,40.0f,12.0f,8.0f,22.0f,28.0f};
        menu_state = MENU_CHART;
        nk_layout_row_dynamic(ctx, 150, 1);
        nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
        for (i = 0; i < NK_LEN(values); ++i)
            nk_chart_push(ctx, values[i]);
        nk_chart_end(ctx);
        nk_tree_pop(ctx);
    } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
    nk_menu_end(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_begin(arg1 := input_arg1; arg2 := input_arg2; num := input_num; min := input_min; max := input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3766](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3766) · [overview.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bed8b4f8030e3121"></a>
## `nk_chart_begin_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_chart_type` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |
| `active` | `struct nk_color` | Parameter of the source C declaration. |
| `num` | `int` | Parameter of the source C declaration. |
| `min` | `float` | Parameter of the source C declaration. |
| `max` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_chart_begin_colored ( struct nk_context * , enum nk_chart_type , struct nk_color , struct nk_color active , int num , float min , float max )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
}
nk_chart_end(ctx);

/* mixed colored chart */
nk_layout_row_dynamic(ctx, 100, 1);
if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
    nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
    nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,255,0), nk_rgb(0,150,0), 32, -1.0f, 1.0f);
    for (id = 0, i = 0; i < 32; ++i) {
        nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
        nk_chart_push_slot(ctx, (float)cos(id), 1);
        nk_chart_push_slot(ctx, (float)sin(id), 2);
        id += step;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_begin_colored(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; active := input_active; num := input_num; min := input_min; max := input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3767](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3767) · [overview.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L782)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b2713901acb3abe"></a>
## `nk_chart_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_chart_end ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
        menu_state = MENU_CHART;
        nk_layout_row_dynamic(ctx, 150, 1);
        nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
        for (i = 0; i < NK_LEN(values); ++i)
            nk_chart_push(ctx, values[i]);
        nk_chart_end(ctx);
        nk_tree_pop(ctx);
    } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
    nk_menu_end(ctx);
}
/* menu widgets */
nk_layout_row_push(ctx, 70);
nk_progress(ctx, &mprog, 100, NK_MODIFIABLE);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3772](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3772) · [overview.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53730b20aa755b1a"></a>
## `nk_chart_push`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_flags nk_chart_push ( struct nk_context * , float )
```

**Native result:** `nk_flags`.

**Upstream usage excerpt:**

```c
        const float values[]={26.0f,13.0f,30.0f,15.0f,25.0f,10.0f,20.0f,40.0f,12.0f,8.0f,22.0f,28.0f};
        menu_state = MENU_CHART;
        nk_layout_row_dynamic(ctx, 150, 1);
        nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
        for (i = 0; i < NK_LEN(values); ++i)
            nk_chart_push(ctx, values[i]);
        nk_chart_end(ctx);
        nk_tree_pop(ctx);
    } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
    nk_menu_end(ctx);
}
/* menu widgets */
nk_layout_row_push(ctx, 70);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_push(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3770](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3770) · [overview.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15f8311bae7e4048"></a>
## `nk_chart_push_slot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `float` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_flags nk_chart_push_slot ( struct nk_context * , float , int )
```

**Native result:** `nk_flags`.

**Upstream usage excerpt:**

```c
nk_layout_row_dynamic(ctx, 100, 1);
if (nk_chart_begin(ctx, NK_CHART_COLUMN, 32, 0.0f, 1.0f)) {
    nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
    nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
    for (id = 0, i = 0; i < 32; ++i) {
        nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
        nk_chart_push_slot(ctx, (float)cos(id), 1);
        nk_chart_push_slot(ctx, (float)sin(id), 2);
        id += step;
    }
}
nk_chart_end(ctx);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_chart_push_slot(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3771](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3771) · [overview.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L772)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e0764138e52335d"></a>
## `nk_check_flags_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `flags` | `unsigned int` | Parameter of the source C declaration. |
| `value` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API unsigned nk_check_flags_label ( struct nk_context * , const char * , unsigned int flags , unsigned int value )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
ui\nuklear\nk_check_flags_label(arg1 := input_arg1; arg2 := input_arg2; flags := input_flags; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3433](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3433)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5033fc37e8d775d8"></a>
## `nk_check_flags_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `flags` | `unsigned int` | Parameter of the source C declaration. |
| `value` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API unsigned nk_check_flags_text ( struct nk_context * , const char * , int , unsigned int flags , unsigned int value )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
ui\nuklear\nk_check_flags_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; flags := input_flags; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3434](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3434)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6445d88bd15ac1c"></a>
## `nk_check_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_check_label ( struct nk_context * , const char * , nk_bool active )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_check_label(arg1 := input_arg1; arg2 := input_arg2; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3430](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3430)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93f7f980e8f45c5d"></a>
## `nk_check_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_check_text ( struct nk_context * , const char * , int , nk_bool active )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_check_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3431](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3431)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0805e5b5f48be561"></a>
## `nk_check_text_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_check_text_align ( struct nk_context * , const char * , int , nk_bool active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_check_text_align(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; active := input_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3432](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3432)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18f1794e22b038e3"></a>
## `nk_checkbox_flags_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `flags` | `unsigned int *` | Parameter of the source C declaration. |
| `value` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_checkbox_flags_label ( struct nk_context * , const char * , unsigned int * flags , unsigned int value )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

/* window flags */
if (nk_tree_push(ctx, NK_TREE_TAB, "Window", NK_MINIMIZED)) {
    nk_layout_row_dynamic(ctx, 30, 2);
    nk_checkbox_label(ctx, "Menu", &show_menu);
    nk_checkbox_flags_label(ctx, "Titlebar", &window_flags, NK_WINDOW_TITLE);
    nk_checkbox_flags_label(ctx, "Border", &window_flags, NK_WINDOW_BORDER);
    nk_checkbox_flags_label(ctx, "Resizable", &window_flags, NK_WINDOW_SCALABLE);
    nk_checkbox_flags_label(ctx, "Movable", &window_flags, NK_WINDOW_MOVABLE);
    nk_checkbox_flags_label(ctx, "No Scrollbar", &window_flags, NK_WINDOW_NO_SCROLLBAR);
    nk_checkbox_flags_label(ctx, "Minimizable", &window_flags, NK_WINDOW_MINIMIZABLE);
    nk_checkbox_flags_label(ctx, "Scale Left", &window_flags, NK_WINDOW_SCALE_LEFT);
    nk_checkbox_label(ctx, "Disable widgets", &disable_widgets);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_checkbox_flags_label(arg1 := input_arg1; arg2 := input_arg2; flags := input_flags; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3439](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3439) · [overview.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee71eed95c34f7af"></a>
## `nk_checkbox_flags_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `flags` | `unsigned int *` | Parameter of the source C declaration. |
| `value` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_checkbox_flags_text ( struct nk_context * , const char * , int , unsigned int * flags , unsigned int value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_checkbox_flags_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; flags := input_flags; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3440](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3440)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2b46fb10d451634"></a>
## `nk_checkbox_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_checkbox_label ( struct nk_context * , const char * , nk_bool * active )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        show_menu = nk_false;
    if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
        show_app_about = nk_true;
    nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
    nk_slider_int(ctx, 0, &slider, 16, 1);
    nk_checkbox_label(ctx, "check", &check);
    nk_menu_end(ctx);
}
/* menu #2 */
nk_layout_row_push(ctx, 60);
if (nk_menu_begin_label(ctx, "ADVANCED", NK_TEXT_LEFT, nk_vec2(200, 600)))
{
    enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_checkbox_label(arg1 := input_arg1; arg2 := input_arg2; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3435](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3435) · [overview.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5907a8a2eddd3d4"></a>
## `nk_checkbox_label_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_checkbox_label_align ( struct nk_context * ctx , const char * label , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
static const float ratio[] = {120, 150};
static int range_int_value_hidden = 2048;

nk_layout_row_dynamic(ctx, 0, 1);
nk_checkbox_label(ctx, "CheckLeft TextLeft", &checkbox_left_text_left);
nk_checkbox_label_align(ctx, "CheckCenter TextRight", &checkbox_centered_text_right, NK_WIDGET_ALIGN_CENTERED | NK_WIDGET_ALIGN_MIDDLE, NK_TEXT_RIGHT);
nk_checkbox_label_align(ctx, "CheckRight TextRight", &checkbox_right_text_right, NK_WIDGET_LEFT, NK_TEXT_RIGHT);
nk_checkbox_label_align(ctx, "CheckRight TextLeft", &checkbox_right_text_left, NK_WIDGET_RIGHT, NK_TEXT_LEFT);

nk_layout_row_static(ctx, 30, 80, 3);
option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_checkbox_label_align(ctx := input_ctx; label := input_label; active := input_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3436](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3436) · [overview.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_294c93c0a03b23e7"></a>
## `nk_checkbox_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_checkbox_text ( struct nk_context * , const char * , int , nk_bool * active )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_checkbox_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3437](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3437)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49ece4d902450412"></a>
## `nk_checkbox_text_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_checkbox_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_checkbox_text_align(ctx := input_ctx; text := input_text; len := input_len; active := input_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3438](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3438)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51d1989995c3a660"></a>
## `nk_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_clear ( struct nk_context * )
```

Resets the context state at the end of the frame.

This includes mostly garbage collector tasks like removing windows or table
not called and therefore used anymore.

```c
void nk_clear(struct nk_context *ctx);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_clear(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:667](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L667) · [nuklear.h:680](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680)


<a id="method-capi_a15376dbc751539b"></a>
## `nk_color_cf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API struct nk_colorf nk_color_cf ( struct nk_color )
```

**Native result:** `struct nk_colorf`.

**Call shape:**

```lm2
ui\nuklear\nk_color_cf(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3995](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3995)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_29a48e9e4733a413"></a>
## `nk_color_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `double *` | Parameter of the source C declaration. |
| `g` | `double *` | Parameter of the source C declaration. |
| `b` | `double *` | Parameter of the source C declaration. |
| `a` | `double *` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_d ( double * r , double * g , double * b , double * a , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_d(r := input_r; g := input_g; b := input_b; a := input_a; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3996](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3996)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5506a065a8649e62"></a>
## `nk_color_dv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgba_out` | `double *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_dv ( double * rgba_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_dv(rgba_out := input_rgba_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3997](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3997)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ed666d79dafab75"></a>
## `nk_color_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `float *` | Parameter of the source C declaration. |
| `g` | `float *` | Parameter of the source C declaration. |
| `b` | `float *` | Parameter of the source C declaration. |
| `a` | `float *` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_f ( float * r , float * g , float * b , float * a , struct nk_color )
```

color (conversion nuklear --> user)

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_f(r := input_r; g := input_g; b := input_b; a := input_a; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3992](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3992) · [nuklear.h:3993](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3993)


<a id="method-capi_a5b09c1deccac6e7"></a>
## `nk_color_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgba_out` | `float *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_fv ( float * rgba_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_fv(rgba_out := input_rgba_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3994](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3994)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68804166819f5f00"></a>
## `nk_color_hex_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output` | `char *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hex_rgb ( char * output , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hex_rgb(output := input_output; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4001](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4001)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ddd3f628badb982"></a>
## `nk_color_hex_rgba`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output` | `char *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hex_rgba ( char * output , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hex_rgba(output := input_output; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4000](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4000)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_adaeaf0cfc12bc3d"></a>
## `nk_color_hsv_b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_h` | `nk_byte *` | Parameter of the source C declaration. |
| `out_s` | `nk_byte *` | Parameter of the source C declaration. |
| `out_v` | `nk_byte *` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsv_b ( nk_byte * out_h , nk_byte * out_s , nk_byte * out_v , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsv_b(out_h := input_out_h; out_s := input_out_s; out_v := input_out_v; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4004](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4004)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75cf8f1ce1503f98"></a>
## `nk_color_hsv_bv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsv_out` | `nk_byte *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsv_bv ( nk_byte * hsv_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsv_bv(hsv_out := input_hsv_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4006](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4006)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20f124cf16cca9c1"></a>
## `nk_color_hsv_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_h` | `float *` | Parameter of the source C declaration. |
| `out_s` | `float *` | Parameter of the source C declaration. |
| `out_v` | `float *` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsv_f ( float * out_h , float * out_s , float * out_v , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsv_f(out_h := input_out_h; out_s := input_out_s; out_v := input_out_v; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4007](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4007)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa2f2ed705af0edf"></a>
## `nk_color_hsv_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsv_out` | `float *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsv_fv ( float * hsv_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsv_fv(hsv_out := input_hsv_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4008](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4008)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95b970ba83a95117"></a>
## `nk_color_hsv_i`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_h` | `int *` | Parameter of the source C declaration. |
| `out_s` | `int *` | Parameter of the source C declaration. |
| `out_v` | `int *` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsv_i ( int * out_h , int * out_s , int * out_v , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsv_i(out_h := input_out_h; out_s := input_out_s; out_v := input_out_v; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4003](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4003)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43face6545da4a10"></a>
## `nk_color_hsv_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsv_out` | `int *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsv_iv ( int * hsv_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsv_iv(hsv_out := input_hsv_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4005](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4005)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44ab7ede144a38ff"></a>
## `nk_color_hsva_b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `nk_byte *` | Parameter of the source C declaration. |
| `s` | `nk_byte *` | Parameter of the source C declaration. |
| `v` | `nk_byte *` | Parameter of the source C declaration. |
| `a` | `nk_byte *` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsva_b ( nk_byte * h , nk_byte * s , nk_byte * v , nk_byte * a , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsva_b(h := input_h; s := input_s; v := input_v; a := input_a; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4011](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4011)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff83acbf36f0ce72"></a>
## `nk_color_hsva_bv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva_out` | `nk_byte *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsva_bv ( nk_byte * hsva_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsva_bv(hsva_out := input_hsva_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4013](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4013)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a09c9d78f3b5379"></a>
## `nk_color_hsva_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_h` | `float *` | Parameter of the source C declaration. |
| `out_s` | `float *` | Parameter of the source C declaration. |
| `out_v` | `float *` | Parameter of the source C declaration. |
| `out_a` | `float *` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsva_f ( float * out_h , float * out_s , float * out_v , float * out_a , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsva_f(out_h := input_out_h; out_s := input_out_s; out_v := input_out_v; out_a := input_out_a; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4014](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4014)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c28c160b5b19679"></a>
## `nk_color_hsva_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva_out` | `float *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsva_fv ( float * hsva_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsva_fv(hsva_out := input_hsva_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4015](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4015)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85e5dda63eeb4017"></a>
## `nk_color_hsva_i`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `int *` | Parameter of the source C declaration. |
| `s` | `int *` | Parameter of the source C declaration. |
| `v` | `int *` | Parameter of the source C declaration. |
| `a` | `int *` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsva_i ( int * h , int * s , int * v , int * a , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsva_i(h := input_h; s := input_s; v := input_v; a := input_a; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4010](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4010)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df16eaee5cdc8e47"></a>
## `nk_color_hsva_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva_out` | `int *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_color_hsva_iv ( int * hsva_out , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_color_hsva_iv(hsva_out := input_hsva_out; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4012](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4012)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72a025a7ef8ba719"></a>
## `nk_color_pick`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_colorf *` | Parameter of the source C declaration. |
| `arg3` | `enum nk_color_format` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_color_pick ( struct nk_context * , struct nk_colorf * , enum nk_color_format )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_color_pick(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3505)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf1da5449abed81a"></a>
## `nk_color_picker`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_colorf` | Parameter of the source C declaration. |
| `arg3` | `enum nk_color_format` | Parameter of the source C declaration. |

```c
NK_API struct nk_colorf nk_color_picker ( struct nk_context * , struct nk_colorf , enum nk_color_format )
```

**Native result:** `struct nk_colorf`.

**Upstream usage excerpt:**

```c
if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
    enum color_mode {COL_RGB, COL_HSV};
    static int col_mode = COL_RGB;
    #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
    nk_layout_row_dynamic(ctx, 120, 1);
    combo_color2 = nk_color_picker(ctx, combo_color2, NK_RGBA);
    #endif

    nk_layout_row_dynamic(ctx, 25, 2);
    col_mode = nk_option_label(ctx, "RGB", col_mode == COL_RGB) ? COL_RGB : col_mode;
    col_mode = nk_option_label(ctx, "HSV", col_mode == COL_HSV) ? COL_HSV : col_mode;

    nk_layout_row_dynamic(ctx, 25, 1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_color_picker(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3504](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3504) · [overview.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L452)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f3677648d63bcac"></a>
## `nk_color_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API nk_uint nk_color_u32 ( struct nk_color )
```

**Native result:** `nk_uint`.

**Call shape:**

```lm2
ui\nuklear\nk_color_u32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3999](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3999)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ceb7a6bedf9925b5"></a>
## `nk_colorf_hsva_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_h` | `float *` | Parameter of the source C declaration. |
| `out_s` | `float *` | Parameter of the source C declaration. |
| `out_v` | `float *` | Parameter of the source C declaration. |
| `out_a` | `float *` | Parameter of the source C declaration. |
| `in` | `struct nk_colorf` | Parameter of the source C declaration. |

```c
NK_API void nk_colorf_hsva_f ( float * out_h , float * out_s , float * out_v , float * out_a , struct nk_colorf in )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_colorf_hsva_f(out_h := input_out_h; out_s := input_out_s; out_v := input_out_v; out_a := input_out_a; in := input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3977)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f00c8bb4770355ba"></a>
## `nk_colorf_hsva_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva` | `float *` | Parameter of the source C declaration. |
| `in` | `struct nk_colorf` | Parameter of the source C declaration. |

```c
NK_API void nk_colorf_hsva_fv ( float * hsva , struct nk_colorf in )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    combo_color2.g = nk_propertyf(ctx, "#G:", 0, combo_color2.g, 1.0f, 0.01f,0.005f);
    combo_color2.b = nk_propertyf(ctx, "#B:", 0, combo_color2.b, 1.0f, 0.01f,0.005f);
    combo_color2.a = nk_propertyf(ctx, "#A:", 0, combo_color2.a, 1.0f, 0.01f,0.005f);
} else {
    float hsva[4];
    nk_colorf_hsva_fv(hsva, combo_color2);
    hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
    hsva[1] = nk_propertyf(ctx, "#S:", 0, hsva[1], 1.0f, 0.01f,0.05f);
    hsva[2] = nk_propertyf(ctx, "#V:", 0, hsva[2], 1.0f, 0.01f,0.05f);
    hsva[3] = nk_propertyf(ctx, "#A:", 0, hsva[3], 1.0f, 0.01f,0.05f);
    combo_color2 = nk_hsva_colorfv(hsva);
}
nk_combo_end(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_colorf_hsva_fv(hsva := input_hsva; in := input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3978) · [overview.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca90941e8e168346"></a>
## `nk_combo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `items` | `const char * const *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `selected` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API int nk_combo ( struct nk_context * , const char * const * items , int count , int selected , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
        /* style selector */
        nk_layout_row_dynamic(ctx, 0, 2);
        {
            int new_theme;
            nk_label(ctx, "Style:", NK_TEXT_LEFT);
            new_theme = nk_combo(ctx, themes, NK_LEN(themes), current_theme, 25, nk_vec2(200, 200));
            if (new_theme != current_theme) {
                current_theme = new_theme;
                set_style(ctx, current_theme);
            }
        }
#endif

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_combo(arg1 := input_arg1; items := input_items; count := input_count; selected := input_selected; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3790](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3790) · [overview.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a69e5af71ed344d4"></a>
## `nk_combo_begin_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `color` | `struct nk_color` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_color ( struct nk_context * , struct nk_color color , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
/* default combobox */
nk_layout_row_static(ctx, 25, 200, 1);
current_weapon = nk_combo(ctx, weapons, NK_LEN(weapons), current_weapon, 25, nk_vec2(200,200));

/* slider color combobox */
if (nk_combo_begin_color(ctx, combo_color, nk_vec2(200,200))) {
    float ratios[] = {0.15f, 0.85f};
    nk_layout_row(ctx, NK_DYNAMIC, 30, 2, ratios);
    nk_label(ctx, "R:", NK_TEXT_LEFT);
    combo_color.r = (nk_byte)nk_slide_int(ctx, 0, combo_color.r, 255, 5);
    nk_label(ctx, "G:", NK_TEXT_LEFT);
    combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
    nk_label(ctx, "B:", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_color(arg1 := input_arg1; color := input_color; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3805](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3805) · [overview.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L433)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea7cea38a829a87b"></a>
## `nk_combo_begin_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `img` | `struct nk_image` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_image ( struct nk_context * , struct nk_image img , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_image(arg1 := input_arg1; img := input_img; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3809](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3809)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d80b5d5560be332c"></a>
## `nk_combo_begin_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `selected` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_image` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_image_label ( struct nk_context * , const char * selected , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_image_label(arg1 := input_arg1; selected := input_selected; arg3 := input_arg3; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3810](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3810)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b24cd258c5fb79a"></a>
## `nk_combo_begin_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `selected` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `struct nk_image` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_image_text ( struct nk_context * , const char * selected , int , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_image_text(arg1 := input_arg1; selected := input_selected; arg3 := input_arg3; arg4 := input_arg4; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3811](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3811)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53c0c62f9f7503bf"></a>
## `nk_combo_begin_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `selected` | `const char *` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_label ( struct nk_context * , const char * selected , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    nk_combo_end(ctx);
}
/* progressbar combobox */
sum = prog_a + prog_b + prog_c + prog_d;
sprintf(buffer, "%lu", sum);
if (nk_combo_begin_label(ctx, buffer, nk_vec2(200,200))) {
    nk_layout_row_dynamic(ctx, 30, 1);
    nk_progress(ctx, &prog_a, 100, NK_MODIFIABLE);
    nk_progress(ctx, &prog_b, 100, NK_MODIFIABLE);
    nk_progress(ctx, &prog_c, 100, NK_MODIFIABLE);
    nk_progress(ctx, &prog_d, 100, NK_MODIFIABLE);
    nk_combo_end(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_label(arg1 := input_arg1; selected := input_selected; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3804](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3804) · [overview.c:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L479)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb415f2398271656"></a>
## `nk_combo_begin_symbol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_symbol ( struct nk_context * , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_symbol(arg1 := input_arg1; arg2 := input_arg2; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3806](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3806)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_674e8a21940c1e43"></a>
## `nk_combo_begin_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `selected` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_symbol_label ( struct nk_context * , const char * selected , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_symbol_label(arg1 := input_arg1; selected := input_selected; arg3 := input_arg3; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3807](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3807)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33852513f11ea04c"></a>
## `nk_combo_begin_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `selected` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_symbol_text ( struct nk_context * , const char * selected , int , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_symbol_text(arg1 := input_arg1; selected := input_selected; arg3 := input_arg3; arg4 := input_arg4; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3808](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3808)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40fdf2d488d4cbbe"></a>
## `nk_combo_begin_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `selected` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_begin_text ( struct nk_context * , const char * selected , int , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_begin_text(arg1 := input_arg1; selected := input_selected; arg3 := input_arg3; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3803](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3803)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42f621e299bda0b9"></a>
## `nk_combo_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `item_getter` | `void ( * ) ( void * , int , const char * * )` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |
| `selected` | `int` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API int nk_combo_callback ( struct nk_context * , void ( * item_getter ) ( void * , int , const char * * ) , void * userdata , int selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_callback(arg1 := input_arg1; item_getter := input_item_getter; userdata := input_userdata; selected := input_selected; count := input_count; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3793](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3793)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d30abf6929b573d7"></a>
## `nk_combo_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_combo_close ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
    for (i = 0; i < NK_LEN(values); ++i) {
        nk_flags res = nk_chart_push(ctx, values[i]);
        if (res & NK_CHART_CLICKED) {
            chart_selection = values[i];
            nk_combo_close(ctx);
        }
    }
    nk_chart_end(ctx);
    nk_combo_end(ctx);
}

{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_combo_close(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3818](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3818) · [overview.c:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L521)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a35b8ffd64cc5f2c"></a>
## `nk_combo_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_combo_end ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
    nk_label(ctx, "B:", NK_TEXT_LEFT);
    combo_color.b = (nk_byte)nk_slide_int(ctx, 0, combo_color.b, 255, 5);
    nk_label(ctx, "A:", NK_TEXT_LEFT);
    combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
    nk_combo_end(ctx);
}
/* complex color combobox */
if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
    enum color_mode {COL_RGB, COL_HSV};
    static int col_mode = COL_RGB;
    #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
    nk_layout_row_dynamic(ctx, 120, 1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_combo_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3819](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3819) · [overview.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L444)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_696855704329b567"></a>
## `nk_combo_item_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_item_image_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3814](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3814)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff7e9f3842714c00"></a>
## `nk_combo_item_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_item_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_item_image_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3815](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3815)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76cf8b2d1f4ce806"></a>
## `nk_combo_item_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_item_label ( struct nk_context * , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_item_label(arg1 := input_arg1; arg2 := input_arg2; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3812](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3812)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec0b7c1c7e97e77e"></a>
## `nk_combo_item_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_item_symbol_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3816](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3816)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12e67b14eceeb38b"></a>
## `nk_combo_item_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_item_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3817](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3817)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d645d04a0d9b83d3"></a>
## `nk_combo_item_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combo_item_text ( struct nk_context * , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_item_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3813](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3813)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8e484dd41f90981"></a>
## `nk_combo_separator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `items_separated_by_separator` | `const char *` | Parameter of the source C declaration. |
| `separator` | `int` | Parameter of the source C declaration. |
| `selected` | `int` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API int nk_combo_separator ( struct nk_context * , const char * items_separated_by_separator , int separator , int selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_separator(arg1 := input_arg1; items_separated_by_separator := input_items_separated_by_separator; separator := input_separator; selected := input_selected; count := input_count; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3791](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3791)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae9e7c1c7cc22229"></a>
## `nk_combo_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `items_separated_by_zeros` | `const char *` | Parameter of the source C declaration. |
| `selected` | `int` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API int nk_combo_string ( struct nk_context * , const char * items_separated_by_zeros , int selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_combo_string(arg1 := input_arg1; items_separated_by_zeros := input_items_separated_by_zeros; selected := input_selected; count := input_count; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3792](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3792)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35209b56bf1d7a93"></a>
## `nk_combobox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `items` | `const char * const *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `selected` | `int *` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combobox ( struct nk_context * , const char * const * items , int count , int * selected , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combobox(arg1 := input_arg1; items := input_items; count := input_count; selected := input_selected; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3794)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8557bd3d43426aec"></a>
## `nk_combobox_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `item_getter` | `void ( * ) ( void * , int , const char * * )` | Parameter of the source C declaration. |
| `arg3` | `void *` | Parameter of the source C declaration. |
| `selected` | `int *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combobox_callback ( struct nk_context * , void ( * item_getter ) ( void * , int , const char * * ) , void * , int * selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combobox_callback(arg1 := input_arg1; item_getter := input_item_getter; arg3 := input_arg3; selected := input_selected; count := input_count; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3797](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3797)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cbea3c5b0d43875b"></a>
## `nk_combobox_separator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `items_separated_by_separator` | `const char *` | Parameter of the source C declaration. |
| `separator` | `int` | Parameter of the source C declaration. |
| `selected` | `int *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combobox_separator ( struct nk_context * , const char * items_separated_by_separator , int separator , int * selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combobox_separator(arg1 := input_arg1; items_separated_by_separator := input_items_separated_by_separator; separator := input_separator; selected := input_selected; count := input_count; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3796)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1652549cdc73b70c"></a>
## `nk_combobox_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `items_separated_by_zeros` | `const char *` | Parameter of the source C declaration. |
| `selected` | `int *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `item_height` | `int` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_combobox_string ( struct nk_context * , const char * items_separated_by_zeros , int * selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_combobox_string(arg1 := input_arg1; items_separated_by_zeros := input_items_separated_by_zeros; selected := input_selected; count := input_count; item_height := input_item_height; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3795](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3795)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4cb6b045dfb82907"></a>
## `nk_contextual_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `arg3` | `struct nk_vec2` | Parameter of the source C declaration. |
| `trigger_bounds` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_begin ( struct nk_context * , nk_flags , struct nk_vec2 , struct nk_rect trigger_bounds )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        it = it->next;
    }
}

/* contextual menu */
if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
    const char *grid_option[] = {"Show Grid", "Hide Grid"};
    nk_layout_row_dynamic(ctx, 25, 1);
    if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
        node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                nk_rgb(255, 255, 255), 1, 2);
    if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
        nodedit->show_grid = !nodedit->show_grid;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_begin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; trigger_bounds := input_trigger_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3825](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3825) · [node_editor.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L320)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b1de52ddfbd8943"></a>
## `nk_contextual_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_contextual_close ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_close(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3832](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3832)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de30ae870a43683a"></a>
## `nk_contextual_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_contextual_end ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
        if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
            node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                    nk_rgb(255, 255, 255), 1, 2);
        if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
            nodedit->show_grid = !nodedit->show_grid;
        nk_contextual_end(ctx);
    }
}
nk_layout_space_end(ctx);

/* window content scrolling */
if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
    nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3833](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3833) · [node_editor.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8ad3cca82ac1055"></a>
## `nk_contextual_item_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_item_image_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3828](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3828)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c0f1d15c5b96306"></a>
## `nk_contextual_item_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_item_image_text ( struct nk_context * , struct nk_image , const char * , int len , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_item_image_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; len := input_len; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3829](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3829)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c98fba67cb75096"></a>
## `nk_contextual_item_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_item_label ( struct nk_context * , const char * , nk_flags align )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

    /* contextual menu */
    if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
        const char *grid_option[] = {"Show Grid", "Hide Grid"};
        nk_layout_row_dynamic(ctx, 25, 1);
        if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
            node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                    nk_rgb(255, 255, 255), 1, 2);
        if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
            nodedit->show_grid = !nodedit->show_grid;
        nk_contextual_end(ctx);
    }
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_item_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3827](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3827) · [node_editor.c:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8b71a3df39fb06c"></a>
## `nk_contextual_item_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_item_symbol_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3830](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3830)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41b6475d87ad1fc8"></a>
## `nk_contextual_item_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_item_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3831](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3831)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_106788335b145aba"></a>
## `nk_contextual_item_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_contextual_item_text ( struct nk_context * , const char * , int , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_contextual_item_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3826](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3826)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b1696673d6f64fd"></a>
## `nk_convert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `cmds` | `struct nk_buffer *` | [out] Must point to a previously initialized buffer to hold converted vertex draw commands |
| `vertices` | `struct nk_buffer *` | [out] Must point to a previously initialized buffer to hold all produced vertices |
| `elements` | `struct nk_buffer *` | [out] Must point to a previously initialized buffer to hold all produced vertex indices |
| `arg5` | `const struct nk_convert_config *` | Parameter of the source C declaration. |

```c
NK_API nk_flags nk_convert ( struct nk_context * , struct nk_buffer * cmds , struct nk_buffer * vertices , struct nk_buffer * elements , const struct nk_convert_config * )
```

Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.

The vertex format as well as some other configuration values have to be
configured by filling out a `nk_convert_config` struct.

```c
nk_flags nk_convert(struct nk_context *ctx, struct nk_buffer *cmds,
struct nk_buffer *vertices, struct nk_buffer *elements, const struct nk_convert_config*);
```

**Result:** one of enum nk_convert_result error codes

Parameter                       | Description
--------------------------------|-----------------------------------------------------------
NK_CONVERT_SUCCESS              | Signals a successful draw command to vertex buffer conversion
NK_CONVERT_INVALID_PARAM        | An invalid argument was passed in the function call
NK_CONVERT_COMMAND_BUFFER_FULL  | The provided buffer for storing draw commands is full or failed to allocate more memory
NK_CONVERT_VERTEX_BUFFER_FULL   | The provided buffer for storing vertices is full or failed to allocate more memory
NK_CONVERT_ELEMENT_BUFFER_FULL  | The provided buffer for storing indices is full or failed to allocate more memory

**Call shape:**

```lm2
ui\nuklear\nk_convert(arg1 := input_arg1; cmds := input_cmds; vertices := input_vertices; elements := input_elements; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1270](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1270) · [nuklear.h:1299](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299)


<a id="method-capi_c33651fc4f5b146f"></a>
## `nk_do_tooltip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API void nk_do_tooltip ( struct nk_context * , const char * , struct nk_rect )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_do_tooltip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3841](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3841)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03820609ff2f353d"></a>
## `nk_do_tooltip_delay`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg4` | `float *` | Parameter of the source C declaration. |

```c
NK_API void nk_do_tooltip_delay ( struct nk_context * , const char * , struct nk_rect , float * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_tooltip(ctx, "This is a default tooltip");
}

bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover motionless longer a custom delayed tooltip", NK_TEXT_LEFT);
if (nk_input_is_mouse_hovering_still_delay_rect(ctx, bounds, &delay_timer, 1.5)) {
    nk_tooltip(ctx, "This is a custom delayed tooltip");
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_do_tooltip_delay(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3842](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3842) · [overview.c:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L887)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31de100e81900ee8"></a>
## `nk_do_tooltip_delay_clicked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |
| `timer` | `float *` | Parameter of the source C declaration. |
| `arg5` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API void nk_do_tooltip_delay_clicked ( struct nk_context * , const char * , struct nk_rect , float * timer , nk_bool * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

bounds = nk_widget_bounds(ctx);
if (nk_button_label(ctx, "Delayed tooltip with click sensitivity")) {
    clicked = nk_true;
}
nk_do_tooltip_delay_clicked(ctx, "disappears when clicked, timer starts when you move again", bounds, &delay_timer, &clicked);


bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover for Gnome-like tooltip", NK_TEXT_LEFT);
if (nk_input_is_mouse_hovering_rect(in, bounds)) {
    struct nk_vec2 offset = { 0, -15 };
    nk_tooltip_offset(ctx, "Gnome bottom centers plus a -y offset", NK_BOTTOM_CENTER, offset);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_do_tooltip_delay_clicked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; timer := input_timer; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3843](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3843) · [overview.c:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L899)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b64894638a7f16a5"></a>
## `nk_draw_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_image *` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_image ( struct nk_command_buffer * , struct nk_rect , const struct nk_image * , struct nk_color )
```

misc

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_image(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4914](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4914) · [nuklear.h:4915](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4915)


<a id="method-capi_98ced45ee9bfddb6"></a>
## `nk_draw_list_add_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `texture` | `struct nk_image` | Parameter of the source C declaration. |
| `rect` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_add_image ( struct nk_draw_list * , struct nk_image texture , struct nk_rect rect , struct nk_color )
```

misc

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_add_image(arg1 := input_arg1; texture := input_texture; rect := input_rect; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5125](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5125) · [nuklear.h:5126](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5126)


<a id="method-capi_aa191de0c8f3aed1"></a>
## `nk_draw_list_add_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_user_font *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `font_height` | `float` | Parameter of the source C declaration. |
| `arg7` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_add_text ( struct nk_draw_list * , const struct nk_user_font * , struct nk_rect , const char * text , int len , float font_height , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_add_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; text := input_text; len := input_len; font_height := input_font_height; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5127](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f472eb137f1936f8"></a>
## `nk_draw_list_fill_circle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `center` | `struct nk_vec2` | Parameter of the source C declaration. |
| `radius` | `float` | Parameter of the source C declaration. |
| `col` | `struct nk_color` | Parameter of the source C declaration. |
| `segs` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_fill_circle ( struct nk_draw_list * , struct nk_vec2 center , float radius , struct nk_color col , unsigned int segs )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_fill_circle(arg1 := input_arg1; center := input_center; radius := input_radius; col := input_col; segs := input_segs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5122](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf12bae55bb47461"></a>
## `nk_draw_list_fill_poly_convex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `points` | `const struct nk_vec2 *` | Parameter of the source C declaration. |
| `count` | `const unsigned int` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |
| `arg5` | `enum nk_anti_aliasing` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_fill_poly_convex ( struct nk_draw_list * , const struct nk_vec2 * points , const unsigned int count , struct nk_color , enum nk_anti_aliasing )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_fill_poly_convex(arg1 := input_arg1; points := input_points; count := input_count; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5123](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_628139bff312d49a"></a>
## `nk_draw_list_fill_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `rect` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |
| `rounding` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_fill_rect ( struct nk_draw_list * , struct nk_rect rect , struct nk_color , float rounding )
```

fill

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_fill_rect(arg1 := input_arg1; rect := input_rect; arg3 := input_arg3; rounding := input_rounding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5118](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5118) · [nuklear.h:5119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5119)


<a id="method-capi_5fdb33b1933aa75b"></a>
## `nk_draw_list_fill_rect_multi_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `rect` | `struct nk_rect` | Parameter of the source C declaration. |
| `left` | `struct nk_color` | Parameter of the source C declaration. |
| `top` | `struct nk_color` | Parameter of the source C declaration. |
| `right` | `struct nk_color` | Parameter of the source C declaration. |
| `bottom` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_fill_rect_multi_color ( struct nk_draw_list * , struct nk_rect rect , struct nk_color left , struct nk_color top , struct nk_color right , struct nk_color bottom )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_fill_rect_multi_color(arg1 := input_arg1; rect := input_rect; left := input_left; top := input_top; right := input_right; bottom := input_bottom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5120](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b23eae63d02dff6"></a>
## `nk_draw_list_fill_triangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `a` | `struct nk_vec2` | Parameter of the source C declaration. |
| `b` | `struct nk_vec2` | Parameter of the source C declaration. |
| `c` | `struct nk_vec2` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_fill_triangle ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_vec2 c , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_fill_triangle(arg1 := input_arg1; a := input_a; b := input_b; c := input_c; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5121](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7e11cfb4d43f71f"></a>
## `nk_draw_list_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_init ( struct nk_draw_list * )
```

draw list

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_init(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5090](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5090) · [nuklear.h:5091](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5091)


<a id="method-capi_b2dabd51689e566d"></a>
## `nk_draw_list_path_arc_to`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `center` | `struct nk_vec2` | Parameter of the source C declaration. |
| `radius` | `float` | Parameter of the source C declaration. |
| `a_min` | `float` | Parameter of the source C declaration. |
| `a_max` | `float` | Parameter of the source C declaration. |
| `segments` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_arc_to ( struct nk_draw_list * , struct nk_vec2 center , float radius , float a_min , float a_max , unsigned int segments )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_arc_to(arg1 := input_arg1; center := input_center; radius := input_radius; a_min := input_a_min; a_max := input_a_max; segments := input_segments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5104](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1441c396c4e2cd6f"></a>
## `nk_draw_list_path_arc_to_fast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `center` | `struct nk_vec2` | Parameter of the source C declaration. |
| `radius` | `float` | Parameter of the source C declaration. |
| `a_min` | `int` | Parameter of the source C declaration. |
| `a_max` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_arc_to_fast ( struct nk_draw_list * , struct nk_vec2 center , float radius , int a_min , int a_max )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_arc_to_fast(arg1 := input_arg1; center := input_center; radius := input_radius; a_min := input_a_min; a_max := input_a_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5103](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ffcdcdfae5c0a2c"></a>
## `nk_draw_list_path_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_clear ( struct nk_draw_list * )
```

path

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_clear(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5100) · [nuklear.h:5101](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5101)


<a id="method-capi_5b436af724cbeead"></a>
## `nk_draw_list_path_curve_to`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `p2` | `struct nk_vec2` | Parameter of the source C declaration. |
| `p3` | `struct nk_vec2` | Parameter of the source C declaration. |
| `p4` | `struct nk_vec2` | Parameter of the source C declaration. |
| `num_segments` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_curve_to ( struct nk_draw_list * , struct nk_vec2 p2 , struct nk_vec2 p3 , struct nk_vec2 p4 , unsigned int num_segments )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_curve_to(arg1 := input_arg1; p2 := input_p2; p3 := input_p3; p4 := input_p4; num_segments := input_num_segments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5106](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_244679a958cdd273"></a>
## `nk_draw_list_path_fill`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_fill ( struct nk_draw_list * , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_fill(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5107](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51969d82314c1918"></a>
## `nk_draw_list_path_line_to`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `pos` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_line_to ( struct nk_draw_list * , struct nk_vec2 pos )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_line_to(arg1 := input_arg1; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42a852fd937b7663"></a>
## `nk_draw_list_path_rect_to`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `a` | `struct nk_vec2` | Parameter of the source C declaration. |
| `b` | `struct nk_vec2` | Parameter of the source C declaration. |
| `rounding` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_rect_to ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , float rounding )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_rect_to(arg1 := input_arg1; a := input_a; b := input_b; rounding := input_rounding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5105](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d7ca9c192f3188e"></a>
## `nk_draw_list_path_stroke`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |
| `closed` | `enum nk_draw_list_stroke` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_path_stroke ( struct nk_draw_list * , struct nk_color , enum nk_draw_list_stroke closed , float thickness )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_path_stroke(arg1 := input_arg1; arg2 := input_arg2; closed := input_closed; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5108](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8bcc23b4616dfcf"></a>
## `nk_draw_list_push_userdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `userdata` | `nk_handle` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_push_userdata ( struct nk_draw_list * , nk_handle userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_push_userdata(arg1 := input_arg1; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5129](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54b9e1f98a7038cd"></a>
## `nk_draw_list_setup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_convert_config *` | Parameter of the source C declaration. |
| `cmds` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `vertices` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `elements` | `struct nk_buffer *` | Parameter of the source C declaration. |
| `line_aa` | `enum nk_anti_aliasing` | Parameter of the source C declaration. |
| `shape_aa` | `enum nk_anti_aliasing` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_setup ( struct nk_draw_list * , const struct nk_convert_config * , struct nk_buffer * cmds , struct nk_buffer * vertices , struct nk_buffer * elements , enum nk_anti_aliasing line_aa , enum nk_anti_aliasing shape_aa )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_setup(arg1 := input_arg1; arg2 := input_arg2; cmds := input_cmds; vertices := input_vertices; elements := input_elements; line_aa := input_line_aa; shape_aa := input_shape_aa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5092](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5092)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8afd9f7819a233bc"></a>
## `nk_draw_list_stroke_circle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `center` | `struct nk_vec2` | Parameter of the source C declaration. |
| `radius` | `float` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |
| `segs` | `unsigned int` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_stroke_circle ( struct nk_draw_list * , struct nk_vec2 center , float radius , struct nk_color , unsigned int segs , float thickness )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_stroke_circle(arg1 := input_arg1; center := input_center; radius := input_radius; arg4 := input_arg4; segs := input_segs; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5114](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f1f161555e7ba62"></a>
## `nk_draw_list_stroke_curve`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `p0` | `struct nk_vec2` | Parameter of the source C declaration. |
| `cp0` | `struct nk_vec2` | Parameter of the source C declaration. |
| `cp1` | `struct nk_vec2` | Parameter of the source C declaration. |
| `p1` | `struct nk_vec2` | Parameter of the source C declaration. |
| `arg6` | `struct nk_color` | Parameter of the source C declaration. |
| `segments` | `unsigned int` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_stroke_curve ( struct nk_draw_list * , struct nk_vec2 p0 , struct nk_vec2 cp0 , struct nk_vec2 cp1 , struct nk_vec2 p1 , struct nk_color , unsigned int segments , float thickness )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_stroke_curve(arg1 := input_arg1; p0 := input_p0; cp0 := input_cp0; cp1 := input_cp1; p1 := input_p1; arg6 := input_arg6; segments := input_segments; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5115](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee4be610d33fd9c6"></a>
## `nk_draw_list_stroke_line`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `a` | `struct nk_vec2` | Parameter of the source C declaration. |
| `b` | `struct nk_vec2` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_stroke_line ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_color , float thickness )
```

stroke

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_stroke_line(arg1 := input_arg1; a := input_a; b := input_b; arg4 := input_arg4; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5110](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5110) · [nuklear.h:5111](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5111)


<a id="method-capi_8f2e5e854d9afc3c"></a>
## `nk_draw_list_stroke_poly_line`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `pnts` | `const struct nk_vec2 *` | Parameter of the source C declaration. |
| `cnt` | `const unsigned int` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |
| `arg5` | `enum nk_draw_list_stroke` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |
| `arg7` | `enum nk_anti_aliasing` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_stroke_poly_line ( struct nk_draw_list * , const struct nk_vec2 * pnts , const unsigned int cnt , struct nk_color , enum nk_draw_list_stroke , float thickness , enum nk_anti_aliasing )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_stroke_poly_line(arg1 := input_arg1; pnts := input_pnts; cnt := input_cnt; arg4 := input_arg4; arg5 := input_arg5; thickness := input_thickness; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5116](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5acf309d69f19cd"></a>
## `nk_draw_list_stroke_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `rect` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |
| `rounding` | `float` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_stroke_rect ( struct nk_draw_list * , struct nk_rect rect , struct nk_color , float rounding , float thickness )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_stroke_rect(arg1 := input_arg1; rect := input_rect; arg3 := input_arg3; rounding := input_rounding; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5112](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7727dc5186dc1583"></a>
## `nk_draw_list_stroke_triangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_draw_list *` | Parameter of the source C declaration. |
| `a` | `struct nk_vec2` | Parameter of the source C declaration. |
| `b` | `struct nk_vec2` | Parameter of the source C declaration. |
| `c` | `struct nk_vec2` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |
| `thickness` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_list_stroke_triangle ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_vec2 c , struct nk_color , float thickness )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_list_stroke_triangle(arg1 := input_arg1; a := input_a; b := input_b; c := input_c; arg5 := input_arg5; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5113](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_205f2a48aebfe093"></a>
## `nk_draw_nine_slice`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_nine_slice *` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_nine_slice ( struct nk_command_buffer * , struct nk_rect , const struct nk_nine_slice * , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_nine_slice(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4916](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4916)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a66c1a1c724fe5b"></a>
## `nk_draw_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `arg5` | `const struct nk_user_font *` | Parameter of the source C declaration. |
| `arg6` | `struct nk_color` | Parameter of the source C declaration. |
| `arg7` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_draw_text ( struct nk_command_buffer * , struct nk_rect , const char * text , int len , const struct nk_user_font * , struct nk_color , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_draw_text(arg1 := input_arg1; arg2 := input_arg2; text := input_text; len := input_len; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4917](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4917)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2ba97851c86a56d"></a>
## `nk_edit_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `arg3` | `struct nk_text_edit *` | Parameter of the source C declaration. |
| `arg4` | `nk_plugin_filter` | Parameter of the source C declaration. |

```c
NK_API nk_flags nk_edit_buffer ( struct nk_context * , nk_flags , struct nk_text_edit * , nk_plugin_filter )
```

**Native result:** `nk_flags`.

**Call shape:**

```lm2
ui\nuklear\nk_edit_buffer(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3758](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3758)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9757643aafe22a2"></a>
## `nk_edit_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `flags` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API void nk_edit_focus ( struct nk_context * , nk_flags flags )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_edit_focus(arg1 := input_arg1; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3759](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3759)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26512761ebaef3bb"></a>
## `nk_edit_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `len` | `int *` | Parameter of the source C declaration. |
| `max` | `int` | Parameter of the source C declaration. |
| `arg6` | `nk_plugin_filter` | Parameter of the source C declaration. |

```c
NK_API nk_flags nk_edit_string ( struct nk_context * , nk_flags , char * buffer , int * len , int max , nk_plugin_filter )
```

**Native result:** `nk_flags`.

**Upstream usage excerpt:**

```c
size_t i = 0;
int solve = 0;
{int len; char buffer[256];
nk_layout_row_dynamic(ctx, 35, 1);
len = snprintf(buffer, 256, "%.2f", *current);
nk_edit_string(ctx, NK_EDIT_SIMPLE, buffer, &len, 255, nk_filter_float);
buffer[len] = 0;
*current = atof(buffer);}

nk_layout_row_dynamic(ctx, 35, 4);
for (i = 0; i < 16; ++i) {
    if (i >= 12 && i < 15) {
        if (i > 12) continue;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_edit_string(arg1 := input_arg1; arg2 := input_arg2; buffer := input_buffer; len := input_len; max := input_max; arg6 := input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3756](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3756) · [calculator.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a2d24e97efbe45b"></a>
## `nk_edit_string_zero_terminated`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `max` | `int` | Parameter of the source C declaration. |
| `arg5` | `nk_plugin_filter` | Parameter of the source C declaration. |

```c
NK_API nk_flags nk_edit_string_zero_terminated ( struct nk_context * , nk_flags , char * buffer , int max , nk_plugin_filter )
```

**Native result:** `nk_flags`.

**Upstream usage excerpt:**

```c
}
nk_layout_row_dynamic(ctx, 1, 1);
nk_rule_horizontal(ctx, nk_white, nk_true);
nk_layout_row_dynamic(ctx, 30, 2);
nk_label(ctx, "custom tooltip text:", NK_TEXT_LEFT);
nk_edit_string_zero_terminated(ctx, NK_EDIT_SIMPLE, text_buf, sizeof(text_buf), nk_filter_default);
nk_layout_row_dynamic(ctx, 30, 1);
cur_pos = nk_combo(ctx, tooltip_positions, NK_LEN(tooltip_positions), cur_pos, 25, nk_vec2(200, 200));


nk_layout_row_dynamic(ctx, 30, 2);
nk_label(ctx, "custom tooltip offset", NK_TEXT_LEFT);
nk_property_float(ctx, "#x", -100.0f, &offset.x, 100.0f, 5.0f, 0.5f);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_edit_string_zero_terminated(arg1 := input_arg1; arg2 := input_arg2; buffer := input_buffer; max := input_max; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3757](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3757) · [overview.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L962)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6ec0df1ca23506cd"></a>
## `nk_edit_unfocus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_edit_unfocus ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_edit_unfocus(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3760](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3760)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_497ecf63b66acc89"></a>
## `nk_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API void nk_end ( struct nk_context * ctx )
```

# # nk_end Needs to be called at the end of the window building process to process scaling, scrollbars and general cleanup. All widget calls after this functions will result in asserts or no state changes

```c
void nk_end(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            current = &a;
            if (set) current = &b;
            b = 0; set = 0;
        }
    }
    nk_end(ctx);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_end(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1584) · [nuklear.h:1598](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598) · [calculator.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L62)


<a id="method-capi_7e4d93b599a365c4"></a>
## `nk_fill_arc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `cx` | `float` | Parameter of the source C declaration. |
| `cy` | `float` | Parameter of the source C declaration. |
| `radius` | `float` | Parameter of the source C declaration. |
| `a_min` | `float` | Parameter of the source C declaration. |
| `a_max` | `float` | Parameter of the source C declaration. |
| `arg7` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_fill_arc ( struct nk_command_buffer * , float cx , float cy , float radius , float a_min , float a_max , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
/* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

{
    float points[12];
    points[0]  = x + 200; points[1]  = y + 250;
    points[2]  = x + 250; points[3]  = y + 350;
    points[4]  = x + 225; points[5]  = y + 350;
    points[6]  = x + 200; points[7]  = y + 300;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_fill_arc(arg1 := input_arg1; cx := input_cx; cy := input_cy; radius := input_radius; a_min := input_a_min; a_max := input_a_max; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4910](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4910) · [canvas.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e222a6085cb8f729"></a>
## `nk_fill_circle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_fill_circle ( struct nk_command_buffer * , struct nk_rect , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
/* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

{
    float points[12];
    points[0]  = x + 200; points[1]  = y + 250;
    points[2]  = x + 250; points[3]  = y + 350;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_fill_circle(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4909](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4909) · [canvas.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_935a11d991aaa49a"></a>
## `nk_fill_polygon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `points` | `const float *` | Parameter of the source C declaration. |
| `point_count` | `int` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_fill_polygon ( struct nk_command_buffer * , const float * points , int point_count , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    points[2]  = x + 250; points[3]  = y + 350;
    points[4]  = x + 225; points[5]  = y + 350;
    points[6]  = x + 200; points[7]  = y + 300;
    points[8]  = x + 175; points[9]  = y + 350;
    points[10] = x + 150; points[11] = y + 350;
    nk_fill_polygon(canvas.painter, points, 6, nk_rgb(0,0,0));
}

{
    float points[12];
    points[0]  = x + 200; points[1]  = y + 370;
    points[2]  = x + 250; points[3]  = y + 470;
    points[4]  = x + 225; points[5]  = y + 470;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_fill_polygon(arg1 := input_arg1; points := input_points; point_count := input_point_count; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4912](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4912) · [canvas.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_117e44cc097a7762"></a>
## `nk_fill_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `rounding` | `float` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_fill_rect ( struct nk_command_buffer * , struct nk_rect , float rounding , struct nk_color )
```

filled shades

**Native result:** `void`.

**Upstream usage excerpt:**

```c
if (canvas_begin(ctx, &canvas, NK_WINDOW_BORDER|NK_WINDOW_MOVABLE|NK_WINDOW_SCALABLE|
    NK_WINDOW_CLOSABLE|NK_WINDOW_MINIMIZABLE|NK_WINDOW_TITLE, 10, 10, 500, 550, nk_rgb(250,250,250)))
{
    float x = canvas.painter->clip.x, y = canvas.painter->clip.y;

    nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
    nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
    /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
    nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
    nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
    nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
    nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_fill_rect(arg1 := input_arg1; arg2 := input_arg2; rounding := input_rounding; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4906](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4906) · [nuklear.h:4907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4907) · [canvas.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L57)


<a id="method-capi_4a3a9444a318050c"></a>
## `nk_fill_rect_multi_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `left` | `struct nk_color` | Parameter of the source C declaration. |
| `top` | `struct nk_color` | Parameter of the source C declaration. |
| `right` | `struct nk_color` | Parameter of the source C declaration. |
| `bottom` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_fill_rect_multi_color ( struct nk_command_buffer * , struct nk_rect , struct nk_color left , struct nk_color top , struct nk_color right , struct nk_color bottom )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_fill_rect_multi_color(arg1 := input_arg1; arg2 := input_arg2; left := input_left; top := input_top; right := input_right; bottom := input_bottom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4908)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ef062c4e121d69e"></a>
## `nk_fill_triangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `x0` | `float` | Parameter of the source C declaration. |
| `y0` | `float` | Parameter of the source C declaration. |
| `x1` | `float` | Parameter of the source C declaration. |
| `y1` | `float` | Parameter of the source C declaration. |
| `x2` | `float` | Parameter of the source C declaration. |
| `y2` | `float` | Parameter of the source C declaration. |
| `arg8` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_fill_triangle ( struct nk_command_buffer * , float x0 , float y0 , float x1 , float y1 , float x2 , float y2 , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
/* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

{
    float points[12];
    points[0]  = x + 200; points[1]  = y + 250;
    points[2]  = x + 250; points[3]  = y + 350;
    points[4]  = x + 225; points[5]  = y + 350;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_fill_triangle(arg1 := input_arg1; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; arg8 := input_arg8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4911](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4911) · [canvas.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35acb85a2aa07290"></a>
## `nk_filter_ascii`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_ascii ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_ascii(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4623](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4623)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ffcd70ada3b45eba"></a>
## `nk_filter_binary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_binary ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_binary(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4628](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4628)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8820e8d8ced66def"></a>
## `nk_filter_decimal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_decimal ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_decimal(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4625)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1da694699efe3bde"></a>
## `nk_filter_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_default ( const struct nk_text_edit * , nk_rune unicode )
```

filter function

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_default(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4621](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4621) · [nuklear.h:4622](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4622)


<a id="method-capi_b5f6b15bd2ddf281"></a>
## `nk_filter_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_float ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_float(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4624](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4624)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97472ab0156ec510"></a>
## `nk_filter_hex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_hex ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_hex(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4626](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4626)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d96ecb81144363cc"></a>
## `nk_filter_oct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_text_edit *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_filter_oct ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_filter_oct(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4627)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae0ce3f9f8bff94a"></a>
## `nk_font_atlas_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_font_config *` | Parameter of the source C declaration. |

```c
NK_API struct nk_font * nk_font_atlas_add ( struct nk_font_atlas * , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_add(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4365](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4365)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_588b4bd87727164c"></a>
## `nk_font_atlas_add_compressed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `memory` | `void *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |
| `height` | `float` | Parameter of the source C declaration. |
| `arg5` | `const struct nk_font_config *` | Parameter of the source C declaration. |

```c
NK_API struct nk_font * nk_font_atlas_add_compressed ( struct nk_font_atlas * , void * memory , nk_size size , float height , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_add_compressed(arg1 := input_arg1; memory := input_memory; size := input_size; height := input_height; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4373](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4373)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e3941c507a1c551"></a>
## `nk_font_atlas_add_compressed_base85`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `data` | `const char *` | Parameter of the source C declaration. |
| `height` | `float` | Parameter of the source C declaration. |
| `config` | `const struct nk_font_config *` | Parameter of the source C declaration. |

```c
NK_API struct nk_font * nk_font_atlas_add_compressed_base85 ( struct nk_font_atlas * , const char * data , float height , const struct nk_font_config * config )
```

**Native result:** `struct nk_font *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_add_compressed_base85(arg1 := input_arg1; data := input_data; height := input_height; config := input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4374](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ee2e31dace481c9"></a>
## `nk_font_atlas_add_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `height` | `float` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_font_config *` | Parameter of the source C declaration. |

```c
NK_API struct nk_font * nk_font_atlas_add_default ( struct nk_font_atlas * , float height , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_add_default(arg1 := input_arg1; height := input_height; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4367](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4367)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5b652c2b1f975c7"></a>
## `nk_font_atlas_add_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `atlas` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `file_path` | `const char *` | Parameter of the source C declaration. |
| `height` | `float` | Parameter of the source C declaration. |
| `arg4` | `const struct nk_font_config *` | Parameter of the source C declaration. |

```c
NK_API struct nk_font * nk_font_atlas_add_from_file ( struct nk_font_atlas * atlas , const char * file_path , float height , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_add_from_file(atlas := input_atlas; file_path := input_file_path; height := input_height; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4371](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bff94ae6b120038b"></a>
## `nk_font_atlas_add_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `atlas` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `memory` | `void *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |
| `height` | `float` | Parameter of the source C declaration. |
| `config` | `const struct nk_font_config *` | Parameter of the source C declaration. |

```c
NK_API struct nk_font * nk_font_atlas_add_from_memory ( struct nk_font_atlas * atlas , void * memory , nk_size size , float height , const struct nk_font_config * config )
```

**Native result:** `struct nk_font *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_add_from_memory(atlas := input_atlas; memory := input_memory; size := input_size; height := input_height; config := input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4369](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_528070c148d3b8d9"></a>
## `nk_font_atlas_bake`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `arg4` | `enum nk_font_atlas_format` | Parameter of the source C declaration. |

```c
NK_API const void * nk_font_atlas_bake ( struct nk_font_atlas * , int * width , int * height , enum nk_font_atlas_format )
```

**Native result:** `const void *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_bake(arg1 := input_arg1; width := input_width; height := input_height; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4375](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4375)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ff98ecb6b62586e"></a>
## `nk_font_atlas_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_begin ( struct nk_font_atlas * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_begin(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4363](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_225195f93b9f65a6"></a>
## `nk_font_atlas_cleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `atlas` | `struct nk_font_atlas *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_cleanup ( struct nk_font_atlas * atlas )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_cleanup(atlas := input_atlas)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4378](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4378)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5d1eb8b17162fdf"></a>
## `nk_font_atlas_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_clear ( struct nk_font_atlas * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_clear(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4379](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4379)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_961bd8f842e69dda"></a>
## `nk_font_atlas_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `tex` | `nk_handle` | Parameter of the source C declaration. |
| `arg3` | `struct nk_draw_null_texture *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_end ( struct nk_font_atlas * , nk_handle tex , struct nk_draw_null_texture * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_end(arg1 := input_arg1; tex := input_tex; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4376](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4376)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_465a9237e88e7986"></a>
## `nk_font_atlas_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_allocator *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_init ( struct nk_font_atlas * , const struct nk_allocator * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_init(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4361](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4361)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3986a1d2121be9b"></a>
## `nk_font_atlas_init_custom`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |
| `persistent` | `const struct nk_allocator *` | Parameter of the source C declaration. |
| `transient` | `const struct nk_allocator *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_init_custom ( struct nk_font_atlas * , const struct nk_allocator * persistent , const struct nk_allocator * transient )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_init_custom(arg1 := input_arg1; persistent := input_persistent; transient := input_transient)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4362](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4362)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3133e2c8868ab7fd"></a>
## `nk_font_atlas_init_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_font_atlas *` | Parameter of the source C declaration. |

```c
NK_API void nk_font_atlas_init_default ( struct nk_font_atlas * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_font_atlas_init_default(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4359](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0d61ec036cfb78d"></a>
## `nk_font_chinese_glyph_ranges`

### Arguments

No arguments.

```c
NK_API const nk_rune * nk_font_chinese_glyph_ranges ( void )
```

**Native result:** `const nk_rune *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_chinese_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4354](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c55e0a5ecff3945d"></a>
## `nk_font_config`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pixel_height` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_font_config nk_font_config ( float pixel_height )
```

**Native result:** `struct nk_font_config`.

**Call shape:**

```lm2
ui\nuklear\nk_font_config(pixel_height := input_pixel_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4364](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4364)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42965cd47e7fdef5"></a>
## `nk_font_cyrillic_glyph_ranges`

### Arguments

No arguments.

```c
NK_API const nk_rune * nk_font_cyrillic_glyph_ranges ( void )
```

**Native result:** `const nk_rune *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_cyrillic_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4355](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4355)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14eb968b7c6df019"></a>
## `nk_font_default_glyph_ranges`

### Arguments

No arguments.

```c
NK_API const nk_rune * nk_font_default_glyph_ranges ( void )
```

some language glyph codepoint ranges

**Native result:** `const nk_rune *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_default_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4352](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4352) · [nuklear.h:4353](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4353)


<a id="method-capi_5500517c5e5ea639"></a>
## `nk_font_find_glyph`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_font *` | Parameter of the source C declaration. |
| `unicode` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API const struct nk_font_glyph * nk_font_find_glyph ( const struct nk_font * , nk_rune unicode )
```

**Native result:** `const struct nk_font_glyph *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_find_glyph(arg1 := input_arg1; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4377](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4377)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5bb1001f66b73c18"></a>
## `nk_font_korean_glyph_ranges`

### Arguments

No arguments.

```c
NK_API const nk_rune * nk_font_korean_glyph_ranges ( void )
```

**Native result:** `const nk_rune *`.

**Call shape:**

```lm2
ui\nuklear\nk_font_korean_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4356](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4356)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d121012a0f9d66e"></a>
## `nk_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_free ( struct nk_context * )
```

Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

```c
void nk_free(struct nk_context *ctx);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:682](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L682) · [nuklear.h:692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692)


<a id="method-capi_d36094e3eb4d3fc2"></a>
## `nk_get_null_rect`

### Arguments

No arguments.

```c
NK_API struct nk_rect nk_get_null_rect ( void )
```

**Native result:** `struct nk_rect`.

**Call shape:**

```lm2
ui\nuklear\nk_get_null_rect()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4055](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4055)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb04848447116e60"></a>
## `nk_group_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | [in] \| Must be an unique identifier for this group that is also used for the group header |
| `arg3` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_group_begin ( struct nk_context * , const char * title , nk_flags )
```

Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin(struct nk_context*, const char *title, nk_flags); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Upstream usage excerpt:**

```c
/* calculate scrolled node window position and size */
nk_layout_space_push(ctx, nk_rect(it->bounds.x - nodedit->scrolling.x,
    it->bounds.y - nodedit->scrolling.y, it->bounds.w, it->bounds.h));

/* execute node window */
if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
{
    /* always have last selected node on top */

    node = nk_window_get_panel(ctx);
    if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
        (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
        nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_group_begin(arg1 := input_arg1; title := input_title; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2889) · [nuklear.h:2903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903) · [node_editor.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L192)


<a id="method-capi_e0cdf75283f456e4"></a>
## `nk_group_begin_titled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `title` | `const char *` | [in] \| Group header title |
| `arg4` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_group_begin_titled ( struct nk_context * , const char * name , const char * title , nk_flags )
```

Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_group_begin_titled(arg1 := input_arg1; name := input_name; title := input_title; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2905) · [nuklear.h:2918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918)


<a id="method-capi_e72ff9a24cc37db1"></a>
## `nk_group_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_group_end ( struct nk_context * )
```

# # nk_group_end Ends a widget group ```c void nk_group_end(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
    it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
    it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
    it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
    /* ====================================================*/
    nk_group_end(ctx);
}
{
    /* node connector and linking */
    float space;
    struct nk_rect bounds;
    bounds = nk_layout_space_rect_to_local(ctx, node->bounds);
    bounds.x += nodedit->scrolling.x;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_group_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2920](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2920) · [nuklear.h:2931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931) · [node_editor.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L213)


<a id="method-capi_eefeb4575f6b0fd7"></a>
## `nk_group_get_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `id` | `const char *` | [in] \| The id of the group to get the scroll position of |
| `x_offset` | `nk_uint *` | [in] \| A pointer to the x offset output (or NULL to ignore) |
| `y_offset` | `nk_uint *` | [in] \| A pointer to the y offset output (or NULL to ignore) |

```c
NK_API void nk_group_get_scroll ( struct nk_context * , const char * id , nk_uint * x_offset , nk_uint * y_offset )
```

# # nk_group_get_scroll Gets the scroll position of the given group. ```c void nk_group_get_scroll(struct nk_context*, const char *id, nk_uint *x_offset, nk_uint *y_offset); ```

Parameter    | Description
-------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_group_get_scroll(arg1 := input_arg1; id := input_id; x_offset := input_x_offset; y_offset := input_y_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2985](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2985) · [nuklear.h:2999](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2999)


<a id="method-capi_81bce14f63f5e337"></a>
## `nk_group_scrolled_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `off` | `struct nk_scroll *` | [in] \| Both x- and y- scroll offset. Allows for manual scrollbar control |
| `title` | `const char *` | [in] \| Window unique group title used to both identify and display in the group header |
| `arg4` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_group_scrolled_begin ( struct nk_context * , struct nk_scroll * off , const char * title , nk_flags )
```

# # nk_group_scrolled_begin Starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_begin(struct nk_context*, struct nk_scroll *off, const char *title, nk_flags); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_group_scrolled_begin(arg1 := input_arg1; off := input_off; title := input_title; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2953](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2953) · [nuklear.h:2970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2970)


<a id="method-capi_45c6dd959d26dcf9"></a>
## `nk_group_scrolled_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_group_scrolled_end ( struct nk_context * )
```

# # nk_group_scrolled_end Ends a widget group after calling nk_group_scrolled_offset_begin or nk_group_scrolled_begin. ```c void nk_group_scrolled_end(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_group_scrolled_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2972) · [nuklear.h:2983](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2983)


<a id="method-capi_f4373d9ab0a3625d"></a>
## `nk_group_scrolled_offset_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `x_offset` | `nk_uint *` | [in] \| Scrollbar x-offset to offset all widgets inside the group horizontally. |
| `y_offset` | `nk_uint *` | [in] \| Scrollbar y-offset to offset all widgets inside the group vertically |
| `title` | `const char *` | [in] \| Window unique group title used to both identify and display in the group header |
| `flags` | `nk_flags` | [in] \| Window flags from the nk_panel_flags section |

```c
NK_API nk_bool nk_group_scrolled_offset_begin ( struct nk_context * , nk_uint * x_offset , nk_uint * y_offset , const char * title , nk_flags flags )
```

# # nk_group_scrolled_offset_begin starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_offset_begin(struct nk_context*, nk_uint *x_offset, nk_uint *y_offset, const char *title, nk_flags flags); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_group_scrolled_offset_begin(arg1 := input_arg1; x_offset := input_x_offset; y_offset := input_y_offset; title := input_title; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2933](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2933) · [nuklear.h:2951](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2951)


<a id="method-capi_441e904cfc04e35a"></a>
## `nk_group_set_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `id` | `const char *` | [in] \| The id of the group to scroll |
| `x_offset` | `nk_uint` | [in] \| The x offset to scroll to |
| `y_offset` | `nk_uint` | [in] \| The y offset to scroll to |

```c
NK_API void nk_group_set_scroll ( struct nk_context * , const char * id , nk_uint x_offset , nk_uint y_offset )
```

# # nk_group_set_scroll Sets the scroll position of the given group. ```c void nk_group_set_scroll(struct nk_context*, const char *id, nk_uint x_offset, nk_uint y_offset); ```

Parameter    | Description
-------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_group_set_scroll(arg1 := input_arg1; id := input_id; x_offset := input_x_offset; y_offset := input_y_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3001](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3001) · [nuklear.h:3015](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3015)


<a id="method-capi_ac516eef22e79533"></a>
## `nk_handle_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_handle nk_handle_id ( int )
```

**Native result:** `nk_handle`.

**Call shape:**

```lm2
ui\nuklear\nk_handle_id(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e63e7ddb46512735"></a>
## `nk_handle_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |

```c
NK_API nk_handle nk_handle_ptr ( void * )
```

**Native result:** `nk_handle`.

**Call shape:**

```lm2
ui\nuklear\nk_handle_ptr(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4021](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac591a093b82b70f"></a>
## `nk_hsv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `int` | Parameter of the source C declaration. |
| `s` | `int` | Parameter of the source C declaration. |
| `v` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsv ( int h , int s , int v )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsv(h := input_h; s := input_s; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3980)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e85dd5e94a74ec6b"></a>
## `nk_hsv_bv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsv` | `const nk_byte *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsv_bv ( const nk_byte * hsv )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsv_bv(hsv := input_hsv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3982](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3982)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b10eee5dbe1b1b6"></a>
## `nk_hsv_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `float` | Parameter of the source C declaration. |
| `s` | `float` | Parameter of the source C declaration. |
| `v` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsv_f ( float h , float s , float v )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsv_f(h := input_h; s := input_s; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3983](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3983)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfa0d71a8a80a6cb"></a>
## `nk_hsv_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsv` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsv_fv ( const float * hsv )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsv_fv(hsv := input_hsv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3984](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3984)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b2276d440ccf77c"></a>
## `nk_hsv_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsv` | `const int *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsv_iv ( const int * hsv )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsv_iv(hsv := input_hsv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3981](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3981)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa6e6d83a5557c22"></a>
## `nk_hsva`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `int` | Parameter of the source C declaration. |
| `s` | `int` | Parameter of the source C declaration. |
| `v` | `int` | Parameter of the source C declaration. |
| `a` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsva ( int h , int s , int v , int a )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsva(h := input_h; s := input_s; v := input_v; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3986](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3986)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31f38fcb2ee37a18"></a>
## `nk_hsva_bv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva` | `const nk_byte *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsva_bv ( const nk_byte * hsva )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsva_bv(hsva := input_hsva)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3988)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d864a24d1cf154dc"></a>
## `nk_hsva_colorf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `float` | Parameter of the source C declaration. |
| `s` | `float` | Parameter of the source C declaration. |
| `v` | `float` | Parameter of the source C declaration. |
| `a` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_colorf nk_hsva_colorf ( float h , float s , float v , float a )
```

**Native result:** `struct nk_colorf`.

**Call shape:**

```lm2
ui\nuklear\nk_hsva_colorf(h := input_h; s := input_s; v := input_v; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3975)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c9a377283576eae"></a>
## `nk_hsva_colorfv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_colorf nk_hsva_colorfv ( const float * c )
```

**Native result:** `struct nk_colorf`.

**Upstream usage excerpt:**

```c
        nk_colorf_hsva_fv(hsva, combo_color2);
        hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
        hsva[1] = nk_propertyf(ctx, "#S:", 0, hsva[1], 1.0f, 0.01f,0.05f);
        hsva[2] = nk_propertyf(ctx, "#V:", 0, hsva[2], 1.0f, 0.01f,0.05f);
        hsva[3] = nk_propertyf(ctx, "#A:", 0, hsva[3], 1.0f, 0.01f,0.05f);
        combo_color2 = nk_hsva_colorfv(hsva);
    }
    nk_combo_end(ctx);
}
/* progressbar combobox */
sum = prog_a + prog_b + prog_c + prog_d;
sprintf(buffer, "%lu", sum);
if (nk_combo_begin_label(ctx, buffer, nk_vec2(200,200))) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_hsva_colorfv(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3976) · [overview.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L472)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71aa825ef40148bd"></a>
## `nk_hsva_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `float` | Parameter of the source C declaration. |
| `s` | `float` | Parameter of the source C declaration. |
| `v` | `float` | Parameter of the source C declaration. |
| `a` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsva_f ( float h , float s , float v , float a )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsva_f(h := input_h; s := input_s; v := input_v; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3989](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3989)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62e15260e9cee9f3"></a>
## `nk_hsva_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsva_fv ( const float * hsva )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsva_fv(hsva := input_hsva)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3990](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3990)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2f1b99486e11ee3"></a>
## `nk_hsva_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsva` | `const int *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_hsva_iv ( const int * hsva )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_hsva_iv(hsva := input_hsva)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3987](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3987)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7e2746b8228d7724"></a>
## `nk_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |

```c
NK_API void nk_image ( struct nk_context * , struct nk_image )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_image(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3364](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3364)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27604de57003ef01"></a>
## `nk_image_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_image_color ( struct nk_context * , struct nk_image , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_image_color(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3365](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3365)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08caa56742bf1d25"></a>
## `nk_image_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | Parameter of the source C declaration. |

```c
NK_API struct nk_image nk_image_handle ( nk_handle )
```

**Native result:** `struct nk_image`.

**Call shape:**

```lm2
ui\nuklear\nk_image_handle(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4023](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4023)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3271304776b223c3"></a>
## `nk_image_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_image nk_image_id ( int )
```

**Native result:** `struct nk_image`.

**Call shape:**

```lm2
ui\nuklear\nk_image_id(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4025](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4025)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17d4d056724d1516"></a>
## `nk_image_is_subimage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `const struct nk_image *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_image_is_subimage ( const struct nk_image * img )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_image_is_subimage(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4026](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4026)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06ec17d396adfa6e"></a>
## `nk_image_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |

```c
NK_API struct nk_image nk_image_ptr ( void * )
```

**Native result:** `struct nk_image`.

**Call shape:**

```lm2
ui\nuklear\nk_image_ptr(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4024](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4024)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49f6b38ad3558d85"></a>
## `nk_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_allocator *` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_user_font *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_init ( struct nk_context * , const struct nk_allocator * , const struct nk_user_font * )
```

# nk_init Initializes a `nk_context` struct with memory allocation callbacks for nuklear to allocate memory from. Used internally for `nk_init_default` and provides a kitchen sink allocation interface to nuklear. Can be useful for cases like monitoring memory consumption.

```c
nk_bool nk_init(struct nk_context *ctx, const struct nk_allocator *alloc, const struct nk_user_font *font);
```

Parameter   | Description
------------|---------------------------------------------------------------

**Result:** either `false(0)` on failure or `true(1)` on success.

**Call shape:**

```lm2
ui\nuklear\nk_init(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L627) · [nuklear.h:645](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645)


<a id="method-capi_0d577a8be5aa08e0"></a>
## `nk_init_custom`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `cmds` | `struct nk_buffer *` | [in] Must point to a previously initialized memory buffer either fixed or dynamic to store draw commands into |
| `pool` | `struct nk_buffer *` | [in] Must point to a previously initialized memory buffer either fixed or dynamic to store windows, panels and tables |
| `arg4` | `const struct nk_user_font *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_init_custom ( struct nk_context * , struct nk_buffer * cmds , struct nk_buffer * pool , const struct nk_user_font * )
```

Initializes a `nk_context` struct from two different either fixed or growing buffers.

The first buffer is for allocating draw commands while the second buffer is
used for allocating windows, panels and state tables.

```c
nk_bool nk_init_custom(struct nk_context *ctx, struct nk_buffer *cmds, struct nk_buffer *pool, const struct nk_user_font *font);
```

**Result:** either `false(0)` on failure or `true(1)` on success.

**Call shape:**

```lm2
ui\nuklear\nk_init_custom(arg1 := input_arg1; cmds := input_cmds; pool := input_pool; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L647) · [nuklear.h:665](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665)


<a id="method-capi_24bfb7f80e50d418"></a>
## `nk_init_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_user_font *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_init_default ( struct nk_context * , const struct nk_user_font * )
```

# nk_init_default Initializes a `nk_context` struct with a default standard library allocator. Should be used if you don't want to be bothered with memory management in nuklear.

```c
nk_bool nk_init_default(struct nk_context *ctx, const struct nk_user_font *font);
```

Parameter   | Description
------------|---------------------------------------------------------------

**Result:** either `false(0)` on failure or `true(1)` on success.

**Call shape:**

```lm2
ui\nuklear\nk_init_default(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L584) · [nuklear.h:600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600)


<a id="method-capi_08f70698b1f2d195"></a>
## `nk_init_fixed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `memory` | `void *` | [in] \| Must point to a previously allocated memory block |
| `size` | `nk_size` | [in] \| Must contain the total size of memory |
| `arg4` | `const struct nk_user_font *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_init_fixed ( struct nk_context * , void * memory , nk_size size , const struct nk_user_font * )
```

# nk_init_fixed Initializes a `nk_context` struct from single fixed size memory block Should be used if you want complete control over nuklear's memory management. Especially recommended for system with little memory or systems with virtual memory. For the later case you can just allocate for example 16MB of virtual memory and only the required amount of memory will actually be committed.

```c
nk_bool nk_init_fixed(struct nk_context *ctx, void *memory, nk_size size, const struct nk_user_font *font);
```

**Result:** either `false(0)` on failure or `true(1)` on success.

warning: Make sure the passed memory block is aligned correctly for `nk_draw_commands`.

Parameter   | Description
------------|--------------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_init_fixed(arg1 := input_arg1; memory := input_memory; size := input_size; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:602](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L602) · [nuklear.h:625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625)


<a id="method-capi_4d56cd26de1674ab"></a>
## `nk_input_any_mouse_click_in_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_any_mouse_click_in_rect ( const struct nk_input * , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_any_mouse_click_in_rect(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4966](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4966)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed63e76093658728"></a>
## `nk_input_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_input_begin ( struct nk_context * )
```

Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.

```c
void nk_input_begin(struct nk_context*);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_input_begin(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L835) · [nuklear.h:846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846)


<a id="method-capi_b4630e8e1da6baa5"></a>
## `nk_input_button`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `x` | `int` | [in] Must contain an integer describing mouse cursor x-position on click up/down |
| `y` | `int` | [in] Must contain an integer describing mouse cursor y-position on click up/down |
| `down` | `nk_bool` | [in] Must be 0 for key is up and 1 for key is down |

```c
NK_API void nk_input_button ( struct nk_context * , enum nk_buttons , int x , int y , nk_bool down )
```

Mirrors the state of a specific mouse button to nuklear

```c
void nk_input_button(struct nk_context *ctx, enum nk_buttons btn, int x, int y, nk_bool down);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_input_button(arg1 := input_arg1; arg2 := input_arg2; x := input_x; y := input_y; down := input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:876](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L876) · [nuklear.h:890](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L890)


<a id="method-capi_97c6f2dfbb6c9b56"></a>
## `nk_input_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `char` | Parameter of the source C declaration. |

```c
NK_API void nk_input_char ( struct nk_context * , char )
```

Copies a single ASCII character into an internal text buffer

This is basically a helper function to quickly push ASCII characters into
nuklear.

**Native result:** `void`.

note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

```c
void nk_input_char(struct nk_context *ctx, char c);
```

**Call shape:**

```lm2
ui\nuklear\nk_input_char(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L908) · [nuklear.h:924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924)


<a id="method-capi_21e730ebd98c38d0"></a>
## `nk_input_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_input_end ( struct nk_context * )
```

End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.

```c
void nk_input_end(struct nk_context *ctx);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_input_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L957) · [nuklear.h:968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968)


<a id="method-capi_7a7545ccb702493b"></a>
## `nk_input_glyph`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const nk_glyph` | Parameter of the source C declaration. |

```c
NK_API void nk_input_glyph ( struct nk_context * , const nk_glyph )
```

Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.

**Native result:** `void`.

note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

```c
void nk_input_glyph(struct nk_context *ctx, const nk_glyph g);
```

**Call shape:**

```lm2
ui\nuklear\nk_input_glyph(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:926](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L926) · [nuklear.h:939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L939)


<a id="method-capi_f583d75d667aab78"></a>
## `nk_input_has_mouse_click`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_has_mouse_click ( const struct nk_input * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_has_mouse_click(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_464727fac2af597f"></a>
## `nk_input_has_mouse_click_down_in_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |
| `down` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_has_mouse_click_down_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect , nk_bool down )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
circle.y = node->bounds.y + space * (float)(n+1);
circle.w = 8; circle.h = 8;
nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));

/* start linking process */
if (nk_input_has_mouse_click_down_in_rect(in, NK_BUTTON_LEFT, circle, nk_true)) {
    nodedit->linking.active = nk_true;
    nodedit->linking.node = it;
    nodedit->linking.input_id = it->ID;
    nodedit->linking.input_slot = n;
}

/* draw curve from linked node slot to mouse position */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_has_mouse_click_down_in_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; down := input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4963](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4963) · [node_editor.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5df41636853b6eb"></a>
## `nk_input_has_mouse_click_in_button_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_has_mouse_click_in_button_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_has_mouse_click_in_button_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4962](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4962)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68d43e2cdb6ef8d8"></a>
## `nk_input_has_mouse_click_in_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_has_mouse_click_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_has_mouse_click_in_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4961](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4961)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e8dd2f6a89c5a4a"></a>
## `nk_input_is_key_down`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_keys` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_key_down ( const struct nk_input * , enum nk_keys )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_key_down(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9e704cbe91da003f"></a>
## `nk_input_is_key_pressed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_keys` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_key_pressed ( const struct nk_input * , enum nk_keys )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_key_pressed(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d2de3c33ee982fd"></a>
## `nk_input_is_key_released`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_keys` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_key_released ( const struct nk_input * , enum nk_keys )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_key_released(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4979](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bd1c6c553d849b36"></a>
## `nk_input_is_mouse_click_down_in_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i` | `const struct nk_input *` | Parameter of the source C declaration. |
| `id` | `enum nk_buttons` | Parameter of the source C declaration. |
| `b` | `struct nk_rect` | Parameter of the source C declaration. |
| `down` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_click_down_in_rect ( const struct nk_input * i , enum nk_buttons id , struct nk_rect b , nk_bool down )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_click_down_in_rect(i := input_i; id := input_id; b := input_b; down := input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4965](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4965)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c772194526f8abd5"></a>
## `nk_input_is_mouse_click_in_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_click_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_click_in_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4964](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4964)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74362c17943e7200"></a>
## `nk_input_is_mouse_down`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_down ( const struct nk_input * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        }
        nk_layout_space_end(ctx);

        /* window content scrolling */
        if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
            nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
            nodedit->scrolling.x += in->mouse.delta.x;
            nodedit->scrolling.y += in->mouse.delta.y;
        }
    }
    nk_end(ctx);
    return !nk_window_is_closed(ctx, "NodeEdit");
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_down(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975) · [node_editor.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1861e8d57a8ee7d4"></a>
## `nk_input_is_mouse_hovering_delay_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `float *` | Parameter of the source C declaration. |
| `arg4` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_hovering_delay_rect ( const struct nk_context * , struct nk_rect , float * , float )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_delay_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4970)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1039e1176058c92e"></a>
## `nk_input_is_mouse_hovering_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_hovering_rect ( const struct nk_input * , struct nk_rect )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        circle.x = node->bounds.x-4;
        circle.y = node->bounds.y + space * (float)(n+1);
        circle.w = 8; circle.h = 8;
        nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));
        if (nk_input_is_mouse_released(in, NK_BUTTON_LEFT) &&
            nk_input_is_mouse_hovering_rect(in, circle) &&
            nodedit->linking.active && nodedit->linking.node != it) {
            nodedit->linking.active = nk_false;
            node_editor_link(nodedit, nodedit->linking.input_id,
                nodedit->linking.input_slot, it->ID, n);
        }
    }
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_rect(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4968) · [node_editor.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L260)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c11fdfabd399bc11"></a>
## `nk_input_is_mouse_hovering_still_delay_clicked_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `float *` | Parameter of the source C declaration. |
| `arg4` | `float` | Parameter of the source C declaration. |
| `arg5` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_hovering_still_delay_clicked_rect ( const struct nk_context * , struct nk_rect , float * , float , nk_bool * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_still_delay_clicked_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4972)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efec70ec48a28bac"></a>
## `nk_input_is_mouse_hovering_still_delay_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `float *` | Parameter of the source C declaration. |
| `arg4` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_hovering_still_delay_rect ( const struct nk_context * , struct nk_rect , float * , float )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover motionless longer a custom delayed tooltip", NK_TEXT_LEFT);
if (nk_input_is_mouse_hovering_still_delay_rect(ctx, bounds, &delay_timer, 1.5)) {
    nk_tooltip(ctx, "This is a custom delayed tooltip");
}

bounds = nk_widget_bounds(ctx);
if (nk_button_label(ctx, "Delayed tooltip with click sensitivity")) {
    clicked = nk_true;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_still_delay_rect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4971](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4971) · [overview.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L891)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f3b94e022234f63"></a>
## `nk_input_is_mouse_hovering_still_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_hovering_still_rect ( const struct nk_input * , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_still_rect(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4969](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4969)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_528c2ca2d5124a46"></a>
## `nk_input_is_mouse_moved`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_moved ( const struct nk_input * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_moved(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68c2fd4c63cab2fa"></a>
## `nk_input_is_mouse_pressed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_pressed ( const struct nk_input * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_layout_row_dynamic(ctx, 30, 1);
nk_label(ctx, "Mouse Buttons", NK_TEXT_LEFT);
nk_layout_row_dynamic(ctx, 20, 2);
for (i = 0; i < NK_BUTTON_MAX; i++) {
    nk_label(ctx, button_names[i], NK_TEXT_LEFT);
    if (nk_input_is_mouse_pressed(in, (enum nk_buttons)i))
        nk_label(ctx, "Pressed", NK_TEXT_LEFT);
    else if (nk_input_is_mouse_down(in, (enum nk_buttons)i))
        nk_label(ctx, "Down", NK_TEXT_LEFT);
    else if (nk_input_is_mouse_released(in, (enum nk_buttons)i))
        nk_label(ctx, "Released", NK_TEXT_LEFT);
    else
        nk_label(ctx, "Up", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_pressed(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976) · [overview.c:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1498)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cec70e455b1cfb0"></a>
## `nk_input_is_mouse_prev_hovering_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_prev_hovering_rect ( const struct nk_input * , struct nk_rect )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

/* scaler */
bounds = nk_widget_bounds(ctx);
nk_spacing(ctx, 1);
if ((nk_input_is_mouse_hovering_rect(in, bounds) ||
    nk_input_is_mouse_prev_hovering_rect(in, bounds)) &&
    nk_input_is_mouse_down(in, NK_BUTTON_LEFT))
{
    a = row_layout[0] + in->mouse.delta.x;
    b = row_layout[2] - in->mouse.delta.x;
}

/* middle space */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_prev_hovering_rect(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4967](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4967) · [overview.c:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1352)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c29172f4ff28a2b"></a>
## `nk_input_is_mouse_released`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_is_mouse_released ( const struct nk_input * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    struct nk_rect circle;
    circle.x = node->bounds.x-4;
    circle.y = node->bounds.y + space * (float)(n+1);
    circle.w = 8; circle.h = 8;
    nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));
    if (nk_input_is_mouse_released(in, NK_BUTTON_LEFT) &&
        nk_input_is_mouse_hovering_rect(in, circle) &&
        nodedit->linking.active && nodedit->linking.node != it) {
        nodedit->linking.active = nk_false;
        node_editor_link(nodedit, nodedit->linking.input_id,
            nodedit->linking.input_slot, it->ID, n);
    }
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_is_mouse_released(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977) · [node_editor.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L259)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9aa49e8dcd45ec22"></a>
## `nk_input_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_keys` | Parameter of the source C declaration. |
| `down` | `nk_bool` | [in] Must be 0 for key is up and 1 for key is down |

```c
NK_API void nk_input_key ( struct nk_context * , enum nk_keys , nk_bool down )
```

Mirrors the state of a specific key to nuklear

```c
void nk_input_key(struct nk_context*, enum nk_keys key, nk_bool down);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_input_key(arg1 := input_arg1; arg2 := input_arg2; down := input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L862) · [nuklear.h:874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874)


<a id="method-capi_4c23222a9cbe76be"></a>
## `nk_input_motion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `x` | `int` | [in] Must hold an integer describing the current mouse cursor x-position |
| `y` | `int` | [in] Must hold an integer describing the current mouse cursor y-position |

```c
NK_API void nk_input_motion ( struct nk_context * , int x , int y )
```

Mirrors current mouse position to nuklear

```c
void nk_input_motion(struct nk_context *ctx, int x, int y);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_input_motion(arg1 := input_arg1; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L848) · [nuklear.h:860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860)


<a id="method-capi_c75069b08a92e28c"></a>
## `nk_input_mouse_clicked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_input *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `arg3` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_input_mouse_clicked ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
{
    /* always have last selected node on top */

    node = nk_window_get_panel(ctx);
    if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
        (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
        nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
        nodedit->end != it)
    {
        updated = it;
    }

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_input_mouse_clicked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4974](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974) · [node_editor.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L197)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5ea3929d14bdd72"></a>
## `nk_input_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `val` | `struct nk_vec2` | [in] \| vector with both X- as well as Y-scroll value |

```c
NK_API void nk_input_scroll ( struct nk_context * , struct nk_vec2 val )
```

Copies the last mouse scroll value to nuklear.

Is generally a scroll value. So does not have to come from mouse and could
also originate from balls, tracks, linear guide rails, or other programs.

```c
void nk_input_scroll(struct nk_context *ctx, struct nk_vec2 val);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_input_scroll(arg1 := input_arg1; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:892](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L892) · [nuklear.h:906](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L906)


<a id="method-capi_588a399f23546598"></a>
## `nk_input_unicode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_rune` | Parameter of the source C declaration. |

```c
NK_API void nk_input_unicode ( struct nk_context * , nk_rune )
```

Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

**Native result:** `void`.

note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

```c
void nk_input_unicode(struct nk_context*, nk_rune rune);
```

**Call shape:**

```lm2
ui\nuklear\nk_input_unicode(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L941) · [nuklear.h:955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955)


<a id="method-capi_c39c3e6581821802"></a>
## `nk_item_is_any_active`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API nk_bool nk_item_is_any_active ( const struct nk_context * ctx )
```

# # nk_item_is_any_active

**Result:** if the any window is being hovered or any widget is currently active.
Can be used to decide if input should be processed by UI or your specific input handling.
Example could be UI and 3D camera to move inside a 3D space.
```c
nk_bool nk_item_is_any_active(struct nk_context*);
```

Parameter   | Description
------------|-----------------------------------------------------------
`true(1)` if any window is hovered or any item is active or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_item_is_any_active(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1972) · [nuklear.h:1988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)


<a id="method-capi_d1a5123aba165859"></a>
## `nk_knob_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min` | `float` | Parameter of the source C declaration. |
| `val` | `float *` | Parameter of the source C declaration. |
| `max` | `float` | Parameter of the source C declaration. |
| `step` | `float` | Parameter of the source C declaration. |
| `zero_direction` | `enum nk_heading` | Parameter of the source C declaration. |
| `dead_zone_degrees` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_knob_float ( struct nk_context * , float min , float * val , float max , float step , enum nk_heading zero_direction , float dead_zone_degrees )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
nk_label(ctx, "Property float:", NK_TEXT_LEFT);
nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
nk_label(ctx, "Property int:", NK_TEXT_LEFT);
nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_knob_float(arg1 := input_arg1; min := input_min; val := input_val; max := input_max; step := input_step; zero_direction := input_zero_direction; dead_zone_degrees := input_dead_zone_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3488) · [overview.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L308)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a1adb3d0c8396ac"></a>
## `nk_knob_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min` | `int` | Parameter of the source C declaration. |
| `val` | `int *` | Parameter of the source C declaration. |
| `max` | `int` | Parameter of the source C declaration. |
| `step` | `int` | Parameter of the source C declaration. |
| `zero_direction` | `enum nk_heading` | Parameter of the source C declaration. |
| `dead_zone_degrees` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_knob_int ( struct nk_context * , int min , int * val , int max , int step , enum nk_heading zero_direction , float dead_zone_degrees )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
nk_label(ctx, "Property float:", NK_TEXT_LEFT);
nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
nk_label(ctx, "Property int:", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_knob_int(arg1 := input_arg1; min := input_min; val := input_val; max := input_max; step := input_step; zero_direction := input_zero_direction; dead_zone_degrees := input_dead_zone_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3489](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3489) · [overview.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L306)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf9b8cffa70c7e72"></a>
## `nk_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API void nk_label ( struct nk_context * , const char * , nk_flags align )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            /* about popup */
            static struct nk_rect s = {20, 100, 300, 190};
            if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
            {
                nk_layout_row_dynamic(ctx, 20, 1);
                nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
                nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
                nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
                nk_popup_end(ctx);
            } else show_app_about = nk_false;
        }

#ifdef INCLUDE_STYLE
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3360](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3360) · [overview.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a2555cb527745af"></a>
## `nk_label_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_label_colored ( struct nk_context * , const char * , nk_flags align , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
/* Text Widgets */
nk_layout_row_dynamic(ctx, 20, 1);
nk_label(ctx, "Label aligned left", NK_TEXT_LEFT);
nk_label(ctx, "Label aligned centered", NK_TEXT_CENTERED);
nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

nk_layout_row_static(ctx, 100, 200, 1);
nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
nk_layout_row_dynamic(ctx, 100, 1);
nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_label_colored(arg1 := input_arg1; arg2 := input_arg2; align := input_align; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3361](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3361) · [overview.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a896947815831ed7"></a>
## `nk_label_colored_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_label_colored_wrap ( struct nk_context * , const char * , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_label_colored_wrap(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3363](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07e12c9c4381649b"></a>
## `nk_label_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
NK_API void nk_label_wrap ( struct nk_context * , const char * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
    nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
    nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

    nk_layout_row_static(ctx, 100, 200, 1);
    nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
    nk_layout_row_dynamic(ctx, 100, 1);
    nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
    nk_tree_pop(ctx);
}

if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_label_wrap(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3362](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3362) · [overview.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L188)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45c7b63a64550282"></a>
## `nk_labelf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `arg3` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
NK_API void nk_labelf ( struct nk_context * , nk_flags , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 3 )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

**Upstream usage excerpt:**

```c
option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
nk_slider_int(ctx, 0, &int_slider, 10, 1);

nk_label(ctx, "Slider float", NK_TEXT_LEFT);
nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

Source: [nuklear.h:3367](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3367) · [overview.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L296)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57ace5f7d5ee8060"></a>
## `nk_labelf_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |
| `arg4` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
NK_API void nk_labelf_colored ( struct nk_context * , nk_flags , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 4 )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3368](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76391607b4a98198"></a>
## `nk_labelf_colored_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |
| `arg3` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
NK_API void nk_labelf_colored_wrap ( struct nk_context * , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 3 )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3370](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3370)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63eaa9e53fa9bfee"></a>
## `nk_labelf_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
NK_API void nk_labelf_wrap ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 2 )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3369](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ca64723801b2bc0"></a>
## `nk_labelfv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `arg3` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `arg4` | `va_list` | Parameter of the source C declaration. |

```c
NK_API void nk_labelfv ( struct nk_context * , nk_flags , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 3 )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_labelfv(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3371](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9543c4f00706c5f4"></a>
## `nk_labelfv_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |
| `arg4` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `arg5` | `va_list` | Parameter of the source C declaration. |

```c
NK_API void nk_labelfv_colored ( struct nk_context * , nk_flags , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 4 )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_labelfv_colored(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3372](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d2d53c19fab1b17"></a>
## `nk_labelfv_colored_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color` | Parameter of the source C declaration. |
| `arg3` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `arg4` | `va_list` | Parameter of the source C declaration. |

```c
NK_API void nk_labelfv_colored_wrap ( struct nk_context * , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 3 )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_labelfv_colored_wrap(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3374](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8afa410dc11140a2"></a>
## `nk_labelfv_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `arg3` | `va_list` | Parameter of the source C declaration. |

```c
NK_API void nk_labelfv_wrap ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 2 )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_labelfv_wrap(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3373](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3373)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c93a3845fd63d1c1"></a>
## `nk_layout_ratio_from_pixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `pixel_width` | `float` | Parameter of the source C declaration. |

```c
NK_API float nk_layout_ratio_from_pixel ( const struct nk_context * ctx , float pixel_width )
```

Utility functions to calculate window ratio from pixel size

```c
float nk_layout_ratio_from_pixel(struct nk_context*, float pixel_width);
```

**Result:** `nk_rect` with both position and size of the next row

**Call shape:**

```lm2
ui\nuklear\nk_layout_ratio_from_pixel(ctx := input_ctx; pixel_width := input_pixel_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2490](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2490) · [nuklear.h:2503](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2503)


<a id="method-capi_0dc5b9531e1e6563"></a>
## `nk_layout_reset_min_row_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_reset_min_row_height ( struct nk_context * )
```

Reset the currently used minimum row height back to `font_height + text_padding + padding` ```c void nk_layout_reset_min_row_height(struct nk_context*); ```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_layout_reset_min_row_height(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2466) · [nuklear.h:2474](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2474)


<a id="method-capi_8c322fbaed76900a"></a>
## `nk_layout_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_layout_format` | Parameter of the source C declaration. |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `cols` | `int` | Parameter of the source C declaration. |
| `ratio` | `const float *` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row ( struct nk_context * , enum nk_layout_format , float height , int cols , const float * ratio )
```

Specifies row columns in array as either window ratio or size

```c
void nk_layout_row(struct nk_context*, enum nk_layout_format, float height, int cols, const float *ratio);
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_layout_row_static(ctx, 30, 80, 3);
option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
nk_slider_int(ctx, 0, &int_slider, 10, 1);

nk_label(ctx, "Slider float", NK_TEXT_LEFT);
nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row(arg1 := input_arg1; arg2 := input_arg2; height := input_height; cols := input_cols; ratio := input_ratio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2578](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2578) · [nuklear.h:2591](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2591) · [overview.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L295)


<a id="method-capi_64c50adda544caa5"></a>
## `nk_layout_row_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `fmt` | `enum nk_layout_format` | [in] \| either `NK_DYNAMIC` for window ratio or `NK_STATIC` for fixed size columns |
| `row_height` | `float` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_begin ( struct nk_context * ctx , enum nk_layout_format fmt , float row_height , int cols )
```

Starts a new dynamic or fixed row with given height and columns.

```c
void nk_layout_row_begin(struct nk_context *ctx, enum nk_layout_format fmt, float row_height, int cols);
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
static int mslider = 10;
static nk_bool mcheck = nk_true;
nk_menubar_begin(ctx);

/* menu #1 */
nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
nk_layout_row_push(ctx, 45);
if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
{
    static size_t prog = 40;
    static int slider = 10;
    static nk_bool check = nk_true;
    nk_layout_row_dynamic(ctx, 25, 1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_begin(ctx := input_ctx; fmt := input_fmt; row_height := input_row_height; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2538](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2538) · [nuklear.h:2551](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2551) · [overview.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L44)


<a id="method-capi_9ab58dae79083606"></a>
## `nk_layout_row_dynamic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `cols` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_dynamic ( struct nk_context * ctx , float height , int cols )
```

Sets current row layout to share horizontal space between @cols number of widgets evenly. Once called all subsequent widget calls greater than @cols will allocate a new row with same layout.

```c
void nk_layout_row_dynamic(struct nk_context *ctx, float height, int cols);
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
static double *current = &a;

size_t i = 0;
int solve = 0;
{int len; char buffer[256];
nk_layout_row_dynamic(ctx, 35, 1);
len = snprintf(buffer, 256, "%.2f", *current);
nk_edit_string(ctx, NK_EDIT_SIMPLE, buffer, &len, 255, nk_filter_float);
buffer[len] = 0;
*current = atof(buffer);}

nk_layout_row_dynamic(ctx, 35, 4);
for (i = 0; i < 16; ++i) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_dynamic(ctx := input_ctx; height := input_height; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2505) · [nuklear.h:2519](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2519) · [calculator.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L17)


<a id="method-capi_483b2ca832fbd497"></a>
## `nk_layout_row_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_end ( struct nk_context * )
```

Finished previously started row

```c
void nk_layout_row_end(struct nk_context*);
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    if (sel_date.tm_mon == 11) {
        sel_date.tm_mon = 0;
        sel_date.tm_year++;
    } else sel_date.tm_mon++;
}
nk_layout_row_end(ctx);

/* good old week day formula (double because precision) */
{int year_n = (sel_date.tm_mon < 2) ? year-1: year;
int y = year_n % 100;
int c = year_n / 100;
int y4 = (int)((float)y / 4);
int c4 = (int)((float)c / 4);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2566](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2566) · [nuklear.h:2576](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2576) · [overview.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L590)


<a id="method-capi_e924f453a39a8dcf"></a>
## `nk_layout_row_push`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `value` | `float` | [in] \| either a window ratio or fixed width depending on @fmt in previous `nk_layout_row_begin` call |

```c
NK_API void nk_layout_row_push ( struct nk_context * , float value )
```

Specifies either window ratio or width of a single column

```c
void nk_layout_row_push(struct nk_context*, float value);
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
static nk_bool mcheck = nk_true;
nk_menubar_begin(ctx);

/* menu #1 */
nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
nk_layout_row_push(ctx, 45);
if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
{
    static size_t prog = 40;
    static int slider = 10;
    static nk_bool check = nk_true;
    nk_layout_row_dynamic(ctx, 25, 1);
    if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_push(arg1 := input_arg1; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2553](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2553) · [nuklear.h:2564](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2564) · [overview.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L45)


<a id="method-capi_d61d31e1c212e3d2"></a>
## `nk_layout_row_static`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `item_width` | `int` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_static ( struct nk_context * ctx , float height , int item_width , int cols )
```

Sets current row layout to fill @cols number of widgets in row with same @item_width horizontal size. Once called all subsequent widget calls greater than @cols will allocate a new row with same layout.

```c
void nk_layout_row_static(struct nk_context *ctx, float height, int item_width, int cols);
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
    nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
    nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
    nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

    nk_layout_row_static(ctx, 100, 200, 1);
    nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
    nk_layout_row_dynamic(ctx, 100, 1);
    nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
    nk_tree_pop(ctx);
}

if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_static(ctx := input_ctx; height := input_height; item_width := input_item_width; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2521](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2521) · [nuklear.h:2536](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2536) · [overview.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L187)


<a id="method-capi_aedf8f97e4515b68"></a>
## `nk_layout_row_template_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `row_height` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_template_begin ( struct nk_context * , float row_height )
```

# # nk_layout_row_template_begin Begins the row template declaration ```c void nk_layout_row_template_begin(struct nk_context*, float row_height); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_button_label(ctx, "button");
nk_layout_space_end(ctx);

nk_layout_row_dynamic(ctx, 30, 1);
nk_label(ctx, "Row template:", NK_TEXT_LEFT);
nk_layout_row_template_begin(ctx, 30);
nk_layout_row_template_push_dynamic(ctx);
nk_layout_row_template_push_variable(ctx, 80);
nk_layout_row_template_push_static(ctx, 80);
nk_layout_row_template_end(ctx);
nk_button_label(ctx, "button");
nk_button_label(ctx, "button");
nk_button_label(ctx, "button");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_template_begin(arg1 := input_arg1; row_height := input_row_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2593](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2593) · [nuklear.h:2605](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2605) · [overview.c:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1049)


<a id="method-capi_f38025e5bebf887d"></a>
## `nk_layout_row_template_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_template_end ( struct nk_context * )
```

# # nk_layout_row_template_end Marks the end of the row template ```c void nk_layout_row_template_end(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_label(ctx, "Row template:", NK_TEXT_LEFT);
    nk_layout_row_template_begin(ctx, 30);
    nk_layout_row_template_push_dynamic(ctx);
    nk_layout_row_template_push_variable(ctx, 80);
    nk_layout_row_template_push_static(ctx, 80);
    nk_layout_row_template_end(ctx);
    nk_button_label(ctx, "button");
    nk_button_label(ctx, "button");
    nk_button_label(ctx, "button");

    nk_tree_pop(ctx);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_template_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2649](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2649) · [nuklear.h:2660](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2660) · [overview.c:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1053)


<a id="method-capi_96d583d0b18f9b8a"></a>
## `nk_layout_row_template_push_dynamic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_template_push_dynamic ( struct nk_context * )
```

# # nk_layout_row_template_push_dynamic Adds a dynamic column that dynamically grows and can go to zero if not enough space ```c void nk_layout_row_template_push_dynamic(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_layout_space_end(ctx);

nk_layout_row_dynamic(ctx, 30, 1);
nk_label(ctx, "Row template:", NK_TEXT_LEFT);
nk_layout_row_template_begin(ctx, 30);
nk_layout_row_template_push_dynamic(ctx);
nk_layout_row_template_push_variable(ctx, 80);
nk_layout_row_template_push_static(ctx, 80);
nk_layout_row_template_end(ctx);
nk_button_label(ctx, "button");
nk_button_label(ctx, "button");
nk_button_label(ctx, "button");

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_template_push_dynamic(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2607](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2607) · [nuklear.h:2619](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2619) · [overview.c:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1050)


<a id="method-capi_5e47731525dc6e69"></a>
## `nk_layout_row_template_push_static`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `width` | `float` | [in] \| Holds the absolute pixel width value the next column must be |

```c
NK_API void nk_layout_row_template_push_static ( struct nk_context * , float width )
```

# # nk_layout_row_template_push_static Adds a static column that does not grow and will always have the same size ```c void nk_layout_row_template_push_static(struct nk_context*, float width); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_layout_row_dynamic(ctx, 30, 1);
    nk_label(ctx, "Row template:", NK_TEXT_LEFT);
    nk_layout_row_template_begin(ctx, 30);
    nk_layout_row_template_push_dynamic(ctx);
    nk_layout_row_template_push_variable(ctx, 80);
    nk_layout_row_template_push_static(ctx, 80);
    nk_layout_row_template_end(ctx);
    nk_button_label(ctx, "button");
    nk_button_label(ctx, "button");
    nk_button_label(ctx, "button");

    nk_tree_pop(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_template_push_static(arg1 := input_arg1; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2635) · [nuklear.h:2647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2647) · [overview.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1052)


<a id="method-capi_4a052d8a50d0914a"></a>
## `nk_layout_row_template_push_variable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min_width` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_row_template_push_variable ( struct nk_context * , float min_width )
```

# # nk_layout_row_template_push_variable Adds a variable column that dynamically grows but does not shrink below specified pixel width ```c void nk_layout_row_template_push_variable(struct nk_context*, float min_width); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c

nk_layout_row_dynamic(ctx, 30, 1);
nk_label(ctx, "Row template:", NK_TEXT_LEFT);
nk_layout_row_template_begin(ctx, 30);
nk_layout_row_template_push_dynamic(ctx);
nk_layout_row_template_push_variable(ctx, 80);
nk_layout_row_template_push_static(ctx, 80);
nk_layout_row_template_end(ctx);
nk_button_label(ctx, "button");
nk_button_label(ctx, "button");
nk_button_label(ctx, "button");

nk_tree_pop(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_row_template_push_variable(arg1 := input_arg1; min_width := input_min_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2621](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2621) · [nuklear.h:2633](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2633) · [overview.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1051)


<a id="method-capi_2b39f40fca9905e4"></a>
## `nk_layout_set_min_row_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `height` | `float` | [in] \| New minimum row height to be used for auto generating the row height |

```c
NK_API void nk_layout_set_min_row_height ( struct nk_context * , float height )
```

Sets the currently used minimum row height.

**Native result:** `void`.

warning: The passed height needs to include both your preferred row height
as well as padding. No internal padding is added.

```c
void nk_layout_set_min_row_height(struct nk_context*, float height);
```

**Call shape:**

```lm2
ui\nuklear\nk_layout_set_min_row_height(arg1 := input_arg1; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2452](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2452) · [nuklear.h:2464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2464)


<a id="method-capi_f3ec732a44bcf670"></a>
## `nk_layout_space_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_layout_format` | Parameter of the source C declaration. |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `widget_count` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_space_begin ( struct nk_context * , enum nk_layout_format , float height , int widget_count )
```

# # nk_layout_space_begin Begins a new layouting space that allows to specify each widgets position and size. ```c void nk_layout_space_begin(struct nk_context*, enum nk_layout_format, float height, int widget_count); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE|NK_WINDOW_CLOSABLE))
{
    /* allocate complete window space */
    canvas = nk_window_get_canvas(ctx);
    total_space = nk_window_get_content_region(ctx);
    nk_layout_space_begin(ctx, NK_STATIC, total_space.h, nodedit->node_count);
    {
        struct node *it = nodedit->begin;
        struct nk_rect size = nk_layout_space_bounds(ctx);
        struct nk_panel *node = 0;

        if (nodedit->show_grid) {
            /* display grid */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_begin(arg1 := input_arg1; arg2 := input_arg2; height := input_height; widget_count := input_widget_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2662](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2662) · [nuklear.h:2676](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2676) · [node_editor.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L168)


<a id="method-capi_e36226d25a3be3ff"></a>
## `nk_layout_space_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |

```c
NK_API struct nk_rect nk_layout_space_bounds ( const struct nk_context * ctx )
```

# # nk_layout_space_bounds Utility function to calculate total space allocated for `nk_layout_space` ```c struct nk_rect nk_layout_space_bounds(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `nk_rect` holding the total space allocated

**Upstream usage excerpt:**

```c
canvas = nk_window_get_canvas(ctx);
total_space = nk_window_get_content_region(ctx);
nk_layout_space_begin(ctx, NK_STATIC, total_space.h, nodedit->node_count);
{
    struct node *it = nodedit->begin;
    struct nk_rect size = nk_layout_space_bounds(ctx);
    struct nk_panel *node = 0;

    if (nodedit->show_grid) {
        /* display grid */
        float x, y;
        const float grid_size = 32.0f;
        const struct nk_color grid_color = nk_rgb(50, 50, 50);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_bounds(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2705](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2705) · [nuklear.h:2718](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2718) · [node_editor.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L171)


<a id="method-capi_9371993d4c5c4296"></a>
## `nk_layout_space_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_layout_space_end ( struct nk_context * )
```

# # nk_layout_space_end Marks the end of the layout space ```c void nk_layout_space_end(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
        if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
            nodedit->show_grid = !nodedit->show_grid;
        nk_contextual_end(ctx);
    }
}
nk_layout_space_end(ctx);

/* window content scrolling */
if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
    nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
    nodedit->scrolling.x += in->mouse.delta.x;
    nodedit->scrolling.y += in->mouse.delta.y;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2692) · [nuklear.h:2703](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2703) · [node_editor.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L331)


<a id="method-capi_a9695fa654c36aa6"></a>
## `nk_layout_space_push`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `bounds` | `struct nk_rect` | [in] \| Position and size in layout space local coordinates |

```c
NK_API void nk_layout_space_push ( struct nk_context * , struct nk_rect bounds )
```

# # nk_layout_space_push Pushes position and size of the next widget in own coordinate space either as pixel or ratio ```c void nk_layout_space_push(struct nk_context *ctx, struct nk_rect bounds); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
}

/* execute each node as a movable group */
while (it) {
    /* calculate scrolled node window position and size */
    nk_layout_space_push(ctx, nk_rect(it->bounds.x - nodedit->scrolling.x,
        it->bounds.y - nodedit->scrolling.y, it->bounds.w, it->bounds.h));

    /* execute node window */
    if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
    {
        /* always have last selected node on top */

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_push(arg1 := input_arg1; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2678](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2678) · [nuklear.h:2690](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2690) · [node_editor.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L188)


<a id="method-capi_6f57cc3f1aa15671"></a>
## `nk_layout_space_rect_to_local`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `bounds` | `struct nk_rect` | [in] \| Rectangle to convert from layout space into screen space |

```c
NK_API struct nk_rect nk_layout_space_rect_to_local ( const struct nk_context * ctx , struct nk_rect bounds )
```

# # nk_layout_space_rect_to_local Converts rectangle from layout space into screen space ```c struct nk_rect nk_layout_space_rect_to_local(struct nk_context*, struct nk_rect); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** transformed `nk_rect` in layout space coordinates

**Upstream usage excerpt:**

```c
}
{
    /* node connector and linking */
    float space;
    struct nk_rect bounds;
    bounds = nk_layout_space_rect_to_local(ctx, node->bounds);
    bounds.x += nodedit->scrolling.x;
    bounds.y += nodedit->scrolling.y;
    it->bounds = bounds;

    /* output connector */
    space = node->bounds.h / (float)((it->output_count) + 1);
    for (n = 0; n < it->output_count; ++n) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_rect_to_local(ctx := input_ctx; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2768](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2768) · [nuklear.h:2782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2782) · [node_editor.c:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L219)


<a id="method-capi_d925e97217e6fa61"></a>
## `nk_layout_space_rect_to_screen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `bounds` | `struct nk_rect` | [in] \| Rectangle to convert from layout space into screen space |

```c
NK_API struct nk_rect nk_layout_space_rect_to_screen ( const struct nk_context * ctx , struct nk_rect bounds )
```

# # nk_layout_space_rect_to_screen Converts rectangle from screen space into layout space ```c struct nk_rect nk_layout_space_rect_to_screen(struct nk_context*, struct nk_rect); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** transformed `nk_rect` in screen space coordinates

**Upstream usage excerpt:**

```c
/* always have last selected node on top */

node = nk_window_get_panel(ctx);
if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
    (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
    nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
    nodedit->end != it)
{
    updated = it;
}

/* ================= NODE CONTENT =====================*/
nk_layout_row_dynamic(ctx, 25, 1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_rect_to_screen(ctx := input_ctx; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2752) · [nuklear.h:2766](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2766) · [node_editor.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L199)


<a id="method-capi_337d25efc26bb5b1"></a>
## `nk_layout_space_to_local`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `vec` | `struct nk_vec2` | [in] \| Position to convert from screen space into layout coordinate space |

```c
NK_API struct nk_vec2 nk_layout_space_to_local ( const struct nk_context * ctx , struct nk_vec2 vec )
```

# # nk_layout_space_to_local Converts vector from layout space into screen space ```c struct nk_vec2 nk_layout_space_to_local(struct nk_context*, struct nk_vec2); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** transformed `nk_vec2` in layout space coordinates

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_to_local(ctx := input_ctx; vec := input_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2736](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2736) · [nuklear.h:2750](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2750)


<a id="method-capi_c5538d4193524ca5"></a>
## `nk_layout_space_to_screen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `vec` | `struct nk_vec2` | [in] \| Position to convert from layout space into screen coordinate space |

```c
NK_API struct nk_vec2 nk_layout_space_to_screen ( const struct nk_context * ctx , struct nk_vec2 vec )
```

# # nk_layout_space_to_screen Converts vector from nk_layout_space coordinate space into screen space ```c struct nk_vec2 nk_layout_space_to_screen(struct nk_context*, struct nk_vec2); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** transformed `nk_vec2` in screen space coordinates

**Upstream usage excerpt:**

```c
struct node_link *link = &nodedit->links[n];
struct node *ni = node_editor_find(nodedit, link->input_id);
struct node *no = node_editor_find(nodedit, link->output_id);
float spacei = node->bounds.h / (float)((ni->output_count) + 1);
float spaceo = node->bounds.h / (float)((no->input_count) + 1);
struct nk_vec2 l0 = nk_layout_space_to_screen(ctx,
    nk_vec2(ni->bounds.x + ni->bounds.w, 3.0f + ni->bounds.y + spacei * (float)(link->input_slot+1)));
struct nk_vec2 l1 = nk_layout_space_to_screen(ctx,
    nk_vec2(no->bounds.x, 3.0f + no->bounds.y + spaceo * (float)(link->output_slot+1)));

l0.x -= nodedit->scrolling.x;
l0.y -= nodedit->scrolling.y;
l1.x -= nodedit->scrolling.x;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_layout_space_to_screen(ctx := input_ctx; vec := input_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2720](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2720) · [nuklear.h:2734](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2734) · [node_editor.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L285)


<a id="method-capi_b92f234577a874cc"></a>
## `nk_layout_widget_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |

```c
NK_API struct nk_rect nk_layout_widget_bounds ( const struct nk_context * ctx )
```

Returns the width of the next row allocate by one of the layouting functions

```c
struct nk_rect nk_layout_widget_bounds(struct nk_context*);
```

**Result:** `nk_rect` with both position and size of the next row

**Call shape:**

```lm2
ui\nuklear\nk_layout_widget_bounds(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2476](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2476) · [nuklear.h:2488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2488)


<a id="method-capi_568dfb5b2c633ded"></a>
## `nk_link_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_label ( struct nk_context * , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
}

if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
{
    nk_layout_row_dynamic(ctx, 20, 1);
    if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
        fprintf(stdout, "Link pressed!\n");
    if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
        fprintf(stdout, "Hover-underline link pressed!\n");
    if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
        fprintf(stdout, "No-underline link pressed!\n");
    if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
        fprintf(stdout, "Colored link pressed!\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_link_label(arg1 := input_arg1; title := input_title; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3389](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3389) · [overview.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L197)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ec7098709a3eb58"></a>
## `nk_link_label_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_label_colored ( struct nk_context * , const char * title , nk_flags align , struct nk_color )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    fprintf(stdout, "Link pressed!\n");
if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
    fprintf(stdout, "Hover-underline link pressed!\n");
if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
    fprintf(stdout, "No-underline link pressed!\n");
if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
    fprintf(stdout, "Colored link pressed!\n");

nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);

nk_widget_disable_begin(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_link_label_colored(arg1 := input_arg1; title := input_title; align := input_align; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3399](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3399) · [overview.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5764aa74f3f74a67"></a>
## `nk_link_label_hover_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_label_hover_underline ( struct nk_context * , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
{
    nk_layout_row_dynamic(ctx, 20, 1);
    if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
        fprintf(stdout, "Link pressed!\n");
    if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
        fprintf(stdout, "Hover-underline link pressed!\n");
    if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
        fprintf(stdout, "No-underline link pressed!\n");
    if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
        fprintf(stdout, "Colored link pressed!\n");

    nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_link_label_hover_underline(arg1 := input_arg1; title := input_title; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3395](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3395) · [overview.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L199)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1db771203565e44"></a>
## `nk_link_label_no_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_label_no_underline ( struct nk_context * , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_layout_row_dynamic(ctx, 20, 1);
if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
    fprintf(stdout, "Link pressed!\n");
if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
    fprintf(stdout, "Hover-underline link pressed!\n");
if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
    fprintf(stdout, "No-underline link pressed!\n");
if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
    fprintf(stdout, "Colored link pressed!\n");

nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_link_label_no_underline(arg1 := input_arg1; title := input_title; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3397](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3397) · [overview.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L201)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe74c865ea6def95"></a>
## `nk_link_label_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_link *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_label_styled ( struct nk_context * , const struct nk_style_link * , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_label_styled(arg1 := input_arg1; arg2 := input_arg2; title := input_title; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3391](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3391)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f7e58ba110b7285"></a>
## `nk_link_label_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg4` | `enum nk_link_underline` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_label_underline ( struct nk_context * , const char * title , nk_flags align , enum nk_link_underline )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_label_underline(arg1 := input_arg1; title := input_title; align := input_align; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3393](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3393)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94c50a73d82209bf"></a>
## `nk_link_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_text ( struct nk_context * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_text(arg1 := input_arg1; title := input_title; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3388](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3388)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5344749a54a2ff5e"></a>
## `nk_link_text_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_text_colored ( struct nk_context * , const char * title , int len , nk_flags align , struct nk_color )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_text_colored(arg1 := input_arg1; title := input_title; len := input_len; align := input_align; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3398](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3398)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1534efba5304cc11"></a>
## `nk_link_text_hover_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_text_hover_underline ( struct nk_context * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_text_hover_underline(arg1 := input_arg1; title := input_title; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3394](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3394)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c1a3190459d4c0a"></a>
## `nk_link_text_no_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_text_no_underline ( struct nk_context * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_text_no_underline(arg1 := input_arg1; title := input_title; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3396](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3396)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1be9400aaee9ee4c"></a>
## `nk_link_text_styled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_style_link *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_text_styled ( struct nk_context * , const struct nk_style_link * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_text_styled(arg1 := input_arg1; arg2 := input_arg2; title := input_title; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3390](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3390)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ae17296c103b0dc"></a>
## `nk_link_text_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg5` | `enum nk_link_underline` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_link_text_underline ( struct nk_context * , const char * title , int len , nk_flags align , enum nk_link_underline )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_link_text_underline(arg1 := input_arg1; title := input_title; len := input_len; align := input_align; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3392](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3392)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8351092d0cc2791f"></a>
## `nk_list_view_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `out` | `struct nk_list_view *` | Parameter of the source C declaration. |
| `id` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `nk_flags` | Parameter of the source C declaration. |
| `row_height` | `int` | Parameter of the source C declaration. |
| `row_count` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_list_view_begin ( struct nk_context * , struct nk_list_view * out , const char * id , nk_flags , int row_height , int row_count )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_list_view_begin(arg1 := input_arg1; out := input_out; id := input_id; arg4 := input_arg4; row_height := input_row_height; row_count := input_row_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3302](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a59149d7f1a8fbd"></a>
## `nk_list_view_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_list_view *` | Parameter of the source C declaration. |

```c
NK_API void nk_list_view_end ( struct nk_list_view * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_list_view_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3303](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28eecd3368adbfe7"></a>
## `nk_menu_begin_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_image` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_image ( struct nk_context * , const char * , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_image(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3862)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87e2c9e27229c15e"></a>
## `nk_menu_begin_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg4` | `struct nk_image` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_image_label ( struct nk_context * , const char * , nk_flags align , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_image_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align; arg4 := input_arg4; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3864](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3864)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_939c584234419add"></a>
## `nk_menu_begin_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg5` | `struct nk_image` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_image_text ( struct nk_context * , const char * , int , nk_flags align , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_image_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; arg5 := input_arg5; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3863](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3863)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5bf541e7b95f252"></a>
## `nk_menu_begin_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_label ( struct nk_context * , const char * , nk_flags align , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_menubar_begin(ctx);

/* menu #1 */
nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
nk_layout_row_push(ctx, 45);
if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
{
    static size_t prog = 40;
    static int slider = 10;
    static nk_bool check = nk_true;
    nk_layout_row_dynamic(ctx, 25, 1);
    if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
        show_menu = nk_false;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3861](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3861) · [overview.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1cd4507be05780e6"></a>
## `nk_menu_begin_symbol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_symbol ( struct nk_context * , const char * , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_symbol(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3865](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3865)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_366f9f7bcf3ae631"></a>
## `nk_menu_begin_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg4` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_symbol_label ( struct nk_context * , const char * , nk_flags align , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_symbol_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align; arg4 := input_arg4; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3867](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3867)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d675b963e750088"></a>
## `nk_menu_begin_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `arg5` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_symbol_text ( struct nk_context * , const char * , int , nk_flags align , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; arg5 := input_arg5; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3866](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3866)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c15071c9433d579c"></a>
## `nk_menu_begin_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `title_len` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_begin_text ( struct nk_context * , const char * title , int title_len , nk_flags align , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_begin_text(arg1 := input_arg1; title := input_title; title_len := input_title_len; align := input_align; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3860)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3df82973286b0ac0"></a>
## `nk_menu_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_menu_close ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_close(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3874)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3009e3ae6440a38c"></a>
## `nk_menu_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_menu_end ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
        show_app_about = nk_true;
    nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
    nk_slider_int(ctx, 0, &slider, 16, 1);
    nk_checkbox_label(ctx, "check", &check);
    nk_menu_end(ctx);
}
/* menu #2 */
nk_layout_row_push(ctx, 60);
if (nk_menu_begin_label(ctx, "ADVANCED", NK_TEXT_LEFT, nk_vec2(200, 600)))
{
    enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
    static enum menu_state menu_state = MENU_NONE;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_menu_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3875](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3875) · [overview.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f96446b2f3315ba3"></a>
## `nk_menu_item_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_item_image_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3870](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3870)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44dc2e0f494c05e5"></a>
## `nk_menu_item_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_item_image_text ( struct nk_context * , struct nk_image , const char * , int len , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_item_image_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; len := input_len; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3871)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47d4f413bbbf5faa"></a>
## `nk_menu_item_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_item_label ( struct nk_context * , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
{
    static size_t prog = 40;
    static int slider = 10;
    static nk_bool check = nk_true;
    nk_layout_row_dynamic(ctx, 25, 1);
    if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
        show_menu = nk_false;
    if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
        show_app_about = nk_true;
    nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
    nk_slider_int(ctx, 0, &slider, 16, 1);
    nk_checkbox_label(ctx, "check", &check);
    nk_menu_end(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_menu_item_label(arg1 := input_arg1; arg2 := input_arg2; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3869) · [overview.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d077bcb64a9a864"></a>
## `nk_menu_item_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_item_symbol_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3873](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3873)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3307bd533382ecbf"></a>
## `nk_menu_item_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_item_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3872](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3872)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57450877b75547a0"></a>
## `nk_menu_item_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_menu_item_text ( struct nk_context * , const char * , int , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_menu_item_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3868](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3868)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3baf14e597a549af"></a>
## `nk_menubar_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_menubar_begin ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
/* menubar */
enum menu_states {MENU_DEFAULT, MENU_WINDOWS};
static nk_size mprog = 60;
static int mslider = 10;
static nk_bool mcheck = nk_true;
nk_menubar_begin(ctx);

/* menu #1 */
nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
nk_layout_row_push(ctx, 45);
if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
{
    static size_t prog = 40;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_menubar_begin(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3858](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3858) · [overview.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b6f6c2b1ebb6941"></a>
## `nk_menubar_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_menubar_end ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    /* menu widgets */
    nk_layout_row_push(ctx, 70);
    nk_progress(ctx, &mprog, 100, NK_MODIFIABLE);
    nk_slider_int(ctx, 0, &mslider, 16, 1);
    nk_checkbox_label(ctx, "check", &mcheck);
    nk_menubar_end(ctx);
}

if (show_app_about)
{
    /* about popup */
    static struct nk_rect s = {20, 100, 300, 190};
    if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_menubar_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3859](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3859) · [overview.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ab616455116cd9c1"></a>
## `nk_murmur_hash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `key` | `const void *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `seed` | `nk_hash` | Parameter of the source C declaration. |

```c
NK_API nk_hash nk_murmur_hash ( const void * key , int len , nk_hash seed )
```

**Native result:** `nk_hash`.

**Call shape:**

```lm2
ui\nuklear\nk_murmur_hash(key := input_key; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4047](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8cdbdba79b0aa8e2"></a>
## `nk_nine_slice_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | Parameter of the source C declaration. |
| `l` | `nk_ushort` | Parameter of the source C declaration. |
| `t` | `nk_ushort` | Parameter of the source C declaration. |
| `r` | `nk_ushort` | Parameter of the source C declaration. |
| `b` | `nk_ushort` | Parameter of the source C declaration. |

```c
NK_API struct nk_nine_slice nk_nine_slice_handle ( nk_handle , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape:**

```lm2
ui\nuklear\nk_nine_slice_handle(arg1 := input_arg1; l := input_l; t := input_t; r := input_r; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4035](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4035)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_25e238c1d0646e3f"></a>
## `nk_nine_slice_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |
| `l` | `nk_ushort` | Parameter of the source C declaration. |
| `t` | `nk_ushort` | Parameter of the source C declaration. |
| `r` | `nk_ushort` | Parameter of the source C declaration. |
| `b` | `nk_ushort` | Parameter of the source C declaration. |

```c
NK_API struct nk_nine_slice nk_nine_slice_id ( int , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape:**

```lm2
ui\nuklear\nk_nine_slice_id(arg1 := input_arg1; l := input_l; t := input_t; r := input_r; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4037](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4037)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1ccab77340b6ed6"></a>
## `nk_nine_slice_is_sub9slice`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `const struct nk_nine_slice *` | Parameter of the source C declaration. |

```c
NK_API int nk_nine_slice_is_sub9slice ( const struct nk_nine_slice * img )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_nine_slice_is_sub9slice(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4038)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2a6492509f7c39a"></a>
## `nk_nine_slice_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |
| `l` | `nk_ushort` | Parameter of the source C declaration. |
| `t` | `nk_ushort` | Parameter of the source C declaration. |
| `r` | `nk_ushort` | Parameter of the source C declaration. |
| `b` | `nk_ushort` | Parameter of the source C declaration. |

```c
NK_API struct nk_nine_slice nk_nine_slice_ptr ( void * , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape:**

```lm2
ui\nuklear\nk_nine_slice_ptr(arg1 := input_arg1; l := input_l; t := input_t; r := input_r; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4036](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4036)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd3a8455263e0a03"></a>
## `nk_option_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_option_label ( struct nk_context * , const char * , nk_bool active )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_checkbox_label_align(ctx, "CheckCenter TextRight", &checkbox_centered_text_right, NK_WIDGET_ALIGN_CENTERED | NK_WIDGET_ALIGN_MIDDLE, NK_TEXT_RIGHT);
nk_checkbox_label_align(ctx, "CheckRight TextRight", &checkbox_right_text_right, NK_WIDGET_LEFT, NK_TEXT_RIGHT);
nk_checkbox_label_align(ctx, "CheckRight TextLeft", &checkbox_right_text_left, NK_WIDGET_RIGHT, NK_TEXT_LEFT);

nk_layout_row_static(ctx, 30, 80, 3);
option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;

nk_layout_row_static(ctx, 30, 80, 3);
option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_option_label(arg1 := input_arg1; arg2 := input_arg2; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3450](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3450) · [overview.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_131e5afb640fe035"></a>
## `nk_option_label_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_option_label_align ( struct nk_context * ctx , const char * label , nk_bool active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;

nk_layout_row_static(ctx, 30, 80, 3);
option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
nk_slider_int(ctx, 0, &int_slider, 10, 1);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_option_label_align(ctx := input_ctx; label := input_label; active := input_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3451](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3451) · [overview.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6664d30f4a28e96e"></a>
## `nk_option_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_option_text ( struct nk_context * , const char * , int , nk_bool active )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_option_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3452](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3452)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ddaa50ab77d856a"></a>
## `nk_option_text_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `is_active` | `nk_bool` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_option_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool is_active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_option_text_align(ctx := input_ctx; text := input_text; len := input_len; is_active := input_is_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3453](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3453)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_484044f824c0bad6"></a>
## `nk_plot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_chart_type` | Parameter of the source C declaration. |
| `values` | `const float *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `offset` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_plot ( struct nk_context * , enum nk_chart_type , const float * values , int count , int offset )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_plot(arg1 := input_arg1; arg2 := input_arg2; values := input_values; count := input_count; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3773)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40482db08a3d1a60"></a>
## `nk_plot_function`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_chart_type` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |
| `value_getter` | `float ( * ) ( void * user , int index )` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `offset` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_plot_function ( struct nk_context * , enum nk_chart_type , void * userdata , float ( * value_getter ) ( void * user , int index ) , int count , int offset )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_plot_function(arg1 := input_arg1; arg2 := input_arg2; userdata := input_userdata; value_getter := input_value_getter; count := input_count; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3774](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3774)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb19a20e33be4fe6"></a>
## `nk_popup_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_popup_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `nk_flags` | Parameter of the source C declaration. |
| `bounds` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_popup_begin ( struct nk_context * , enum nk_popup_type , const char * , nk_flags , struct nk_rect bounds )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

if (show_app_about)
{
    /* about popup */
    static struct nk_rect s = {20, 100, 300, 190};
    if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
    {
        nk_layout_row_dynamic(ctx, 20, 1);
        nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
        nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
        nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
        nk_popup_end(ctx);
    } else show_app_about = nk_false;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_popup_begin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3780](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780) · [overview.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f25c3740b48aa74f"></a>
## `nk_popup_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_popup_close ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_layout_row_dynamic(ctx, 25, 1);
    nk_label(ctx, "A terrible error as occurred", NK_TEXT_LEFT);
    nk_layout_row_dynamic(ctx, 25, 2);
    if (nk_button_label(ctx, "OK")) {
        popup_active = 0;
        nk_popup_close(ctx);
    }
    if (nk_button_label(ctx, "Cancel")) {
        popup_active = 0;
        nk_popup_close(ctx);
    }
    nk_popup_end(ctx);
} else popup_active = nk_false;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_popup_close(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3781](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781) · [overview.c:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L867)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac5885985bc8ee3e"></a>
## `nk_popup_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_popup_end ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            {
                nk_layout_row_dynamic(ctx, 20, 1);
                nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
                nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
                nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
                nk_popup_end(ctx);
            } else show_app_about = nk_false;
        }

#ifdef INCLUDE_STYLE
        /* style selector */
        nk_layout_row_dynamic(ctx, 0, 2);
        {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_popup_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782) · [overview.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7b46ecc70909937"></a>
## `nk_popup_get_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `offset_x` | `nk_uint *` | Parameter of the source C declaration. |
| `offset_y` | `nk_uint *` | Parameter of the source C declaration. |

```c
NK_API void nk_popup_get_scroll ( const struct nk_context * , nk_uint * offset_x , nk_uint * offset_y )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_popup_get_scroll(arg1 := input_arg1; offset_x := input_offset_x; offset_y := input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3783](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3783)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a89a06565b455d3"></a>
## `nk_popup_set_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `offset_x` | `nk_uint` | Parameter of the source C declaration. |
| `offset_y` | `nk_uint` | Parameter of the source C declaration. |

```c
NK_API void nk_popup_set_scroll ( struct nk_context * , nk_uint offset_x , nk_uint offset_y )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_popup_set_scroll(arg1 := input_arg1; offset_x := input_offset_x; offset_y := input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3784](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3784)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba299f9dd1b55b4a"></a>
## `nk_prog`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `cur` | `nk_size` | Parameter of the source C declaration. |
| `max` | `nk_size` | Parameter of the source C declaration. |
| `modifyable` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_size nk_prog ( struct nk_context * , nk_size cur , nk_size max , nk_bool modifyable )
```

**Native result:** `nk_size`.

**Call shape:**

```lm2
ui\nuklear\nk_prog(arg1 := input_arg1; cur := input_cur; max := input_max; modifyable := input_modifyable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3497](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3f157ba6e1ee000"></a>
## `nk_progress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `cur` | `nk_size *` | Parameter of the source C declaration. |
| `max` | `nk_size` | Parameter of the source C declaration. |
| `modifyable` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_progress ( struct nk_context * , nk_size * cur , nk_size max , nk_bool modifyable )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    nk_layout_row_dynamic(ctx, 25, 1);
    if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
        show_menu = nk_false;
    if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
        show_app_about = nk_true;
    nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
    nk_slider_int(ctx, 0, &slider, 16, 1);
    nk_checkbox_label(ctx, "check", &check);
    nk_menu_end(ctx);
}
/* menu #2 */
nk_layout_row_push(ctx, 60);
if (nk_menu_begin_label(ctx, "ADVANCED", NK_TEXT_LEFT, nk_vec2(200, 600)))
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_progress(arg1 := input_arg1; cur := input_cur; max := input_max; modifyable := input_modifyable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3496](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3496) · [overview.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ba32387f8b34bce"></a>
## `nk_property_double`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | [in] \| String used both as a label as well as a unique identifier |
| `min` | `double` | [in] \| Minimum value not allowed to be underflown |
| `val` | `double *` | [in] \| Double pointer to be modified |
| `max` | `double` | [in] \| Maximum value not allowed to be overflown |
| `step` | `double` | [in] \| Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] \| Value per pixel added or subtracted on dragging |

```c
NK_API nk_bool nk_property_double ( struct nk_context * , const char * name , double min , double * val , double max , double step , float inc_per_pixel )
```

# # nk_property_double Double property directly modifying a passed in value

**Result:** `true(1)` if the value changed

warning: To generate a unique property ID using the same label make sure to insert
a `#` at the beginning. It will not be shown but guarantees correct behavior.

```c
nk_bool nk_property_double(struct nk_context *ctx, const char *name, double min, double *val, double max, double step, double inc_per_pixel);
```

Parameter           | Description
--------------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_property_double(arg1 := input_arg1; name := input_name; min := input_min; val := input_val; max := input_max; step := input_step; inc_per_pixel := input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3630](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3630) · [nuklear.h:3652](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3652)


<a id="method-capi_388c0dbb79f3c57b"></a>
## `nk_property_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | [in] \| String used both as a label as well as a unique identifier |
| `min` | `float` | [in] \| Minimum value not allowed to be underflown |
| `val` | `float *` | [in] \| Float pointer to be modified |
| `max` | `float` | [in] \| Maximum value not allowed to be overflown |
| `step` | `float` | [in] \| Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] \| Value per pixel added or subtracted on dragging |

```c
NK_API nk_bool nk_property_float ( struct nk_context * , const char * name , float min , float * val , float max , float step , float inc_per_pixel )
```

# # nk_property_float Float property directly modifying a passed in value

**Result:** `true(1)` if the value changed

warning: To generate a unique property ID using the same label make sure to insert
a `#` at the beginning. It will not be shown but guarantees correct behavior.

```c
nk_bool nk_property_float(struct nk_context *ctx, const char *name, float min, float *val, float max, float step, float inc_per_pixel);
```

Parameter           | Description
--------------------|-----------------------------------------------------------

**Upstream usage excerpt:**

```c
nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
nk_label(ctx, "Property float:", NK_TEXT_LEFT);
nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
nk_label(ctx, "Property int:", NK_TEXT_LEFT);
nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
nk_property_int(ctx, "Neg:", -10, &property_neg, 10, 1, 1);

nk_layout_row_dynamic(ctx, 25, 1);
nk_label(ctx, "Range:", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_property_float(arg1 := input_arg1; name := input_name; min := input_min; val := input_val; max := input_max; step := input_step; inc_per_pixel := input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3606](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3606) · [nuklear.h:3628](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3628) · [overview.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L312)


<a id="method-capi_ab3d76a2782a8fc3"></a>
## `nk_property_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | [in] \| String used both as a label as well as a unique identifier |
| `min` | `int` | [in] \| Minimum value not allowed to be underflown |
| `val` | `int *` | [in] \| Integer pointer to be modified |
| `max` | `int` | [in] \| Maximum value not allowed to be overflown |
| `step` | `int` | [in] \| Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] \| Value per pixel added or subtracted on dragging |

```c
NK_API nk_bool nk_property_int ( struct nk_context * , const char * name , int min , int * val , int max , int step , float inc_per_pixel )
```

Properties Properties are the main value modification widgets in Nuklear. Changing a value can be achieved by dragging, adding/removing incremental steps on button click or by directly typing a number.

# Usage
Each property requires a unique name for identification that is also used for
displaying a label. If you want to use the same name multiple times make sure
add a '#' before your name. The '#' will not be shown but will generate a
unique ID. Each property also takes in a minimum and maximum value. If you want
to make use of the complete number range of a type just use the provided
type limits from `limits.h`. For example `INT_MIN` and `INT_MAX` for
`nk_property_int` and `nk_propertyi`. In additional each property takes in
a increment value that will be added or subtracted if either the increment
decrement button is clicked. Finally there is a value for increment per pixel
dragged that is added or subtracted from the value.

```c
int value = 0;
struct nk_context ctx;
nk_init_xxx(&ctx, ...);
while (1) {
// Input
Event evt;
nk_input_begin(&ctx);
while (GetEvent(&evt)) {
if (evt.type == MOUSE_MOVE)
nk_input_motion(&ctx, evt.motion.x, evt.motion.y);
else if (evt.type == [...]) {
nk_input_xxx(...);
}
}
nk_input_end(&ctx);
//
// Window
if (nk_begin_xxx(...) {
// Property
nk_layout_row_dynamic(...);
nk_property_int(ctx, "ID", INT_MIN, &value, INT_MAX, 1, 1);
}
nk_end(ctx);
//
// Draw
const struct nk_command *cmd = 0;
nk_foreach(cmd, &ctx) {
switch (cmd->type) {
case NK_COMMAND_LINE:
your_draw_line_function(...)
break;
case NK_COMMAND_RECT
your_draw_rect_function(...)
break;
case ...:
// [...]
}
nk_clear(&ctx);
}
nk_free(&ctx);
```

# Reference
Function            | Description
--------------------|-------------------------------------------
nk_property_int     | Integer property directly modifying a passed in value
nk_property_float   | Float property directly modifying a passed in value
nk_property_double  | Double property directly modifying a passed in value
nk_propertyi        | Integer property returning the modified int value
nk_propertyf        | Float property returning the modified float value
nk_propertyd        | Double property returning the modified double value

# # nk_property_int
Integer property directly modifying a passed in value

**Result:** `true(1)` if the value changed

warning: To generate a unique property ID using the same label make sure to insert
a `#` at the beginning. It will not be shown but guarantees correct behavior.

```c
nk_bool nk_property_int(struct nk_context *ctx, const char *name, int min, int *val, int max, int step, float inc_per_pixel);
```

Parameter           | Description
--------------------|-----------------------------------------------------------

**Upstream usage excerpt:**

```c

nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
nk_label(ctx, "Property float:", NK_TEXT_LEFT);
nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
nk_label(ctx, "Property int:", NK_TEXT_LEFT);
nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
nk_property_int(ctx, "Neg:", -10, &property_neg, 10, 1, 1);

nk_layout_row_dynamic(ctx, 25, 1);
nk_label(ctx, "Range:", NK_TEXT_LEFT);
nk_layout_row_dynamic(ctx, 25, 3);
nk_property_float(ctx, "#min:", 0, &range_float_min, range_float_max, 1.0f, 0.2f);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_property_int(arg1 := input_arg1; name := input_name; min := input_min; val := input_val; max := input_max; step := input_step; inc_per_pixel := input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3511](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3511) · [nuklear.h:3604](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3604) · [overview.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L314)


<a id="method-capi_55bed1b9610e37be"></a>
## `nk_propertyd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | [in] String used both as a label as well as a unique identifier |
| `min` | `double` | [in] Minimum value not allowed to be underflown |
| `val` | `double` | [in] Current double value to be modified and returned |
| `max` | `double` | [in] Maximum value not allowed to be overflown |
| `step` | `double` | [in] Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] Value per pixel added or subtracted on dragging |

```c
NK_API double nk_propertyd ( struct nk_context * , const char * name , double min , double val , double max , double step , float inc_per_pixel )
```

# # nk_propertyd Float property modifying a passed in value and returning the new value

**Result:** the new modified double value

warning: To generate a unique property ID using the same label make sure to insert
a `#` at the beginning. It will not be shown but guarantees correct behavior.

```c
float nk_propertyd(struct nk_context *ctx, const char *name, double min, double val, double max, double step, double inc_per_pixel);
```

**Call shape:**

```lm2
ui\nuklear\nk_propertyd(arg1 := input_arg1; name := input_name; min := input_min; val := input_val; max := input_max; step := input_step; inc_per_pixel := input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3698](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3698) · [nuklear.h:3718](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3718)


<a id="method-capi_659ec75029032d58"></a>
## `nk_propertyf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | [in] String used both as a label as well as a unique identifier |
| `min` | `float` | [in] Minimum value not allowed to be underflown |
| `val` | `float` | [in] Current float value to be modified and returned |
| `max` | `float` | [in] Maximum value not allowed to be overflown |
| `step` | `float` | [in] Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] Value per pixel added or subtracted on dragging |

```c
NK_API float nk_propertyf ( struct nk_context * , const char * name , float min , float val , float max , float step , float inc_per_pixel )
```

# # nk_propertyf Float property modifying a passed in value and returning the new value

**Result:** the new modified float value

warning: To generate a unique property ID using the same label make sure to insert
a `#` at the beginning. It will not be shown but guarantees correct behavior.

```c
float nk_propertyf(struct nk_context *ctx, const char *name, float min, float val, float max, float step, float inc_per_pixel);
```

**Upstream usage excerpt:**

```c
col_mode = nk_option_label(ctx, "RGB", col_mode == COL_RGB) ? COL_RGB : col_mode;
col_mode = nk_option_label(ctx, "HSV", col_mode == COL_HSV) ? COL_HSV : col_mode;

nk_layout_row_dynamic(ctx, 25, 1);
if (col_mode == COL_RGB) {
    combo_color2.r = nk_propertyf(ctx, "#R:", 0, combo_color2.r, 1.0f, 0.01f,0.005f);
    combo_color2.g = nk_propertyf(ctx, "#G:", 0, combo_color2.g, 1.0f, 0.01f,0.005f);
    combo_color2.b = nk_propertyf(ctx, "#B:", 0, combo_color2.b, 1.0f, 0.01f,0.005f);
    combo_color2.a = nk_propertyf(ctx, "#A:", 0, combo_color2.a, 1.0f, 0.01f,0.005f);
} else {
    float hsva[4];
    nk_colorf_hsva_fv(hsva, combo_color2);
    hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_propertyf(arg1 := input_arg1; name := input_name; min := input_min; val := input_val; max := input_max; step := input_step; inc_per_pixel := input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3676](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3676) · [nuklear.h:3696](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3696) · [overview.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L461)


<a id="method-capi_82aec9f2ce36c76b"></a>
## `nk_propertyi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `name` | `const char *` | [in] String used both as a label as well as a unique identifier |
| `min` | `int` | [in] Minimum value not allowed to be underflown |
| `val` | `int` | [in] Current integer value to be modified and returned |
| `max` | `int` | [in] Maximum value not allowed to be overflown |
| `step` | `int` | [in] Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] Value per pixel added or subtracted on dragging |

```c
NK_API int nk_propertyi ( struct nk_context * , const char * name , int min , int val , int max , int step , float inc_per_pixel )
```

# # nk_propertyi Integer property modifying a passed in value and returning the new value

**Result:** the new modified integer value

warning: To generate a unique property ID using the same label make sure to insert
a `#` at the beginning. It will not be shown but guarantees correct behavior.

```c
int nk_propertyi(struct nk_context *ctx, const char *name, int min, int val, int max, int step, float inc_per_pixel);
```

**Upstream usage excerpt:**

```c
    }

    /* ================= NODE CONTENT =====================*/
    nk_layout_row_dynamic(ctx, 25, 1);
    nk_button_color(ctx, it->color);
    it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
    it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
    it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
    it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
    /* ====================================================*/
    nk_group_end(ctx);
}
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_propertyi(arg1 := input_arg1; name := input_name; min := input_min; val := input_val; max := input_max; step := input_step; inc_per_pixel := input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3654) · [nuklear.h:3674](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3674) · [node_editor.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L208)


<a id="method-capi_0c98889bf49eb63f"></a>
## `nk_push_custom`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `arg3` | `nk_command_custom_callback` | Parameter of the source C declaration. |
| `usr` | `nk_handle` | Parameter of the source C declaration. |

```c
NK_API void nk_push_custom ( struct nk_command_buffer * , struct nk_rect , nk_command_custom_callback , nk_handle usr )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_push_custom(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; usr := input_usr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4919](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4919)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f052dc2bc48cc29e"></a>
## `nk_push_scissor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API void nk_push_scissor ( struct nk_command_buffer * , struct nk_rect )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_push_scissor(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4918)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24dc51396ac1ec6f"></a>
## `nk_radio_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_radio_label ( struct nk_context * , const char * , nk_bool * active )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_radio_label(arg1 := input_arg1; arg2 := input_arg2; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3446](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3446)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e56820687cfa7b30"></a>
## `nk_radio_label_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_radio_label_align ( struct nk_context * ctx , const char * label , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_radio_label_align(ctx := input_ctx; label := input_label; active := input_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3447](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3447)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fbbdaafed5aafc4"></a>
## `nk_radio_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_radio_text ( struct nk_context * , const char * , int , nk_bool * active )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_radio_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; active := input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3448](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3448)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e80fe78526c0410"></a>
## `nk_radio_text_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `active` | `nk_bool *` | Parameter of the source C declaration. |
| `widget_alignment` | `nk_flags` | Parameter of the source C declaration. |
| `text_alignment` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_radio_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_radio_text_align(ctx := input_ctx; text := input_text; len := input_len; active := input_active; widget_alignment := input_widget_alignment; text_alignment := input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3449](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3449)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f687397fc6da765"></a>
## `nk_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `w` | `float` | Parameter of the source C declaration. |
| `h` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_rect nk_rect ( float x , float y , float w , float h )
```

**Native result:** `struct nk_rect`.

**Upstream usage excerpt:**

```c
/* nuklear - v1.00 - public domain */
static void
calculator(struct nk_context *ctx)
{
    if (nk_begin(ctx, "Calculator", nk_rect(10, 10, 180, 250),
        NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE))
    {
        static int set = 0, prev = 0, op = 0;
        static const char numbers[] = "789456123";
        static const char ops[] = "+-*/";
        static double a = 0, b = 0;
        static double *current = &a;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_rect(x := input_x; y := input_y; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4056](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4056) · [calculator.c:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L5)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f965509a36425859"></a>
## `nk_rect_pos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_rect_pos ( struct nk_rect )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_rect_pos(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4061](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4061)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95bf46e65626fbac"></a>
## `nk_rect_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_rect_size ( struct nk_rect )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_rect_size(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4062](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4062)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6b5b004204bd5a1"></a>
## `nk_recta`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pos` | `struct nk_vec2` | Parameter of the source C declaration. |
| `size` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API struct nk_rect nk_recta ( struct nk_vec2 pos , struct nk_vec2 size )
```

**Native result:** `struct nk_rect`.

**Call shape:**

```lm2
ui\nuklear\nk_recta(pos := input_pos; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4058](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4058)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_748af6d966dd51c9"></a>
## `nk_recti`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_rect nk_recti ( int x , int y , int w , int h )
```

**Native result:** `struct nk_rect`.

**Call shape:**

```lm2
ui\nuklear\nk_recti(x := input_x; y := input_y; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4057](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4057)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1dc61381afc91398"></a>
## `nk_rectiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xywh` | `const int *` | Parameter of the source C declaration. |

```c
NK_API struct nk_rect nk_rectiv ( const int * xywh )
```

**Native result:** `struct nk_rect`.

**Call shape:**

```lm2
ui\nuklear\nk_rectiv(xywh := input_xywh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4060](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4060)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3518efc05bd7e5e"></a>
## `nk_rectv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xywh` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_rect nk_rectv ( const float * xywh )
```

**Native result:** `struct nk_rect`.

**Call shape:**

```lm2
ui\nuklear\nk_rectv(xywh := input_xywh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4059](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4059)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ce6935ae3b0c3a4"></a>
## `nk_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `int` | Parameter of the source C declaration. |
| `g` | `int` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb ( int r , int g , int b )
```

**Native result:** `struct nk_color`.

**Upstream usage excerpt:**

```c
static void
canvas(struct nk_context *ctx)
{
        struct nk_canvas canvas;
        if (canvas_begin(ctx, &canvas, NK_WINDOW_BORDER|NK_WINDOW_MOVABLE|NK_WINDOW_SCALABLE|
            NK_WINDOW_CLOSABLE|NK_WINDOW_MINIMIZABLE|NK_WINDOW_TITLE, 10, 10, 500, 550, nk_rgb(250,250,250)))
        {
            float x = canvas.painter->clip.x, y = canvas.painter->clip.y;

            nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
            nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
            /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
            nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_rgb(r := input_r; g := input_g; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3957) · [canvas.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b648df8f9ecabe1"></a>
## `nk_rgb_bv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgb` | `const nk_byte *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_bv ( const nk_byte * rgb )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_bv(rgb := input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3959](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3959)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f897587b2b61620"></a>
## `nk_rgb_cf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `struct nk_colorf` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_cf ( struct nk_colorf c )
```

**Native result:** `struct nk_color`.

**Upstream usage excerpt:**

```c
    nk_label(ctx, "A:", NK_TEXT_LEFT);
    combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
    nk_combo_end(ctx);
}
/* complex color combobox */
if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
    enum color_mode {COL_RGB, COL_HSV};
    static int col_mode = COL_RGB;
    #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
    nk_layout_row_dynamic(ctx, 120, 1);
    combo_color2 = nk_color_picker(ctx, combo_color2, NK_RGBA);
    #endif

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_cf(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3962](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3962) · [overview.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L447)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ff2c3d88dfdb447"></a>
## `nk_rgb_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `float` | Parameter of the source C declaration. |
| `g` | `float` | Parameter of the source C declaration. |
| `b` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_f ( float r , float g , float b )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_f(r := input_r; g := input_g; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3960)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b412b890669f4bd9"></a>
## `nk_rgb_factor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `struct nk_color` | Parameter of the source C declaration. |
| `factor` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_factor ( struct nk_color col , float factor )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_factor(col := input_col; factor := input_factor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3964](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3964)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8ef74fae8e936ee"></a>
## `nk_rgb_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgb` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_fv ( const float * rgb )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_fv(rgb := input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3961](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3961)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7aa82e8f7616063c"></a>
## `nk_rgb_hex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgb` | `const char *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_hex ( const char * rgb )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_hex(rgb := input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3963](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3963)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19279726c1e6d0bc"></a>
## `nk_rgb_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgb` | `const int *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgb_iv ( const int * rgb )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgb_iv(rgb := input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3958](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3958)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_baa963325988524c"></a>
## `nk_rgba`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `int` | Parameter of the source C declaration. |
| `g` | `int` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `a` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba ( int r , int g , int b , int a )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba(r := input_r; g := input_g; b := input_b; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3966](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3966)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b21960eb4c58737f"></a>
## `nk_rgba_bv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgba` | `const nk_byte *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_bv ( const nk_byte * rgba )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_bv(rgba := input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3969](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3969)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68809e04bcad8e22"></a>
## `nk_rgba_cf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `struct nk_colorf` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_cf ( struct nk_colorf c )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_cf(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3972)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a092f11a4fe221ab"></a>
## `nk_rgba_f`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `float` | Parameter of the source C declaration. |
| `g` | `float` | Parameter of the source C declaration. |
| `b` | `float` | Parameter of the source C declaration. |
| `a` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_f ( float r , float g , float b , float a )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_f(r := input_r; g := input_g; b := input_b; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3970)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b627dfbb9e9e9a34"></a>
## `nk_rgba_fv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgba` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_fv ( const float * rgba )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_fv(rgba := input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3971](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3971)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09ec9cf526995a02"></a>
## `nk_rgba_hex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgb` | `const char *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_hex ( const char * rgb )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_hex(rgb := input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3973)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9a81066a2f28bc2"></a>
## `nk_rgba_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rgba` | `const int *` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_iv ( const int * rgba )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_iv(rgba := input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3968)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8072c0b362e01c7d"></a>
## `nk_rgba_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `nk_uint` | Parameter of the source C declaration. |

```c
NK_API struct nk_color nk_rgba_u32 ( nk_uint )
```

**Native result:** `struct nk_color`.

**Call shape:**

```lm2
ui\nuklear\nk_rgba_u32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3967](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3967)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b304b3cdf65b998a"></a>
## `nk_rule_horizontal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `color` | `struct nk_color` | [in] \| Color of the horizontal line |
| `rounding` | `nk_bool` | [in] \| Whether or not to make the line round |

```c
NK_API void nk_rule_horizontal ( struct nk_context * ctx , struct nk_color color , nk_bool rounding )
```

# # nk_window_show_if Line for visual separation. Draws a line with thickness determined by the current row height. ```c void nk_rule_horizontal(struct nk_context *ctx, struct nk_color color, nk_bool rounding) ```

Parameter       | Description
----------------|-------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    if (nk_tree_push(ctx, NK_TREE_NODE, "Horizontal Rule", NK_MINIMIZED))
    {
        nk_layout_row_dynamic(ctx, 12, 1);
        nk_label(ctx, "Use this to subdivide spaces visually", NK_TEXT_LEFT);
        nk_layout_row_dynamic(ctx, 4, 1);
        nk_rule_horizontal(ctx, nk_white, nk_true);
        nk_layout_row_dynamic(ctx, 75, 1);
        nk_label_wrap(ctx, "Best used in 'Card'-like layouts, with a bigger title font on top. Takes on the size of the previous layout definition. Rounding optional.");
        nk_tree_pop(ctx);
    }

    nk_tree_pop(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_rule_horizontal(ctx := input_ctx; color := input_color; rounding := input_rounding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2151](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2151) · [nuklear.h:2164](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2164) · [overview.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L690)


<a id="method-capi_bc7cd47094929870"></a>
## `nk_select_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_select_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_select_image_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3468)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e21860d3cf741265"></a>
## `nk_select_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_select_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_select_image_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26eaeb97705499dc"></a>
## `nk_select_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_select_label ( struct nk_context * , const char * , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_select_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8acc460ed6ad5bef"></a>
## `nk_select_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_select_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_select_symbol_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_124fe27d38804293"></a>
## `nk_select_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_select_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_select_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3471](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2af1cb34b1eae6de"></a>
## `nk_select_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_select_text ( struct nk_context * , const char * , int , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_select_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38b4cb85e8ee2d69"></a>
## `nk_selectable_image_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_selectable_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_selectable_image_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3461)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f01d4142f75808a6"></a>
## `nk_selectable_image_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_image` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_selectable_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_selectable_image_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21a72346b4434d3f"></a>
## `nk_selectable_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_selectable_label ( struct nk_context * , const char * , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
{
    if (nk_tree_push(ctx, NK_TREE_NODE, "List", NK_MINIMIZED))
    {
        static nk_bool selected[4] = {nk_false, nk_false, nk_true, nk_false};
        nk_layout_row_static(ctx, 18, 100, 1);
        nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[0]);
        nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[1]);
        nk_label(ctx, "Not Selectable", NK_TEXT_LEFT);
        nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[2]);
        nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[3]);
        nk_tree_pop(ctx);
    }
    if (nk_tree_push(ctx, NK_TREE_NODE, "Grid", NK_MINIMIZED))
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_selectable_label(arg1 := input_arg1; arg2 := input_arg2; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3459](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3459) · [overview.c:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L361)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72e0edde69be8ebb"></a>
## `nk_selectable_symbol_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_selectable_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
            for (i = 0; i < 4; ++i)
                sel_nodes[i] = node_select;
        }
        nk_layout_row_static(ctx, 18, 100, 1);
        for (j = 0; j < 4; ++j)
            nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (sel_nodes[j]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &sel_nodes[j]);
        nk_tree_element_pop(ctx);
    }
    nk_layout_row_static(ctx, 18, 100, 1);
    for (i = 1; i < 8; ++i)
        nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (selected[i]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &selected[i]);
    nk_tree_element_pop(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_selectable_symbol_label(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3463) · [overview.c:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0a62d2beefa78e7"></a>
## `nk_selectable_symbol_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_symbol_type` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_selectable_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_selectable_symbol_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3464)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d06786296caa69b4"></a>
## `nk_selectable_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `align` | `nk_flags` | Parameter of the source C declaration. |
| `value` | `nk_bool *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_selectable_text ( struct nk_context * , const char * , int , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_selectable_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; align := input_align; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3460)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6ec798f94be84f4"></a>
## `nk_set_user_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `handle` | `nk_handle` | Parameter of the source C declaration. |

```c
NK_API void nk_set_user_data ( struct nk_context * , nk_handle handle )
```

Sets the currently passed userdata passed down into each draw command.

```c
void nk_set_user_data(struct nk_context *ctx, nk_handle data);
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_set_user_data(arg1 := input_arg1; handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:695](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L695) · [nuklear.h:706](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706)


<a id="method-capi_5327ff951976f18c"></a>
## `nk_slide_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min` | `float` | Parameter of the source C declaration. |
| `val` | `float` | Parameter of the source C declaration. |
| `max` | `float` | Parameter of the source C declaration. |
| `step` | `float` | Parameter of the source C declaration. |

```c
NK_API float nk_slide_float ( struct nk_context * , float min , float val , float max , float step )
```

**Native result:** `float`.

**Call shape:**

```lm2
ui\nuklear\nk_slide_float(arg1 := input_arg1; min := input_min; val := input_val; max := input_max; step := input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3478](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3478)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e4737d20d182237"></a>
## `nk_slide_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min` | `int` | Parameter of the source C declaration. |
| `val` | `int` | Parameter of the source C declaration. |
| `max` | `int` | Parameter of the source C declaration. |
| `step` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_slide_int ( struct nk_context * , int min , int val , int max , int step )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
/* slider color combobox */
if (nk_combo_begin_color(ctx, combo_color, nk_vec2(200,200))) {
    float ratios[] = {0.15f, 0.85f};
    nk_layout_row(ctx, NK_DYNAMIC, 30, 2, ratios);
    nk_label(ctx, "R:", NK_TEXT_LEFT);
    combo_color.r = (nk_byte)nk_slide_int(ctx, 0, combo_color.r, 255, 5);
    nk_label(ctx, "G:", NK_TEXT_LEFT);
    combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
    nk_label(ctx, "B:", NK_TEXT_LEFT);
    combo_color.b = (nk_byte)nk_slide_int(ctx, 0, combo_color.b, 255, 5);
    nk_label(ctx, "A:", NK_TEXT_LEFT);
    combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
    nk_combo_end(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_slide_int(arg1 := input_arg1; min := input_min; val := input_val; max := input_max; step := input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3479](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3479) · [overview.c:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L437)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc48ebd6850611ef"></a>
## `nk_slider_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min` | `float` | Parameter of the source C declaration. |
| `val` | `float *` | Parameter of the source C declaration. |
| `max` | `float` | Parameter of the source C declaration. |
| `step` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_slider_float ( struct nk_context * , float min , float * val , float max , float step )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
nk_slider_int(ctx, 0, &int_slider, 10, 1);

nk_label(ctx, "Slider float", NK_TEXT_LEFT);
nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_slider_float(arg1 := input_arg1; min := input_min; val := input_val; max := input_max; step := input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3480](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3480) · [overview.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L300)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0dc553455fd9bfe"></a>
## `nk_slider_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `min` | `int` | Parameter of the source C declaration. |
| `val` | `int *` | Parameter of the source C declaration. |
| `max` | `int` | Parameter of the source C declaration. |
| `step` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_slider_int ( struct nk_context * , int min , int * val , int max , int step )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
    if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
        show_menu = nk_false;
    if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
        show_app_about = nk_true;
    nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
    nk_slider_int(ctx, 0, &slider, 16, 1);
    nk_checkbox_label(ctx, "check", &check);
    nk_menu_end(ctx);
}
/* menu #2 */
nk_layout_row_push(ctx, 60);
if (nk_menu_begin_label(ctx, "ADVANCED", NK_TEXT_LEFT, nk_vec2(200, 600)))
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_slider_int(arg1 := input_arg1; min := input_min; val := input_val; max := input_max; step := input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3481](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3481) · [overview.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef408c5dbef63637"></a>
## `nk_spacer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |

```c
NK_API void nk_spacer ( struct nk_context * ctx )
```

# # nk_spacer Spacer is a dummy widget that consumes space as usual but doesn't draw anything ```c void nk_spacer(struct nk_context* ); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_spacer(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2784](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2784) · [nuklear.h:2796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2796)


<a id="method-capi_fe7314f11e816f4e"></a>
## `nk_spacing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_spacing ( struct nk_context * , int cols )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
nk_layout_row_dynamic(ctx, 35, 7);
for (i = 0; i < (int)NK_LEN(week_days); ++i)
    nk_label(ctx, week_days[i], NK_TEXT_CENTERED);

/* days  */
if (week_day > 0) nk_spacing(ctx, week_day);
for (i = 1; i <= days; ++i) {
    sprintf(buffer, "%d", i);
    if (nk_button_label(ctx, buffer)) {
        sel_date.tm_mday = i;
        nk_combo_close(ctx);
    }
}}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_spacing(arg1 := input_arg1; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3335](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3335) · [overview.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L607)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5ca31253640f840"></a>
## `nk_str_append_str_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_append_str_char ( struct nk_str * , const char * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_append_str_char(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4496](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4496)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67f3750148e9ab0d"></a>
## `nk_str_append_str_runes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const nk_rune *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_append_str_runes ( struct nk_str * , const nk_rune * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_append_str_runes(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4500](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ab44dee372834552"></a>
## `nk_str_append_str_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_append_str_utf8 ( struct nk_str * , const char * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_append_str_utf8(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4498](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4498)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b08bcf42e0780803"></a>
## `nk_str_append_text_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_append_text_char ( struct nk_str * , const char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_append_text_char(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4495](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4495)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d18ecd9a1ba2b650"></a>
## `nk_str_append_text_runes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const nk_rune *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_append_text_runes ( struct nk_str * , const nk_rune * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_append_text_runes(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4499](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4499)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b944ea843a35d78a"></a>
## `nk_str_append_text_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_append_text_utf8 ( struct nk_str * , const char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_append_text_utf8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4497](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0aa659f5434cfad8"></a>
## `nk_str_at_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |

```c
NK_API char * nk_str_at_char ( struct nk_str * , int pos )
```

**Native result:** `char *`.

**Call shape:**

```lm2
ui\nuklear\nk_str_at_char(arg1 := input_arg1; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4517](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_009d8c5143397d56"></a>
## `nk_str_at_char_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |

```c
NK_API const char * nk_str_at_char_const ( const struct nk_str * , int pos )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\nuklear\nk_str_at_char_const(arg1 := input_arg1; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4520](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4520)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ef7f14653648a81"></a>
## `nk_str_at_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `unicode` | `nk_rune *` | Parameter of the source C declaration. |
| `len` | `int *` | Parameter of the source C declaration. |

```c
NK_API const char * nk_str_at_const ( const struct nk_str * , int pos , nk_rune * unicode , int * len )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\nuklear\nk_str_at_const(arg1 := input_arg1; pos := input_pos; unicode := input_unicode; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4521](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4521)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0efcf5327eee886"></a>
## `nk_str_at_rune`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `unicode` | `nk_rune *` | Parameter of the source C declaration. |
| `len` | `int *` | Parameter of the source C declaration. |

```c
NK_API char * nk_str_at_rune ( struct nk_str * , int pos , nk_rune * unicode , int * len )
```

**Native result:** `char *`.

**Call shape:**

```lm2
ui\nuklear\nk_str_at_rune(arg1 := input_arg1; pos := input_pos; unicode := input_unicode; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4518](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4518)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe0c7ac3c626f6ef"></a>
## `nk_str_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API void nk_str_clear ( struct nk_str * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_clear(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4492](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4492)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71d9501b68fa36b2"></a>
## `nk_str_delete_chars`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_str_delete_chars ( struct nk_str * , int pos , int len )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_delete_chars(arg1 := input_arg1; pos := input_pos; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4514](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4514)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d03bf49accdd465c"></a>
## `nk_str_delete_runes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_str_delete_runes ( struct nk_str * , int pos , int len )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_delete_runes(arg1 := input_arg1; pos := input_pos; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4515](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4515)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9bac94579067d58"></a>
## `nk_str_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API void nk_str_free ( struct nk_str * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4493](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_221c7ae77b2a0d45"></a>
## `nk_str_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API char * nk_str_get ( struct nk_str * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
ui\nuklear\nk_str_get(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4523](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4523)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c5438742e7f03ec"></a>
## `nk_str_get_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API const char * nk_str_get_const ( const struct nk_str * )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\nuklear\nk_str_get_const(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4524](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4524)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5648aa1b78e6d76e"></a>
## `nk_str_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_allocator *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_str_init ( struct nk_str * , const struct nk_allocator * , nk_size size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_init(arg1 := input_arg1; arg2 := input_arg2; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4490](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4490)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c7d9a8b063cae77"></a>
## `nk_str_init_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API void nk_str_init_default ( struct nk_str * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_init_default(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4488)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b447b950c2ca3d52"></a>
## `nk_str_init_fixed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `memory` | `void *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_str_init_fixed ( struct nk_str * , void * memory , nk_size size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_init_fixed(arg1 := input_arg1; memory := input_memory; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4491](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4491)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5dd134eaff9f054"></a>
## `nk_str_insert_at_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_at_char ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_at_char(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4502](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b50effded4a6df5f"></a>
## `nk_str_insert_at_rune`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_at_rune ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_at_rune(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4503](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4503)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6300bdbab0fb0972"></a>
## `nk_str_insert_str_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_str_char ( struct nk_str * , int pos , const char * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_str_char(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4506](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4506)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf437a01d4c32765"></a>
## `nk_str_insert_str_runes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const nk_rune *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_str_runes ( struct nk_str * , int pos , const nk_rune * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_str_runes(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4510](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfba6f4d0a574645"></a>
## `nk_str_insert_str_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_str_utf8 ( struct nk_str * , int pos , const char * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_str_utf8(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4508](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7019699817a0121f"></a>
## `nk_str_insert_text_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_text_char ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_text_char(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4505)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55515f68e834d37b"></a>
## `nk_str_insert_text_runes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const nk_rune *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_text_runes ( struct nk_str * , int pos , const nk_rune * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_text_runes(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4509](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4ae6936700f7362"></a>
## `nk_str_insert_text_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `arg4` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_str_insert_text_utf8 ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_insert_text_utf8(arg1 := input_arg1; pos := input_pos; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4507](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4507)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0d50edddd812c115"></a>
## `nk_str_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_len ( const struct nk_str * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_len(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4525](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4525)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d099b19ea273bb1"></a>
## `nk_str_len_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_str *` | Parameter of the source C declaration. |

```c
NK_API int nk_str_len_char ( const struct nk_str * )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_str_len_char(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4526](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4526)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41ded7d6bd659bac"></a>
## `nk_str_remove_chars`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_str *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_str_remove_chars ( struct nk_str * , int len )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_remove_chars(arg1 := input_arg1; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4512](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4512)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84984517c89e8617"></a>
## `nk_str_remove_runes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `struct nk_str *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_str_remove_runes ( struct nk_str * str , int len )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_str_remove_runes(str := input_str; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4513](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4513)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c799a8f91cfdb4be"></a>
## `nk_str_rune_at`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_str *` | Parameter of the source C declaration. |
| `pos` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_rune nk_str_rune_at ( const struct nk_str * , int pos )
```

**Native result:** `nk_rune`.

**Call shape:**

```lm2
ui\nuklear\nk_str_rune_at(arg1 := input_arg1; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4519](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4519)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f8423aaa10bef36"></a>
## `nk_strfilter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `const char *` | Parameter of the source C declaration. |
| `regexp` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_strfilter ( const char * text , const char * regexp )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_strfilter(text := input_text; regexp := input_regexp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4078](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4078)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_528ac2690a93368c"></a>
## `nk_stricmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const char *` | Parameter of the source C declaration. |
| `s2` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_stricmp ( const char * s1 , const char * s2 )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_stricmp(s1 := input_s1; s2 := input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4069](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4069)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41dd82314cc43c2f"></a>
## `nk_stricmpn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const char *` | Parameter of the source C declaration. |
| `s2` | `const char *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_stricmpn ( const char * s1 , const char * s2 , int n )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_stricmpn(s1 := input_s1; s2 := input_s2; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4070](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4070)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de420af4d5515780"></a>
## `nk_strlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |

```c
NK_API int nk_strlen ( const char * str )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
for (i = 0; i < 3; ++i) {
    /* make sure button perfectly fits text */
    const struct nk_user_font *f = ctx->style.font;
    float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
    float widget_width = text_width + 3 * ctx->style.button.padding.x;
    nk_layout_row_push(ctx, widget_width);
    if (current_tab == i) {
        /* active tab gets highlighted */
        struct nk_style_item button_color = ctx->style.button.normal;
        ctx->style.button.normal = ctx->style.button.active;
        current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_strlen(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4068](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4068) · [overview.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d1435ccfb2d161b"></a>
## `nk_strmatch_fuzzy_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `char const *` | Parameter of the source C declaration. |
| `pattern` | `char const *` | Parameter of the source C declaration. |
| `out_score` | `int *` | Parameter of the source C declaration. |

```c
NK_API int nk_strmatch_fuzzy_string ( char const * str , char const * pattern , int * out_score )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_strmatch_fuzzy_string(str := input_str; pattern := input_pattern; out_score := input_out_score)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4079](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4079)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_303abd7fd70b68e9"></a>
## `nk_strmatch_fuzzy_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `txt` | `const char *` | Parameter of the source C declaration. |
| `txt_len` | `int` | Parameter of the source C declaration. |
| `pattern` | `const char *` | Parameter of the source C declaration. |
| `out_score` | `int *` | Parameter of the source C declaration. |

```c
NK_API int nk_strmatch_fuzzy_text ( const char * txt , int txt_len , const char * pattern , int * out_score )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_strmatch_fuzzy_text(txt := input_txt; txt_len := input_txt_len; pattern := input_pattern; out_score := input_out_score)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4080](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4080)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3c679e961c12238"></a>
## `nk_stroke_arc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `cx` | `float` | Parameter of the source C declaration. |
| `cy` | `float` | Parameter of the source C declaration. |
| `radius` | `float` | Parameter of the source C declaration. |
| `a_min` | `float` | Parameter of the source C declaration. |
| `a_max` | `float` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `arg8` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_arc ( struct nk_command_buffer * , float cx , float cy , float radius , float a_min , float a_max , float line_thickness , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
            nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
            nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
            nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
            nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
            nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
        }
        canvas_end(ctx, &canvas);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_arc(arg1 := input_arg1; cx := input_cx; cy := input_cy; radius := input_radius; a_min := input_a_min; a_max := input_a_max; line_thickness := input_line_thickness; arg8 := input_arg8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4901](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4901) · [canvas.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d111926d79208b5"></a>
## `nk_stroke_circle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_circle ( struct nk_command_buffer * , struct nk_rect , float line_thickness , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            }

            nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
            nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
            nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
            nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
            nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
            nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
        }
        canvas_end(ctx, &canvas);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_circle(arg1 := input_arg1; arg2 := input_arg2; line_thickness := input_line_thickness; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4900](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4900) · [canvas.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa323dbe1b99d4d3"></a>
## `nk_stroke_curve`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `float` | Parameter of the source C declaration. |
| `arg3` | `float` | Parameter of the source C declaration. |
| `arg4` | `float` | Parameter of the source C declaration. |
| `arg5` | `float` | Parameter of the source C declaration. |
| `arg6` | `float` | Parameter of the source C declaration. |
| `arg7` | `float` | Parameter of the source C declaration. |
| `arg8` | `float` | Parameter of the source C declaration. |
| `arg9` | `float` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `arg11` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_curve ( struct nk_command_buffer * , float , float , float , float , float , float , float , float , float line_thickness , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
                nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
            }

            nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
            nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
            nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
            nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
            nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
            nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
        }
        canvas_end(ctx, &canvas);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_curve(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; line_thickness := input_line_thickness; arg11 := input_arg11)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4898](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4898) · [canvas.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26b2098bee7a2825"></a>
## `nk_stroke_line`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `b` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `x0` | `float` | Parameter of the source C declaration. |
| `y0` | `float` | Parameter of the source C declaration. |
| `x1` | `float` | Parameter of the source C declaration. |
| `y1` | `float` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `arg7` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_line ( struct nk_command_buffer * b , float x0 , float y0 , float x1 , float y1 , float line_thickness , struct nk_color )
```

shape outlines

**Native result:** `void`.

**Upstream usage excerpt:**

```c
        points[4]  = x + 325; points[5]  = y + 170;
        points[6]  = x + 350; points[7]  = y + 200;
        nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
    }

    nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
    nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
    nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
    nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
    nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
    nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
}
canvas_end(ctx, &canvas);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_line(b := input_b; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1; line_thickness := input_line_thickness; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4896](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4896) · [nuklear.h:4897](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4897) · [canvas.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L96)


<a id="method-capi_24bddefac7ef9efc"></a>
## `nk_stroke_polygon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `points` | `const float *` | Parameter of the source C declaration. |
| `point_count` | `int` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_polygon ( struct nk_command_buffer * , const float * points , int point_count , float line_thickness , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    points[2]  = x + 250; points[3]  = y + 470;
    points[4]  = x + 225; points[5]  = y + 470;
    points[6]  = x + 200; points[7]  = y + 420;
    points[8]  = x + 175; points[9]  = y + 470;
    points[10] = x + 150; points[11] = y + 470;
    nk_stroke_polygon(canvas.painter, points, 6, 4, nk_rgb(0,0,0));
}

{
    float points[8];
    points[0]  = x + 250; points[1]  = y + 200;
    points[2]  = x + 275; points[3]  = y + 220;
    points[4]  = x + 325; points[5]  = y + 170;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_polygon(arg1 := input_arg1; points := input_points; point_count := input_point_count; line_thickness := input_line_thickness; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4904](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4904) · [canvas.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a99f35f7d3c95415"></a>
## `nk_stroke_polyline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `points` | `const float *` | Parameter of the source C declaration. |
| `point_count` | `int` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `col` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_polyline ( struct nk_command_buffer * , const float * points , int point_count , float line_thickness , struct nk_color col )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    float points[8];
    points[0]  = x + 250; points[1]  = y + 200;
    points[2]  = x + 275; points[3]  = y + 220;
    points[4]  = x + 325; points[5]  = y + 170;
    points[6]  = x + 350; points[7]  = y + 200;
    nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
}

nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_polyline(arg1 := input_arg1; points := input_points; point_count := input_point_count; line_thickness := input_line_thickness; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4903) · [canvas.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a98783847176bc7"></a>
## `nk_stroke_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_rect` | Parameter of the source C declaration. |
| `rounding` | `float` | Parameter of the source C declaration. |
| `line_thickness` | `float` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_rect ( struct nk_command_buffer * , struct nk_rect , float rounding , float line_thickness , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
                points[6]  = x + 350; points[7]  = y + 200;
                nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
            }

            nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
            nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
            nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
            nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
            nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
            nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
        }
        canvas_end(ctx, &canvas);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_rect(arg1 := input_arg1; arg2 := input_arg2; rounding := input_rounding; line_thickness := input_line_thickness; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4899](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4899) · [canvas.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e16fc3c75d88581"></a>
## `nk_stroke_triangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_command_buffer *` | Parameter of the source C declaration. |
| `arg2` | `float` | Parameter of the source C declaration. |
| `arg3` | `float` | Parameter of the source C declaration. |
| `arg4` | `float` | Parameter of the source C declaration. |
| `arg5` | `float` | Parameter of the source C declaration. |
| `arg6` | `float` | Parameter of the source C declaration. |
| `arg7` | `float` | Parameter of the source C declaration. |
| `line_thichness` | `float` | Parameter of the source C declaration. |
| `arg9` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_stroke_triangle ( struct nk_command_buffer * , float , float , float , float , float , float , float line_thichness , struct nk_color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

            nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
            nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
            nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
            nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
            nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
            nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
        }
        canvas_end(ctx, &canvas);
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_stroke_triangle(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; line_thichness := input_line_thichness; arg9 := input_arg9)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4902](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4902) · [canvas.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15c7c28291af5bbc"></a>
## `nk_strtod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `endptr` | `char * *` | Parameter of the source C declaration. |

```c
NK_API double nk_strtod ( const char * str , char * * endptr )
```

**Native result:** `double`.

**Call shape:**

```lm2
ui\nuklear\nk_strtod(str := input_str; endptr := input_endptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4076](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4076)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a99b60b3fa344e95"></a>
## `nk_strtof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `endptr` | `char * *` | Parameter of the source C declaration. |

```c
NK_API float nk_strtof ( const char * str , char * * endptr )
```

**Native result:** `float`.

**Call shape:**

```lm2
ui\nuklear\nk_strtof(str := input_str; endptr := input_endptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4072](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4072)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3beaea7a9d583664"></a>
## `nk_strtoi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `endptr` | `char * *` | Parameter of the source C declaration. |

```c
NK_API int nk_strtoi ( const char * str , char * * endptr )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_strtoi(str := input_str; endptr := input_endptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4071)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc3be71f0040cef6"></a>
## `nk_style_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_default ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_default(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3929](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3929)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf146f8e47e3f525"></a>
## `nk_style_from_table`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_color *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_from_table ( struct nk_context * , const struct nk_color * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_from_table(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3930](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3930)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_710a340570033087"></a>
## `nk_style_get_color_by_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `enum nk_style_colors` | Parameter of the source C declaration. |

```c
NK_API const char * nk_style_get_color_by_name ( enum nk_style_colors )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\nuklear\nk_style_get_color_by_name(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3933](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3933)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5a0c684f76a5114"></a>
## `nk_style_hide_cursor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_hide_cursor ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_hide_cursor(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3937](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb66355b563faf31"></a>
## `nk_style_item_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API struct nk_style_item nk_style_item_color ( struct nk_color )
```

**Native result:** `struct nk_style_item`.

**Upstream usage excerpt:**

```c
canvas->window_background = ctx->style.window.fixed_background;

/* use the complete window space and set background */
ctx->style.window.spacing = nk_vec2(0,0);
ctx->style.window.padding = nk_vec2(0,0);
ctx->style.window.fixed_background = nk_style_item_color(background_color);

/* create/update window and set position + size */
if (!nk_begin(ctx, "Canvas", nk_rect(x, y, width, height), NK_WINDOW_NO_SCROLLBAR|flags))
    return nk_false;

/* allocate the complete window space for drawing */
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_style_item_color(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5651](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5651) · [canvas.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7db956857cc70ed3"></a>
## `nk_style_item_hide`

### Arguments

No arguments.

```c
NK_API struct nk_style_item nk_style_item_hide ( void )
```

**Native result:** `struct nk_style_item`.

**Call shape:**

```lm2
ui\nuklear\nk_style_item_hide()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:5654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e719b6fb01b6302d"></a>
## `nk_style_item_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `img` | `struct nk_image` | Parameter of the source C declaration. |

```c
NK_API struct nk_style_item nk_style_item_image ( struct nk_image img )
```

**Native result:** `struct nk_style_item`.

**Call shape:**

```lm2
ui\nuklear\nk_style_item_image(img := input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5652](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5652)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_423bf10fd737c163"></a>
## `nk_style_item_nine_slice`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `slice` | `struct nk_nine_slice` | Parameter of the source C declaration. |

```c
NK_API struct nk_style_item nk_style_item_nine_slice ( struct nk_nine_slice slice )
```

**Native result:** `struct nk_style_item`.

**Call shape:**

```lm2
ui\nuklear\nk_style_item_nine_slice(slice := input_slice)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5653](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5653)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80f91765b4382b13"></a>
## `nk_style_load_all_cursors`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_cursor *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_load_all_cursors ( struct nk_context * , const struct nk_cursor * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_load_all_cursors(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3932](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3932)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5cdf09a75f220080"></a>
## `nk_style_load_cursor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_style_cursor` | Parameter of the source C declaration. |
| `arg3` | `const struct nk_cursor *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_load_cursor ( struct nk_context * , enum nk_style_cursor , const struct nk_cursor * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_load_cursor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3931)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2246b4a8ad055fd3"></a>
## `nk_style_pop_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_pop_color ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_pop_color(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3951](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3951)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_802058d68ae163e2"></a>
## `nk_style_pop_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_pop_flags ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_pop_flags(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3950](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3950)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c59d91329b46b7d8"></a>
## `nk_style_pop_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_pop_float ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
        ctx->style.button.normal = ctx->style.button.active;
        current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
        ctx->style.button.normal = button_color;
    } else current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
}
nk_style_pop_float(ctx);

/* Body */
nk_layout_row_dynamic(ctx, 140, 1);
if (nk_group_begin(ctx, "Notebook", NK_WINDOW_BORDER))
{
    nk_style_pop_vec2(ctx);
    switch (current_tab) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_style_pop_float(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3947](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3947) · [overview.c:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6b6b41f47e14c91a"></a>
## `nk_style_pop_font`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_pop_font ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_pop_font(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3946](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3946)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9dfd2c12ee0dd9c5"></a>
## `nk_style_pop_style_item`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_pop_style_item ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_pop_style_item(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3949](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3949)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dac48410905e479"></a>
## `nk_style_pop_vec2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_pop_vec2 ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c

/* Body */
nk_layout_row_dynamic(ctx, 140, 1);
if (nk_group_begin(ctx, "Notebook", NK_WINDOW_BORDER))
{
    nk_style_pop_vec2(ctx);
    switch (current_tab) {
    default: break;
    case CHART_LINE:
        nk_layout_row_dynamic(ctx, 100, 1);
        if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
            nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
            for (i = 0, id = 0; i < 32; ++i) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_style_pop_vec2(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3948](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3948) · [overview.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1165)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47cafc29b29dc96f"></a>
## `nk_style_push_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_color *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_push_color ( struct nk_context * , struct nk_color * , struct nk_color )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_push_color(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3944](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3944)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfc7f4e69d18c5b9"></a>
## `nk_style_push_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `nk_flags *` | Parameter of the source C declaration. |
| `arg3` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_push_flags ( struct nk_context * , nk_flags * , nk_flags )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_push_flags(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3943](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3943)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd37e9cdfde7c8e7"></a>
## `nk_style_push_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `float *` | Parameter of the source C declaration. |
| `arg3` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_push_float ( struct nk_context * , float * , float )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
float id = 0;
int i;

/* Header */
nk_style_push_vec2(ctx, &ctx->style.window.spacing, nk_vec2(0,0));
nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
for (i = 0; i < 3; ++i) {
    /* make sure button perfectly fits text */
    const struct nk_user_font *f = ctx->style.font;
    float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
    float widget_width = text_width + 3 * ctx->style.button.padding.x;
    nk_layout_row_push(ctx, widget_width);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_style_push_float(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3940](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3940) · [overview.c:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a0a2f6e00d6f60c"></a>
## `nk_style_push_font`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_user_font *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_push_font ( struct nk_context * , const struct nk_user_font * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_push_font(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3939)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54b023914d1897f9"></a>
## `nk_style_push_style_item`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_style_item *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_style_item` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_push_style_item ( struct nk_context * , struct nk_style_item * , struct nk_style_item )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_push_style_item(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3942](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3942)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_837e79c0956088ad"></a>
## `nk_style_push_vec2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `struct nk_vec2 *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_push_vec2 ( struct nk_context * , struct nk_vec2 * , struct nk_vec2 )
```

**Native result:** `nk_bool`.

**Upstream usage excerpt:**

```c
const char *names[] = {"Lines", "Columns", "Mixed"};
float id = 0;
int i;

/* Header */
nk_style_push_vec2(ctx, &ctx->style.window.spacing, nk_vec2(0,0));
nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
for (i = 0; i < 3; ++i) {
    /* make sure button perfectly fits text */
    const struct nk_user_font *f = ctx->style.font;
    float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
    float widget_width = text_width + 3 * ctx->style.button.padding.x;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_style_push_vec2(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3941) · [overview.c:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55957c74b9575ee2"></a>
## `nk_style_set_cursor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_style_cursor` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_style_set_cursor ( struct nk_context * , enum nk_style_cursor )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_style_set_cursor(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3935](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3935)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9690dc8b64844b99"></a>
## `nk_style_set_font`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_user_font *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_set_font ( struct nk_context * , const struct nk_user_font * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_set_font(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3934](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3934)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2442a1e628b1408d"></a>
## `nk_style_show_cursor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_style_show_cursor ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_style_show_cursor(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3936](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd63ad3c000448be"></a>
## `nk_sub9slice_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | Parameter of the source C declaration. |
| `w` | `nk_ushort` | Parameter of the source C declaration. |
| `h` | `nk_ushort` | Parameter of the source C declaration. |
| `sub_region` | `struct nk_rect` | Parameter of the source C declaration. |
| `l` | `nk_ushort` | Parameter of the source C declaration. |
| `t` | `nk_ushort` | Parameter of the source C declaration. |
| `r` | `nk_ushort` | Parameter of the source C declaration. |
| `b` | `nk_ushort` | Parameter of the source C declaration. |

```c
NK_API struct nk_nine_slice nk_sub9slice_handle ( nk_handle , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape:**

```lm2
ui\nuklear\nk_sub9slice_handle(arg1 := input_arg1; w := input_w; h := input_h; sub_region := input_sub_region; l := input_l; t := input_t; r := input_r; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4041](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4041)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc834d1e2a520f42"></a>
## `nk_sub9slice_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |
| `w` | `nk_ushort` | Parameter of the source C declaration. |
| `h` | `nk_ushort` | Parameter of the source C declaration. |
| `sub_region` | `struct nk_rect` | Parameter of the source C declaration. |
| `l` | `nk_ushort` | Parameter of the source C declaration. |
| `t` | `nk_ushort` | Parameter of the source C declaration. |
| `r` | `nk_ushort` | Parameter of the source C declaration. |
| `b` | `nk_ushort` | Parameter of the source C declaration. |

```c
NK_API struct nk_nine_slice nk_sub9slice_id ( int , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape:**

```lm2
ui\nuklear\nk_sub9slice_id(arg1 := input_arg1; w := input_w; h := input_h; sub_region := input_sub_region; l := input_l; t := input_t; r := input_r; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4040](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4040)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1010430f6eae0792"></a>
## `nk_sub9slice_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |
| `w` | `nk_ushort` | Parameter of the source C declaration. |
| `h` | `nk_ushort` | Parameter of the source C declaration. |
| `sub_region` | `struct nk_rect` | Parameter of the source C declaration. |
| `l` | `nk_ushort` | Parameter of the source C declaration. |
| `t` | `nk_ushort` | Parameter of the source C declaration. |
| `r` | `nk_ushort` | Parameter of the source C declaration. |
| `b` | `nk_ushort` | Parameter of the source C declaration. |

```c
NK_API struct nk_nine_slice nk_sub9slice_ptr ( void * , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape:**

```lm2
ui\nuklear\nk_sub9slice_ptr(arg1 := input_arg1; w := input_w; h := input_h; sub_region := input_sub_region; l := input_l; t := input_t; r := input_r; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4039](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4039)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f01a5fe3f0b7fdb"></a>
## `nk_subimage_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | Parameter of the source C declaration. |
| `w` | `nk_ushort` | Parameter of the source C declaration. |
| `h` | `nk_ushort` | Parameter of the source C declaration. |
| `sub_region` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API struct nk_image nk_subimage_handle ( nk_handle , nk_ushort w , nk_ushort h , struct nk_rect sub_region )
```

**Native result:** `struct nk_image`.

**Call shape:**

```lm2
ui\nuklear\nk_subimage_handle(arg1 := input_arg1; w := input_w; h := input_h; sub_region := input_sub_region)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4029](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4029)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43b53faa7d23ce6f"></a>
## `nk_subimage_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |
| `w` | `nk_ushort` | Parameter of the source C declaration. |
| `h` | `nk_ushort` | Parameter of the source C declaration. |
| `sub_region` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API struct nk_image nk_subimage_id ( int , nk_ushort w , nk_ushort h , struct nk_rect sub_region )
```

**Native result:** `struct nk_image`.

**Call shape:**

```lm2
ui\nuklear\nk_subimage_id(arg1 := input_arg1; w := input_w; h := input_h; sub_region := input_sub_region)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4028](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4028)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_873069c5c1a6dd91"></a>
## `nk_subimage_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |
| `w` | `nk_ushort` | Parameter of the source C declaration. |
| `h` | `nk_ushort` | Parameter of the source C declaration. |
| `sub_region` | `struct nk_rect` | Parameter of the source C declaration. |

```c
NK_API struct nk_image nk_subimage_ptr ( void * , nk_ushort w , nk_ushort h , struct nk_rect sub_region )
```

**Native result:** `struct nk_image`.

**Call shape:**

```lm2
ui\nuklear\nk_subimage_ptr(arg1 := input_arg1; w := input_w; h := input_h; sub_region := input_sub_region)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4027](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4027)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e17645f86d713037"></a>
## `nk_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `nk_flags` | Parameter of the source C declaration. |

```c
NK_API void nk_text ( struct nk_context * , const char * , int , nk_flags )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_label(ctx, "Label aligned left", NK_TEXT_LEFT);
    nk_label(ctx, "Label aligned centered", NK_TEXT_CENTERED);
    nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
    nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
    nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
    nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

    nk_layout_row_static(ctx, 100, 200, 1);
    nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
    nk_layout_row_dynamic(ctx, 100, 1);
    nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
    nk_tree_pop(ctx);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_text(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3356](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3356) · [overview.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L185)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd7a20de933e7e34"></a>
## `nk_text_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `nk_flags` | Parameter of the source C declaration. |
| `arg5` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_text_colored ( struct nk_context * , const char * , int , nk_flags , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_text_colored(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3357](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3357)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14949e21f7607f62"></a>
## `nk_text_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_text_wrap ( struct nk_context * , const char * , int )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_text_wrap(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3358](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3358)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d696245e1dd2d5bd"></a>
## `nk_text_wrap_colored`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_text_wrap_colored ( struct nk_context * , const char * , int , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_text_wrap_colored(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3359](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7459266e6222238e"></a>
## `nk_textedit_cut`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_textedit_cut ( struct nk_text_edit * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_cut(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4641](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4641)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27c184e6037e4752"></a>
## `nk_textedit_delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |
| `where` | `int` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_delete ( struct nk_text_edit * , int where , int len )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_delete(arg1 := input_arg1; where := input_where; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4638](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4638)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a3c12cecb190f31"></a>
## `nk_textedit_delete_selection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_delete_selection ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_delete_selection(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4639](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4639)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_291d19503322b363"></a>
## `nk_textedit_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_free ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4636](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4636)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ce9959ff7819d8ef"></a>
## `nk_textedit_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_allocator *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_init ( struct nk_text_edit * , const struct nk_allocator * , nk_size size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_init(arg1 := input_arg1; arg2 := input_arg2; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4634](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4634)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cf94e8ea44d964d"></a>
## `nk_textedit_init_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_init_default ( struct nk_text_edit * )
```

text editor

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_init_default(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4630](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4630) · [nuklear.h:4632](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4632)


<a id="method-capi_f7938f3c7cf151cb"></a>
## `nk_textedit_init_fixed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |
| `memory` | `void *` | Parameter of the source C declaration. |
| `size` | `nk_size` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_init_fixed ( struct nk_text_edit * , void * memory , nk_size size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_init_fixed(arg1 := input_arg1; memory := input_memory; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4635)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a87f1069cd500e57"></a>
## `nk_textedit_paste`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |
| `arg2` | `char const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_textedit_paste ( struct nk_text_edit * , char const * , int len )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_paste(arg1 := input_arg1; arg2 := input_arg2; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4642](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4642)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96817f3ca103294e"></a>
## `nk_textedit_redo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_redo ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_redo(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4644](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4644)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_701196cbfd3ace0e"></a>
## `nk_textedit_select_all`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_select_all ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_select_all(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4640](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4640)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c53efc7a041b69c"></a>
## `nk_textedit_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `total_len` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_text ( struct nk_text_edit * , const char * , int total_len )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_text(arg1 := input_arg1; arg2 := input_arg2; total_len := input_total_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4637](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4637)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c56a09053f5761ed"></a>
## `nk_textedit_undo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_text_edit *` | Parameter of the source C declaration. |

```c
NK_API void nk_textedit_undo ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_textedit_undo(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4643](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4643)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_050a942ddf9b75c0"></a>
## `nk_tooltip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
NK_API void nk_tooltip ( struct nk_context * , const char * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
/* tooltips */
nk_layout_row_static(ctx, 30, 400, 1);
bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover for default tooltip", NK_TEXT_LEFT);
if (nk_input_is_mouse_hovering_rect(in, bounds)) {
    nk_tooltip(ctx, "This is a default tooltip");
}

bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

bounds = nk_widget_bounds(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_tooltip(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3839](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3839) · [overview.c:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L882)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24b33a5b77607f00"></a>
## `nk_tooltip_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `width` | `float` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_tooltip_begin ( struct nk_context * , float width )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_tooltip_begin(arg1 := input_arg1; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3850](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3850)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c42ef2bcd1775c5"></a>
## `nk_tooltip_begin_offset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `float` | Parameter of the source C declaration. |
| `arg3` | `enum nk_tooltip_pos` | Parameter of the source C declaration. |
| `arg4` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_tooltip_begin_offset ( struct nk_context * , float , enum nk_tooltip_pos , struct nk_vec2 )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_tooltip_begin_offset(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3851](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3851)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5c1dfa34906a8fb"></a>
## `nk_tooltip_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_tooltip_end ( struct nk_context * )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_tooltip_end(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3852](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3852)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c0a3b5f6601844a"></a>
## `nk_tooltip_offset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `position` | `enum nk_tooltip_pos` | Parameter of the source C declaration. |
| `offset` | `struct nk_vec2` | Parameter of the source C declaration. |

```c
NK_API void nk_tooltip_offset ( struct nk_context * ctx , const char * text , enum nk_tooltip_pos position , struct nk_vec2 offset )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover for Gnome-like tooltip", NK_TEXT_LEFT);
if (nk_input_is_mouse_hovering_rect(in, bounds)) {
    struct nk_vec2 offset = { 0, -15 };
    nk_tooltip_offset(ctx, "Gnome bottom centers plus a -y offset", NK_BOTTOM_CENTER, offset);
}
bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Hover for a bottom left tooltip", NK_TEXT_LEFT);
if (nk_input_is_mouse_hovering_rect(in, bounds)) {
    struct nk_vec2 offset = { 0, 0 };
    nk_tooltip_offset(ctx, "Bottom left positioning", NK_BOTTOM_LEFT, offset);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_tooltip_offset(ctx := input_ctx; text := input_text; position := input_position; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3840](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3840) · [overview.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L906)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0309f1d9e234ef1"></a>
## `nk_tooltipf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
NK_API void nk_tooltipf ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 2 )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

**Upstream usage excerpt:**

```c
    }
    nk_chart_end(ctx);
}

if (index != -1)
    nk_tooltipf(ctx, "Value: %.2f", (float)cos((float)index*step));
if (line_index != -1) {
    nk_layout_row_dynamic(ctx, 20, 1);
    nk_labelf(ctx, NK_TEXT_LEFT, "Selected value: %.2f", (float)cos((float)index*step));
}

/* column chart */
nk_layout_row_dynamic(ctx, 100, 1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

Source: [nuklear.h:3845](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3845) · [overview.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L740)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40bb0246da276755"></a>
## `nk_tooltipf_offset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tooltip_pos` | Parameter of the source C declaration. |
| `arg3` | `struct nk_vec2` | Parameter of the source C declaration. |
| `arg4` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
NK_API void nk_tooltipf_offset ( struct nk_context * , enum nk_tooltip_pos , struct nk_vec2 , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 4 )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3847](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3847)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a08c719a748a7a68"></a>
## `nk_tooltipfv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `arg3` | `va_list` | Parameter of the source C declaration. |

```c
NK_API void nk_tooltipfv ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 2 )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_tooltipfv(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3846)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d756c1bd6accc83"></a>
## `nk_tooltipfv_offset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tooltip_pos` | Parameter of the source C declaration. |
| `arg3` | `struct nk_vec2` | Parameter of the source C declaration. |
| `arg4` | `NK_PRINTF_FORMAT_STRING const char *` | Parameter of the source C declaration. |
| `arg5` | `va_list` | Parameter of the source C declaration. |

```c
NK_API void nk_tooltipfv_offset ( struct nk_context * , enum nk_tooltip_pos , struct nk_vec2 , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 4 )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_tooltipfv_offset(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3848)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c873117540aa331"></a>
## `nk_tree_element_image_push_hashed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tree_type` | Parameter of the source C declaration. |
| `arg3` | `struct nk_image` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `initial_state` | `enum nk_collapse_states` | Parameter of the source C declaration. |
| `selected` | `nk_bool *` | Parameter of the source C declaration. |
| `hash` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `seed` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_tree_element_image_push_hashed ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states initial_state , nk_bool * selected , const char * hash , int len , int seed )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_tree_element_image_push_hashed(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; title := input_title; initial_state := input_initial_state; selected := input_selected; hash := input_hash; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3285](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e7d4b45c273d94c"></a>
## `nk_tree_element_pop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_tree_element_pop ( struct nk_context * )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
                sel_nodes[i] = node_select;
        }
        nk_layout_row_static(ctx, 18, 100, 1);
        for (j = 0; j < 4; ++j)
            nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (sel_nodes[j]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &sel_nodes[j]);
        nk_tree_element_pop(ctx);
    }
    nk_layout_row_static(ctx, 18, 100, 1);
    for (i = 1; i < 8; ++i)
        nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (selected[i]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &selected[i]);
    nk_tree_element_pop(ctx);
}
nk_tree_pop(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_tree_element_pop(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3286](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3286) · [overview.c:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ccecac541ae04e23"></a>
## `nk_tree_element_push_hashed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tree_type` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `initial_state` | `enum nk_collapse_states` | Parameter of the source C declaration. |
| `selected` | `nk_bool *` | Parameter of the source C declaration. |
| `hash` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `seed` | `int` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_tree_element_push_hashed ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states initial_state , nk_bool * selected , const char * hash , int len , int seed )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_tree_element_push_hashed(arg1 := input_arg1; arg2 := input_arg2; title := input_title; initial_state := input_initial_state; selected := input_selected; hash := input_hash; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3284](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_79dac62e85860ae5"></a>
## `nk_tree_image_push_hashed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tree_type` | Parameter of the source C declaration. |
| `arg3` | `struct nk_image` | Parameter of the source C declaration. |
| `title` | `const char *` | [in] \| Label printed in the tree header |
| `initial_state` | `enum nk_collapse_states` | Parameter of the source C declaration. |
| `hash` | `const char *` | [in] \| Memory block or string to generate the ID from |
| `len` | `int` | [in] \| Size of passed memory block or string in __hash__ |
| `seed` | `int` | [in] \| Seeding value if this function is called in a loop or default to `0` |

```c
NK_API nk_bool nk_tree_image_push_hashed ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states initial_state , const char * hash , int len , int seed )
```

# # nk_tree_image_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_image_push_hashed(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_tree_image_push_hashed(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; title := input_title; initial_state := input_initial_state; hash := input_hash; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3196](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3196) · [nuklear.h:3217](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3217)


<a id="method-capi_32608a5b40f2167e"></a>
## `nk_tree_pop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_tree_pop ( struct nk_context * )
```

# # nk_tree_pop Ends a collapsabale UI section ```c void nk_tree_pop(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_menu_item_label(ctx, "New", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Open", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Save", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Close", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Exit", NK_TEXT_LEFT);
    nk_tree_pop(ctx);
} else menu_state = (menu_state == MENU_FILE) ? MENU_NONE: menu_state;

state = (menu_state == MENU_EDIT) ? NK_MAXIMIZED: NK_MINIMIZED;
if (nk_tree_state_push(ctx, NK_TREE_TAB, "EDIT", &state)) {
    menu_state = MENU_EDIT;
    nk_menu_item_label(ctx, "Copy", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Delete", NK_TEXT_LEFT);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_tree_pop(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3219](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3219) · [nuklear.h:3230](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3230) · [overview.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L77)


<a id="method-capi_efd02c6a1e819926"></a>
## `nk_tree_push_hashed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tree_type` | Parameter of the source C declaration. |
| `title` | `const char *` | [in] \| Label printed in the tree header |
| `initial_state` | `enum nk_collapse_states` | Parameter of the source C declaration. |
| `hash` | `const char *` | [in] \| Memory block or string to generate the ID from |
| `len` | `int` | [in] \| Size of passed memory block or string in __hash__ |
| `seed` | `int` | [in] \| Seeding value if this function is called in a loop or default to `0` |

```c
NK_API nk_bool nk_tree_push_hashed ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states initial_state , const char * hash , int len , int seed )
```

# # nk_tree_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_push_hashed(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_tree_push_hashed(arg1 := input_arg1; arg2 := input_arg2; title := input_title; initial_state := input_initial_state; hash := input_hash; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3129](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3129) · [nuklear.h:3149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3149)


<a id="method-capi_1b34de6b30d66330"></a>
## `nk_tree_state_image_push`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tree_type` | Parameter of the source C declaration. |
| `arg3` | `struct nk_image` | Parameter of the source C declaration. |
| `title` | `const char *` | [in] \| Label printed in the tree header |
| `state` | `enum nk_collapse_states *` | [in] \| Persistent state to update |

```c
NK_API nk_bool nk_tree_state_image_push ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states * state )
```

# # nk_tree_state_image_push Start a collapsible UI section with image and label header and external state management ```c nk_bool nk_tree_state_image_push(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states *state); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_tree_state_image_push(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; title := input_title; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3250](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3250) · [nuklear.h:3267](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3267)


<a id="method-capi_ba3a825a2699b783"></a>
## `nk_tree_state_pop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_tree_state_pop ( struct nk_context * )
```

# # nk_tree_state_pop Ends a collapsabale UI section ```c void nk_tree_state_pop(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_tree_state_pop(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3269](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3269) · [nuklear.h:3280](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3280)


<a id="method-capi_2ab42c87768c7937"></a>
## `nk_tree_state_push`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_tree_type` | Parameter of the source C declaration. |
| `title` | `const char *` | [in] \| Label printed in the tree header |
| `state` | `enum nk_collapse_states *` | [in] \| Persistent state to update |

```c
NK_API nk_bool nk_tree_state_push ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states * state )
```

# # nk_tree_state_push Start a collapsible UI section with external state management ```c nk_bool nk_tree_state_push(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states *state); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Upstream usage excerpt:**

```c
enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
static enum menu_state menu_state = MENU_NONE;
enum nk_collapse_states state;

state = (menu_state == MENU_FILE) ? NK_MAXIMIZED: NK_MINIMIZED;
if (nk_tree_state_push(ctx, NK_TREE_TAB, "FILE", &state)) {
    menu_state = MENU_FILE;
    nk_menu_item_label(ctx, "New", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Open", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Save", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Close", NK_TEXT_LEFT);
    nk_menu_item_label(ctx, "Exit", NK_TEXT_LEFT);
    nk_tree_pop(ctx);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_tree_state_push(arg1 := input_arg1; arg2 := input_arg2; title := input_title; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3232](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3232) · [nuklear.h:3248](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3248) · [overview.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L70)


<a id="method-capi_e9b574c66e59db49"></a>
## `nk_triangle_from_direction`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `struct nk_vec2 *` | Parameter of the source C declaration. |
| `r` | `struct nk_rect` | Parameter of the source C declaration. |
| `pad_x` | `float` | Parameter of the source C declaration. |
| `pad_y` | `float` | Parameter of the source C declaration. |
| `arg5` | `enum nk_heading` | Parameter of the source C declaration. |

```c
NK_API void nk_triangle_from_direction ( struct nk_vec2 * result , struct nk_rect r , float pad_x , float pad_y , enum nk_heading )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_triangle_from_direction(result := input_result; r := input_r; pad_x := input_pad_x; pad_y := input_pad_y; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4048](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4048)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ccef0908ebf2c811"></a>
## `nk_utf_at`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `length` | `int` | Parameter of the source C declaration. |
| `index` | `int` | Parameter of the source C declaration. |
| `unicode` | `nk_rune *` | Parameter of the source C declaration. |
| `len` | `int *` | Parameter of the source C declaration. |

```c
NK_API const char * nk_utf_at ( const char * buffer , int length , int index , nk_rune * unicode , int * len )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\nuklear\nk_utf_at(buffer := input_buffer; length := input_length; index := input_index; unicode := input_unicode; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4089](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4089)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27724940f9cd028a"></a>
## `nk_utf_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `nk_rune *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_utf_decode ( const char * , nk_rune * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_utf_decode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4086)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40dc31df401139f1"></a>
## `nk_utf_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `nk_rune` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_utf_encode ( nk_rune , char * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_utf_encode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4087](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4087)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9639d1458ff17a8"></a>
## `nk_utf_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `byte_len` | `int` | Parameter of the source C declaration. |

```c
NK_API int nk_utf_len ( const char * , int byte_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\nuklear\nk_utf_len(arg1 := input_arg1; byte_len := input_byte_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4088](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4088)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2924798567e57118"></a>
## `nk_value_bool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_value_bool ( struct nk_context * , const char * prefix , int )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_bool(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3375](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3375)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f65388a67432577"></a>
## `nk_value_color_byte`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_value_color_byte ( struct nk_context * , const char * prefix , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_color_byte(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3379](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3379)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb87ab334baf4aea"></a>
## `nk_value_color_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_value_color_float ( struct nk_context * , const char * prefix , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_color_float(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3380](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3380)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6fcbc01b4a3a433"></a>
## `nk_value_color_hex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `struct nk_color` | Parameter of the source C declaration. |

```c
NK_API void nk_value_color_hex ( struct nk_context * , const char * prefix , struct nk_color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_color_hex(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3381](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3381)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e5e2dadefae1841"></a>
## `nk_value_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `float` | Parameter of the source C declaration. |

```c
NK_API void nk_value_float ( struct nk_context * , const char * prefix , float )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_float(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3378](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3378)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a93ded5c6fc6d38c"></a>
## `nk_value_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
NK_API void nk_value_int ( struct nk_context * , const char * prefix , int )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_int(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3376](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3376)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c820a467410a3b2"></a>
## `nk_value_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_context *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `unsigned int` | Parameter of the source C declaration. |

```c
NK_API void nk_value_uint ( struct nk_context * , const char * prefix , unsigned int )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_value_uint(arg1 := input_arg1; prefix := input_prefix; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3377](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3377)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b428487a7d4e1d0f"></a>
## `nk_vec2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_vec2 ( float x , float y )
```

**Native result:** `struct nk_vec2`.

**Upstream usage excerpt:**

```c
canvas->panel_padding = ctx->style.window.padding;
canvas->item_spacing = ctx->style.window.spacing;
canvas->window_background = ctx->style.window.fixed_background;

/* use the complete window space and set background */
ctx->style.window.spacing = nk_vec2(0,0);
ctx->style.window.padding = nk_vec2(0,0);
ctx->style.window.fixed_background = nk_style_item_color(background_color);

/* create/update window and set position + size */
if (!nk_begin(ctx, "Canvas", nk_rect(x, y, width, height), NK_WINDOW_NO_SCROLLBAR|flags))
    return nk_false;

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_vec2(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4050](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050) · [canvas.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26d1a063be19cc6d"></a>
## `nk_vec2i`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_vec2i ( int x , int y )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_vec2i(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa456cd26b908126"></a>
## `nk_vec2iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xy` | `const int *` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_vec2iv ( const int * xy )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_vec2iv(xy := input_xy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90960ed95cbdea23"></a>
## `nk_vec2v`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xy` | `const float *` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_vec2v ( const float * xy )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_vec2v(xy := input_xy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4052](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7137042199abccbc"></a>
## `nk_widget`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct nk_rect *` | Parameter of the source C declaration. |
| `arg2` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API enum nk_widget_layout_states nk_widget ( struct nk_rect * , const struct nk_context * )
```

**Native result:** `enum nk_widget_layout_states`.

**Upstream usage excerpt:**

```c
    /* allocate the complete window space for drawing */
    {
        struct nk_rect total_space;
        total_space = nk_window_get_content_region(ctx);
        nk_layout_row_dynamic(ctx, total_space.h, 1);
        nk_widget(&total_space, ctx);
        canvas->painter = nk_window_get_canvas(ctx);
    }

    return nk_true;
}

static void
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_widget(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3325](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3325) · [canvas.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f82a5e7873553b85"></a>
## `nk_widget_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API struct nk_rect nk_widget_bounds ( const struct nk_context * )
```

**Native result:** `struct nk_rect`.

**Upstream usage excerpt:**

```c
static float delay_timer = 0.0;
static nk_bool clicked = nk_false;

/* menu contextual */
nk_layout_row_static(ctx, 30, 160, 1);
bounds = nk_widget_bounds(ctx);
nk_label(ctx, "Right click me for menu", NK_TEXT_LEFT);

if (nk_contextual_begin(ctx, 0, nk_vec2(100, 300), bounds)) {
    static size_t prog = 40;
    static int slider = 10;

    nk_layout_row_dynamic(ctx, 25, 1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_widget_bounds(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3327](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3327) · [overview.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L810)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7e593afa9f63654c"></a>
## `nk_widget_disable_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_widget_disable_begin ( struct nk_context * ctx )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_checkbox_label(ctx, "Disable widgets", &disable_widgets);
    nk_tree_pop(ctx);
}

if (disable_widgets)
	nk_widget_disable_begin(ctx);

if (nk_tree_push(ctx, NK_TREE_TAB, "Widgets", NK_MINIMIZED))
{
    enum options {A,B,C};
    static nk_bool checkbox_left_text_left;
    static nk_bool checkbox_centered_text_right;
    static nk_bool checkbox_right_text_right;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_widget_disable_begin(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3336](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3336) · [overview.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L165)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e227fafbaafc8ad"></a>
## `nk_widget_disable_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API void nk_widget_disable_end ( struct nk_context * ctx )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
    nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);

    nk_widget_disable_begin(ctx);
    nk_link_label(ctx, "Disabled link", NK_TEXT_LEFT);
    nk_widget_disable_end(ctx);
    nk_tree_pop(ctx);
}

if (nk_tree_push(ctx, NK_TREE_NODE, "Button", NK_MINIMIZED))
{
    /* Buttons Widgets */
    nk_layout_row_static(ctx, 30, 100, 3);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_widget_disable_end(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3337](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3337) · [overview.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6257222150e73413"></a>
## `nk_widget_has_mouse_click_down`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |
| `down` | `nk_bool` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_widget_has_mouse_click_down ( const struct nk_context * , enum nk_buttons , nk_bool down )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_has_mouse_click_down(arg1 := input_arg1; arg2 := input_arg2; down := input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3334](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e1a3889ec7cf8385"></a>
## `nk_widget_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API float nk_widget_height ( const struct nk_context * )
```

**Native result:** `float`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_height(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3331](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3331)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ea49e098da3ca97"></a>
## `nk_widget_is_hovered`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_widget_is_hovered ( const struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_is_hovered(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3332](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3332)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10b6a923c4fc0907"></a>
## `nk_widget_is_mouse_clicked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |
| `arg2` | `enum nk_buttons` | Parameter of the source C declaration. |

```c
NK_API nk_bool nk_widget_is_mouse_clicked ( const struct nk_context * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_is_mouse_clicked(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3333](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38b1d80646c68ca9"></a>
## `nk_widget_position`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_widget_position ( const struct nk_context * )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_position(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3328](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c324c5388a17c3c"></a>
## `nk_widget_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API struct nk_vec2 nk_widget_size ( const struct nk_context * )
```

**Native result:** `struct nk_vec2`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_size(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3329](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a690eca7f174f7ec"></a>
## `nk_widget_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct nk_context *` | Parameter of the source C declaration. |

```c
NK_API float nk_widget_width ( const struct nk_context * )
```

**Native result:** `float`.

**Call shape:**

```lm2
ui\nuklear\nk_widget_width(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3330](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3330)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81682c171170f2e5"></a>
## `nk_window_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to close |

```c
NK_API void nk_window_close ( struct nk_context * ctx , const char * name )
```

# # nk_window_close Closes a window and marks it for being freed at the end of the frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_close(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2071) · [nuklear.h:2084](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)


<a id="method-capi_01b1405ed6a0267e"></a>
## `nk_window_collapse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to close |
| `state` | `enum nk_collapse_states` | [in] \| value out of nk_collapse_states section |

```c
NK_API void nk_window_collapse ( struct nk_context * ctx , const char * name , enum nk_collapse_states state )
```

# # nk_window_collapse Updates collapse state of a window with given name ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_collapse(ctx := input_ctx; name := input_name; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2086) · [nuklear.h:2100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)


<a id="method-capi_b3372cc955e56e13"></a>
## `nk_window_collapse_if`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to either collapse or maximize |
| `state` | `enum nk_collapse_states` | [in] \| value out of nk_collapse_states section the window should be put into |
| `cond` | `int` | [in] \| condition that has to be met to actually commit the collapse state change |

```c
NK_API void nk_window_collapse_if ( struct nk_context * ctx , const char * name , enum nk_collapse_states state , int cond )
```

# # nk_window_collapse_if Updates collapse state of a window with given name if given condition is met ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_collapse_if(ctx := input_ctx; name := input_name; state := input_state; cond := input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2102) · [nuklear.h:2117](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)


<a id="method-capi_39b2c246ebed4243"></a>
## `nk_window_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Window identifier |

```c
NK_API struct nk_window * nk_window_find ( const struct nk_context * ctx , const char * name )
```

# # nk_window_find Finds and returns a window from passed name

```c
struct nk_window *nk_window_find(struct nk_context *ctx, const char *name);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** a `nk_window` struct pointing to the identified window or NULL if
no window with the given name was found

**Call shape:**

```lm2
ui\nuklear\nk_window_find(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1600) · [nuklear.h:1616](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)


<a id="method-capi_e626cb3cee8535f9"></a>
## `nk_window_get_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_rect nk_window_get_bounds ( const struct nk_context * ctx )
```

# # nk_window_get_bounds

**Result:** a rectangle with screen position and size of the currently processed window

a `nk_rect` struct with window upper left window position and size

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
struct nk_rect nk_window_get_bounds(const struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Upstream usage excerpt:**

```c
        it = it->next;
    }
}

/* contextual menu */
if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
    const char *grid_option[] = {"Show Grid", "Hide Grid"};
    nk_layout_row_dynamic(ctx, 25, 1);
    if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
        node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                nk_rgb(255, 255, 255), 1, 2);
    if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
        nodedit->show_grid = !nodedit->show_grid;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_window_get_bounds(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1618](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1618) · [nuklear.h:1635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1635) · [node_editor.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L320)


<a id="method-capi_11c04f70d2b9ff7c"></a>
## `nk_window_get_canvas`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_command_buffer * nk_window_get_canvas ( const struct nk_context * ctx )
```

# # nk_window_get_canvas

**Result:** the draw command buffer. Can be used to draw custom widgets
a pointer to window internal `nk_command_buffer` struct used as
drawing canvas. Can be used to do custom drawing.

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`
warning: Do not keep the returned command buffer pointer around it is only valid until `nk_end`

```c
struct nk_command_buffer* nk_window_get_canvas(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Upstream usage excerpt:**

```c
    {
        struct nk_rect total_space;
        total_space = nk_window_get_content_region(ctx);
        nk_layout_row_dynamic(ctx, total_space.h, 1);
        nk_widget(&total_space, ctx);
        canvas->painter = nk_window_get_canvas(ctx);
    }

    return nk_true;
}

static void
canvas_end(struct nk_context *ctx, struct nk_canvas *canvas)
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_window_get_canvas(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1816](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1816) · [nuklear.h:1833](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1833) · [canvas.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L33)


<a id="method-capi_2ff381b020e1590f"></a>
## `nk_window_get_content_region`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_rect nk_window_get_content_region ( const struct nk_context * ctx )
```

# # nk_window_get_content_region

**Result:** the position and size of the currently visible and non-clipped space
inside the currently processed window.

`nk_rect` struct with screen position and size (no scrollbar offset)
of the visible space inside the current window

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

```c
struct nk_rect nk_window_get_content_region(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Upstream usage excerpt:**

```c
        return nk_false;

    /* allocate the complete window space for drawing */
    {
        struct nk_rect total_space;
        total_space = nk_window_get_content_region(ctx);
        nk_layout_row_dynamic(ctx, total_space.h, 1);
        nk_widget(&total_space, ctx);
        canvas->painter = nk_window_get_canvas(ctx);
    }

    return nk_true;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_window_get_content_region(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1733](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1733) · [nuklear.h:1752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752) · [canvas.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L30)


<a id="method-capi_9cc8bcbc39b46d05"></a>
## `nk_window_get_content_region_max`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_vec2 nk_window_get_content_region_max ( const struct nk_context * ctx )
```

# # nk_window_get_content_region_max

**Result:** the lower right screen position of the currently visible and
non-clipped space inside the currently processed window.

`nk_vec2` struct with lower right screen position (no scrollbar offset)
of the visible space inside the current window

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

```c
struct nk_vec2 nk_window_get_content_region_max(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_content_region_max(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1775](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1775) · [nuklear.h:1794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)


<a id="method-capi_f57870da2e627d6c"></a>
## `nk_window_get_content_region_min`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct  returns `nk_vec2` struct with  upper left screen position (no scrollbar offset) of the visible space inside the current window |

```c
NK_API struct nk_vec2 nk_window_get_content_region_min ( const struct nk_context * ctx )
```

# # nk_window_get_content_region_min

**Result:** the upper left position of the currently visible and non-clipped
space inside the currently processed window.

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

```c
struct nk_vec2 nk_window_get_content_region_min(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_content_region_min(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1754](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1754) · [nuklear.h:1773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)


<a id="method-capi_cf18c435182968e4"></a>
## `nk_window_get_content_region_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_vec2 nk_window_get_content_region_size ( const struct nk_context * ctx )
```

# # nk_window_get_content_region_size

**Result:** the size of the currently visible and non-clipped space inside the
currently processed window

`nk_vec2` struct with size the visible space inside the current window

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

```c
struct nk_vec2 nk_window_get_content_region_size(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_content_region_size(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1796) · [nuklear.h:1814](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1814)


<a id="method-capi_bdfa85cb93b0793e"></a>
## `nk_window_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API float nk_window_get_height ( const struct nk_context * ctx )
```

# # nk_window_get_height

**Result:** the height of the currently processed window.

the current window height

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
float nk_window_get_height(const struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_height(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1693](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1693) · [nuklear.h:1710](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)


<a id="method-capi_c526e77ab4497639"></a>
## `nk_window_get_panel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_panel * nk_window_get_panel ( const struct nk_context * ctx )
```

# # nk_window_get_panel

**Result:** the underlying panel which contains all processing state of the current window.

a pointer to window internal `nk_panel` state.

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

warning: Do not keep the returned panel pointer around, it is only valid until `nk_end`.

```c
struct nk_panel* nk_window_get_panel(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Upstream usage excerpt:**

```c
/* execute node window */
if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
{
    /* always have last selected node on top */

    node = nk_window_get_panel(ctx);
    if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
        (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
        nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
        nodedit->end != it)
    {
        updated = it;
    }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_window_get_panel(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1712](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1712) · [nuklear.h:1731](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1731) · [node_editor.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L196)


<a id="method-capi_7b960735a66dcc12"></a>
## `nk_window_get_position`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_vec2 nk_window_get_position ( const struct nk_context * ctx )
```

# # nk_window_get_position

**Result:** the position of the currently processed window.

a `nk_vec2` struct with window upper left position

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
struct nk_vec2 nk_window_get_position(const struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_position(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1637](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1637) · [nuklear.h:1654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1654)


<a id="method-capi_bca3f8c9d8469224"></a>
## `nk_window_get_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `offset_x` | `nk_uint *` | [in] \| A pointer to the x offset output (or NULL to ignore) |
| `offset_y` | `nk_uint *` | [in] \| A pointer to the y offset output (or NULL to ignore) |

```c
NK_API void nk_window_get_scroll ( const struct nk_context * ctx , nk_uint * offset_x , nk_uint * offset_y )
```

# # nk_window_get_scroll Gets the scroll offset for the current window

**Native result:** `void`.

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

```c
void nk_window_get_scroll(struct nk_context *ctx, nk_uint *offset_x, nk_uint *offset_y);
```

Parameter    | Description
-------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_scroll(ctx := input_ctx; offset_x := input_offset_x; offset_y := input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1835) · [nuklear.h:1851](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1851)


<a id="method-capi_101be88a5c4fdcf0"></a>
## `nk_window_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API struct nk_vec2 nk_window_get_size ( const struct nk_context * ctx )
```

# # nk_window_get_size

**Result:** the size with width and height of the currently processed window.

a `nk_vec2` struct with window width and height

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
struct nk_vec2 nk_window_get_size(const struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_size(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1656](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1656) · [nuklear.h:1673](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1673)


<a id="method-capi_7bec1053f7d2c881"></a>
## `nk_window_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API float nk_window_get_width ( const struct nk_context * ctx )
```

nk_window_get_width

**Result:** the width of the currently processed window.

the current window width

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
float nk_window_get_width(const struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_get_width(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1675](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1675) · [nuklear.h:1691](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)


<a id="method-capi_22bbcc1e9c6fa228"></a>
## `nk_window_has_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API nk_bool nk_window_has_focus ( const struct nk_context * ctx )
```

# # nk_window_has_focus

**Result:** if the currently processed window is currently active
`false(0)` if current window is not active or `true(1)` if it is

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
nk_bool nk_window_has_focus(const struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_has_focus(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1853](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1853) · [nuklear.h:1869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)


<a id="method-capi_14f0c6c51a7d24c8"></a>
## `nk_window_is_active`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of window you want to check if it is active |

```c
NK_API nk_bool nk_window_is_active ( const struct nk_context * ctx , const char * name )
```

# # nk_window_is_active Same as nk_window_has_focus for some reason ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if current window is active or `false(0)` window not found or not active

**Call shape:**

```lm2
ui\nuklear\nk_window_is_active(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1941) · [nuklear.h:1955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)


<a id="method-capi_c15626a7b4bdf484"></a>
## `nk_window_is_any_hovered`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API nk_bool nk_window_is_any_hovered ( const struct nk_context * ctx )
```

# # nk_window_is_any_hovered

**Result:** if the any window is being hovered
```c
nk_bool nk_window_is_any_hovered(struct nk_context*);
```

Parameter   | Description
------------|-----------------------------------------------------------
`true(1)` if any window is hovered or `false(0)` otherwise

**Call shape:**

```lm2
ui\nuklear\nk_window_is_any_hovered(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1957) · [nuklear.h:1970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)


<a id="method-capi_76a3eaa3ba1ebda7"></a>
## `nk_window_is_closed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of window you want to check if it is closed |

```c
NK_API nk_bool nk_window_is_closed ( const struct nk_context * ctx , const char * name )
```

# # nk_window_is_closed

**Result:** if the window with given name was closed by calling `nk_close`
```c
nk_bool nk_window_is_closed(struct nk_context *ctx, const char *name);
```

Parameter   | Description
------------|-----------------------------------------------------------
`true(1)` if current window was closed or `false(0)` window not found or not closed

**Upstream usage excerpt:**

```c
            nodedit->scrolling.x += in->mouse.delta.x;
            nodedit->scrolling.y += in->mouse.delta.y;
        }
    }
    nk_end(ctx);
    return !nk_window_is_closed(ctx, "NodeEdit");
}

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

**Call shape:**

```lm2
ui\nuklear\nk_window_is_closed(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1907) · [nuklear.h:1922](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922) · [node_editor.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L341)


<a id="method-capi_46cda6dda97548c5"></a>
## `nk_window_is_collapsed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of window you want to check if it is collapsed |

```c
NK_API nk_bool nk_window_is_collapsed ( const struct nk_context * ctx , const char * name )
```

# # nk_window_is_collapsed

**Result:** if the window with given name is currently minimized/collapsed
```c
nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
```

Parameter   | Description
------------|-----------------------------------------------------------
`true(1)` if current window is minimized and `false(0)` if window not
found or is not minimized

**Call shape:**

```lm2
ui\nuklear\nk_window_is_collapsed(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1889) · [nuklear.h:1905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)


<a id="method-capi_a5c0017a31a4ea13"></a>
## `nk_window_is_hidden`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of window you want to check if it is hidden |

```c
NK_API nk_bool nk_window_is_hidden ( const struct nk_context * ctx , const char * name )
```

# # nk_window_is_hidden

**Result:** if the window with given name is hidden
```c
nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
```

Parameter   | Description
------------|-----------------------------------------------------------
`true(1)` if current window is hidden or `false(0)` window not found or visible

**Call shape:**

```lm2
ui\nuklear\nk_window_is_hidden(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1924) · [nuklear.h:1939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)


<a id="method-capi_d1653c6c04ea3c32"></a>
## `nk_window_is_hovered`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |

```c
NK_API nk_bool nk_window_is_hovered ( const struct nk_context * ctx )
```

# # nk_window_is_hovered Return if the current window is being hovered

**Result:** `true(1)` if current window is hovered or `false(0)` otherwise

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

```c
nk_bool nk_window_is_hovered(struct nk_context *ctx);
```

Parameter   | Description
------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_is_hovered(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1871) · [nuklear.h:1887](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)


<a id="method-capi_a3e72a3af5d11adc"></a>
## `nk_window_set_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to modify both position and size |
| `bounds` | `struct nk_rect` | [in] \| Must point to a `nk_rect` struct with the new position and size |

```c
NK_API void nk_window_set_bounds ( struct nk_context * ctx , const char * name , struct nk_rect bounds )
```

# # nk_window_set_bounds Updates position and size of window with passed in name ```c void nk_window_set_bounds(struct nk_context*, const char *name, struct nk_rect bounds); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_set_bounds(ctx := input_ctx; name := input_name; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1990](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1990) · [nuklear.h:2004](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2004)


<a id="method-capi_8ffda1c85d951b9d"></a>
## `nk_window_set_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to set focus on |

```c
NK_API void nk_window_set_focus ( struct nk_context * ctx , const char * name )
```

# # nk_window_set_focus Sets the window with given name as active ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_set_focus(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2038) · [nuklear.h:2051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)


<a id="method-capi_ea9cbae9607ba08c"></a>
## `nk_window_set_position`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to modify both position |
| `pos` | `struct nk_vec2` | [in] \| Must point to a `nk_vec2` struct with the new position |

```c
NK_API void nk_window_set_position ( struct nk_context * ctx , const char * name , struct nk_vec2 pos )
```

# # nk_window_set_position Updates position of window with passed name ```c void nk_window_set_position(struct nk_context*, const char *name, struct nk_vec2 pos); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_set_position(ctx := input_ctx; name := input_name; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2006](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2006) · [nuklear.h:2020](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2020)


<a id="method-capi_493d51c4b21bc0a8"></a>
## `nk_window_set_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `offset_x` | `nk_uint` | [in] \| The x offset to scroll to |
| `offset_y` | `nk_uint` | [in] \| The y offset to scroll to |

```c
NK_API void nk_window_set_scroll ( struct nk_context * ctx , nk_uint offset_x , nk_uint offset_y )
```

# # nk_window_set_scroll Sets the scroll offset for the current window

**Native result:** `void`.

warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

```c
void nk_window_set_scroll(struct nk_context *ctx, nk_uint offset_x, nk_uint offset_y);
```

Parameter    | Description
-------------|-----------------------------------------------------------

**Call shape:**

```lm2
ui\nuklear\nk_window_set_scroll(ctx := input_ctx; offset_x := input_offset_x; offset_y := input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2053) · [nuklear.h:2069](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2069)


<a id="method-capi_01ccb98dda8c1abc"></a>
## `nk_window_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to modify both window size |
| `size` | `struct nk_vec2` | [in] \| Must point to a `nk_vec2` struct with new window size |

```c
NK_API void nk_window_set_size ( struct nk_context * ctx , const char * name , struct nk_vec2 size )
```

# # nk_window_set_size Updates size of window with passed in name ```c void nk_window_set_size(struct nk_context*, const char *name, struct nk_vec2); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_set_size(ctx := input_ctx; name := input_name; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2022) · [nuklear.h:2036](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2036)


<a id="method-capi_025f17053cb97ace"></a>
## `nk_window_show`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to either collapse or maximize |
| `state` | `enum nk_show_states` | [in] \| state with either visible or hidden to modify the window with |

```c
NK_API void nk_window_show ( struct nk_context * ctx , const char * name , enum nk_show_states state )
```

# # nk_window_show updates visibility state of a window with given name ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_show(ctx := input_ctx; name := input_name; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2119) · [nuklear.h:2132](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)


<a id="method-capi_5d38556863a2f341"></a>
## `nk_window_show_if`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct nk_context *` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const char *` | [in] \| Identifier of the window to either hide or show |
| `state` | `enum nk_show_states` | [in] \| state with either visible or hidden to modify the window with |
| `cond` | `int` | [in] \| condition that has to be met to actually commit the visibility state change |

```c
NK_API void nk_window_show_if ( struct nk_context * ctx , const char * name , enum nk_show_states state , int cond )
```

# # nk_window_show_if Updates visibility state of a window with given name if a given condition is met ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\nuklear\nk_window_show_if(ctx := input_ctx; name := input_name; state := input_state; cond := input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2134](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2134) · [nuklear.h:2149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)
