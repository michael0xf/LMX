# graphics:nuklear — method reference

Pinned source version: `v4.13.4`. License: MIT OR Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_4751e2be561dd940"></a>
## `nk__begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `@const_struct_nk_command`.

```c
NK_API const struct nk_command * nk__begin ( struct nk_context * )
```

Returns a draw command list iterator to iterate all draw commands accumulated over one frame.

```c
const struct nk_command* nk__begin(struct nk_context*);
```

**Result:** draw command pointer pointing to the first command inside the draw command list

**Call shape [`nk__begin`](../ui.lm2#L8780):**

```lm2
ui\nuklear\nk__begin(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1226](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1226) · [nuklear.h:1239](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_0a5c906e0133d699"></a>
## `nk__draw_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

**LMX result type:** `@const_struct_nk_draw_command`.

```c
NK_API const struct nk_draw_command * nk__draw_begin ( const struct nk_context * , const struct nk_buffer * )
```

Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer

```c
const struct nk_draw_command* nk__draw_begin(const struct nk_context*, const struct nk_buffer*);
```

**Result:** vertex draw command pointer pointing to the first command inside the vertex draw command buffer

**Call shape [`nk__draw_begin`](../ui.lm2#L2229):**

```lm2
ui\nuklear\nk__draw_begin(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1301](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1301) · [nuklear.h:1314](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1314) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_090abb47290cb244"></a>
## `nk__draw_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | [in] Must point to an previously initialized `nk_context` struct at the end of a frame |
| `arg2` | `@const_struct_nk_buffer` | [in] Must point to an previously by `nk_convert` filled out vertex draw command buffer |

**LMX result type:** `@const_struct_nk_draw_command`.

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

**Call shape [`nk__draw_end`](../ui.lm2#L2242):**

```lm2
ui\nuklear\nk__draw_end(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1316](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1316) · [nuklear.h:1333](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1333) · [nuklear.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1327) · [nuklear.h:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1328)


<a id="method-capi_c66e3e7d0f41a2f9"></a>
## `nk__draw_list_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `arg2` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

**LMX result type:** `@const_struct_nk_draw_command`.

```c
NK_API const struct nk_draw_command * nk__draw_list_begin ( const struct nk_draw_list * , const struct nk_buffer * )
```

drawing

**Native result:** `const struct nk_draw_command *`.

**Call shape [`nk__draw_list_begin`](../ui.lm2#L2416):**

```lm2
ui\nuklear\nk__draw_list_begin(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5094](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5094) · [nuklear.h:5096](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5096) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_fe1690feace5f35e"></a>
## `nk__draw_list_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `arg2` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

**LMX result type:** `@const_struct_nk_draw_command`.

```c
NK_API const struct nk_draw_command * nk__draw_list_end ( const struct nk_draw_list * , const struct nk_buffer * )
```

**Native result:** `const struct nk_draw_command *`.

**Call shape [`nk__draw_list_end`](../ui.lm2#L2424):**

```lm2
ui\nuklear\nk__draw_list_end(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5098](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5098) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_a4f45640f3264e72"></a>
## `nk__draw_list_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_draw_command` | One draw batch: number of index elements to render, screen clipping rectangle and texture handle, with optional application user data. |
| `arg2` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `arg3` | `@const_struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |

**LMX result type:** `@const_struct_nk_draw_command`.

```c
NK_API const struct nk_draw_command * nk__draw_list_next ( const struct nk_draw_command * , const struct nk_buffer * , const struct nk_draw_list * )
```

**Native result:** `const struct nk_draw_command *`.

**Call shape [`nk__draw_list_next`](../ui.lm2#L2401):**

```lm2
ui\nuklear\nk__draw_list_next(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5097](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5097) · [nuklear.h:5056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5056) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_3dd132601429835f"></a>
## `nk__draw_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_draw_command` | [in] Current converted draw command previously obtained from nk__draw_begin or nk__draw_next; iteration continues from this command. |
| `arg2` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `arg3` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `@const_struct_nk_draw_command`.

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

**Call shape [`nk__draw_next`](../ui.lm2#L2384):**

```lm2
ui\nuklear\nk__draw_next(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1335](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1335) · [nuklear.h:1352](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1352) · [nuklear.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1345) · [nuklear.h:11184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L11184) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_e1d2945d4acfb543"></a>
## `nk__next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_command` | [in] Current drawing command previously obtained from nk__begin or nk__next; iteration continues from this command. |

**LMX result type:** `@const_struct_nk_command`.

```c
NK_API const struct nk_command * nk__next ( struct nk_context * , const struct nk_command * )
```

Returns draw command pointer pointing to the next command inside the draw command list

```c
const struct nk_command* nk__next(struct nk_context*, const struct nk_command*);
```

**Result:** draw command pointer pointing to the next command inside the draw command list

**Call shape [`nk__next`](../ui.lm2#L6341):**

```lm2
ui\nuklear\nk__next(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1241](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1241) · [nuklear.h:1254](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1250) · [nuklear.h:19924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L19924)


<a id="method-capi_1781e192a863ac77"></a>
## `nk_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `title` | `const_char_ptr` | [in] \| Window title and identifier. Needs to be persistent over frames to identify the window |
| `bounds` | `struct_nk_rect` | [in] \| Initial position and window size. However if you do not define `NK_WINDOW_SCALABLE` or `NK_WINDOW_MOVABLE` you can set window position and size every frame |
| `flags` | `nk_flags` | [in] \| Window flags defined in the nk_panel_flags section with a number of different window behaviors |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_begin`](../ui.lm2#L4929):**

```lm2
ui\nuklear\nk_begin(input_ctx input_title input_bounds input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1539](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1539) · [nuklear.h:1559](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559) · [calculator.c:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L5)


<a id="method-capi_401c05d6bc0b40fc"></a>
## `nk_begin_titled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Window identifier. Needs to be persistent over frames to identify the window |
| `title` | `const_char_ptr` | [in] \| Window title displayed inside header if flag `NK_WINDOW_TITLE` or either `NK_WINDOW_CLOSABLE` or `NK_WINDOW_MINIMIZED` was set |
| `bounds` | `struct_nk_rect` | [in] \| Initial position and window size. However if you do not define `NK_WINDOW_SCALABLE` or `NK_WINDOW_MOVABLE` you can set window position and size every frame |
| `flags` | `nk_flags` | [in] \| Window flags defined in the nk_panel_flags section with a number of different window behaviors |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_begin_titled`](../ui.lm2#L3485):**

```lm2
ui\nuklear\nk_begin_titled(input_ctx input_name input_title input_bounds input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1561](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1561) · [nuklear.h:1582](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)


<a id="method-capi_e76474596bd4cfc3"></a>
## `nk_buffer_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

```c
NK_API void nk_buffer_clear ( struct nk_buffer * )
```

**Native result:** `void`.

**Call shape [`nk_buffer_clear`](../ui.lm2#L8709):**

```lm2
ui\nuklear\nk_buffer_clear(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_62b3da4a532fcdc9"></a>
## `nk_buffer_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

```c
NK_API void nk_buffer_free ( struct nk_buffer * )
```

**Native result:** `void`.

**Call shape [`nk_buffer_free`](../ui.lm2#L8715):**

```lm2
ui\nuklear\nk_buffer_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_99edc7a4026c9623"></a>
## `nk_buffer_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_memory_status` | — |
| `arg2` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

```c
NK_API void nk_buffer_info ( struct nk_memory_status * , const struct nk_buffer * )
```

**Native result:** `void`.

**Call shape [`nk_buffer_info`](../ui.lm2#L7748):**

```lm2
ui\nuklear\nk_buffer_info(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_02a7b11c0ca4fdf3"></a>
## `nk_buffer_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `arg2` | `@const_struct_nk_allocator` | Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them. |
| `size` | `nk_size` | — |

```c
NK_API void nk_buffer_init ( struct nk_buffer * , const struct nk_allocator * , nk_size size )
```

**Native result:** `void`.

**Call shape [`nk_buffer_init`](../ui.lm2#L3010):**

```lm2
ui\nuklear\nk_buffer_init(input_arg1 input_arg2 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445) · [nuklear.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L512)


<a id="method-capi_5896db6b37bc2a1c"></a>
## `nk_buffer_init_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

```c
NK_API void nk_buffer_init_default ( struct nk_buffer * )
```

**Native result:** `void`.

**Call shape [`nk_buffer_init_default`](../ui.lm2#L8721):**

```lm2
ui\nuklear\nk_buffer_init_default(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4458](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_46ccd7f699686cfc"></a>
## `nk_buffer_init_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `memory` | `@` | — |
| `size` | `nk_size` | — |

```c
NK_API void nk_buffer_init_fixed ( struct nk_buffer * , void * memory , nk_size size )
```

**Native result:** `void`.

**Call shape [`nk_buffer_init_fixed`](../ui.lm2#L2995):**

```lm2
ui\nuklear\nk_buffer_init_fixed(input_arg1 input_memory input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_89300d788921dd2e"></a>
## `nk_buffer_mark`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `type` | `enum_nk_buffer_allocation_type` | — |

```c
NK_API void nk_buffer_mark ( struct nk_buffer * , enum nk_buffer_allocation_type type )
```

**Native result:** `void`.

**Call shape [`nk_buffer_mark`](../ui.lm2#L2956):**

```lm2
ui\nuklear\nk_buffer_mark(input_arg1 input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_13e4844b579162fe"></a>
## `nk_buffer_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

**LMX result type:** `@`.

```c
NK_API void * nk_buffer_memory ( struct nk_buffer * )
```

**Native result:** `void *`.

**Call shape [`nk_buffer_memory`](../ui.lm2#L8700):**

```lm2
ui\nuklear\nk_buffer_memory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_64ee602cbaa3f5d6"></a>
## `nk_buffer_memory_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

**LMX result type:** `const_void_ptr`.

```c
NK_API const void * nk_buffer_memory_const ( const struct nk_buffer * )
```

**Native result:** `const void *`.

**Call shape [`nk_buffer_memory_const`](../ui.lm2#L8402):**

```lm2
ui\nuklear\nk_buffer_memory_const(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_fea6a344238ea4a7"></a>
## `nk_buffer_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `type` | `enum_nk_buffer_allocation_type` | — |
| `memory` | `const_void_ptr` | — |
| `size` | `nk_size` | — |
| `align` | `nk_size` | — |

```c
NK_API void nk_buffer_push ( struct nk_buffer * , enum nk_buffer_allocation_type type , const void * memory , nk_size size , nk_size align )
```

**Native result:** `void`.

**Call shape [`nk_buffer_push`](../ui.lm2#L2981):**

```lm2
ui\nuklear\nk_buffer_push(input_arg1 input_type input_memory input_size input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_73b1e58aecc9daae"></a>
## `nk_buffer_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `type` | `enum_nk_buffer_allocation_type` | — |

```c
NK_API void nk_buffer_reset ( struct nk_buffer * , enum nk_buffer_allocation_type type )
```

**Native result:** `void`.

**Call shape [`nk_buffer_reset`](../ui.lm2#L2963):**

```lm2
ui\nuklear\nk_buffer_reset(input_arg1 input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4465](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_e0d237b60e208c44"></a>
## `nk_buffer_total`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |

**LMX result type:** `nk_size`.

```c
NK_API nk_size nk_buffer_total ( const struct nk_buffer * )
```

**Native result:** `nk_size`.

**Call shape [`nk_buffer_total`](../ui.lm2#L8412):**

```lm2
ui\nuklear\nk_buffer_total(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_b2aadb8d339da16d"></a>
## `nk_button_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_button_color`](../ui.lm2#L6815):**

```lm2
ui\nuklear\nk_button_color(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3407](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3407) · [node_editor.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L207) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_669a3ac3f8f755da"></a>
## `nk_button_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_image ( struct nk_context * , struct nk_image img )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_image`](../ui.lm2#L6902):**

```lm2
ui\nuklear\nk_button_image(input_arg1 input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3409](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3409) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_d2ca9534610702bb"></a>
## `nk_button_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_image_label ( struct nk_context * , struct nk_image img , const char * , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_image_label`](../ui.lm2#L7070):**

```lm2
ui\nuklear\nk_button_image_label(input_arg1 input_img input_arg3 input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3412](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3412) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_a53d326aed207009"></a>
## `nk_button_image_label_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg4` | `const_char_ptr` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_image_label_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img , const char * , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_image_label_styled`](../ui.lm2#L6465):**

```lm2
ui\nuklear\nk_button_image_label_styled(input_arg1 input_arg2 input_img input_arg4 input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3420](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3420) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_dd62c03b54494562"></a>
## `nk_button_image_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_image_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_image_styled`](../ui.lm2#L6505):**

```lm2
ui\nuklear\nk_button_image_styled(input_arg1 input_arg2 input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3417](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3417) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_0a79b53754dffbc6"></a>
## `nk_button_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_image_text ( struct nk_context * , struct nk_image img , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_image_text`](../ui.lm2#L6971):**

```lm2
ui\nuklear\nk_button_image_text(input_arg1 input_img input_arg3 input_arg4 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3413](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3413) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_f1ee757b274b5182"></a>
## `nk_button_image_text_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg4` | `const_char_ptr` | — |
| `arg5` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_image_text_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_image_text_styled`](../ui.lm2#L6488):**

```lm2
ui\nuklear\nk_button_image_text_styled(input_arg1 input_arg2 input_img input_arg4 input_arg5 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3421](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3421) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_5540182530b783ad"></a>
## `nk_button_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_button_label`](../ui.lm2#L3420):**

```lm2
ui\nuklear\nk_button_label(input_arg1 input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3406](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3406) · [calculator.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L27) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8a49bda552f27b8d"></a>
## `nk_button_label_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `title` | `const_char_ptr` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_label_styled ( struct nk_context * , const struct nk_style_button * , const char * title )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_label_styled`](../ui.lm2#L6369):**

```lm2
ui\nuklear\nk_button_label_styled(input_arg1 input_arg2 input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3415](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3415) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175)


<a id="method-capi_d2e8a8b76dcd5aee"></a>
## `nk_button_pop_behavior`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_pop_behavior ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_pop_behavior`](../ui.lm2#L8732):**

```lm2
ui\nuklear\nk_button_pop_behavior(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3424](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3424) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_29170fb70026f651"></a>
## `nk_button_push_behavior`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_button_behavior` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_push_behavior ( struct nk_context * , enum nk_button_behavior )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_push_behavior`](../ui.lm2#L5100):**

```lm2
ui\nuklear\nk_button_push_behavior(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3423](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3423) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_42dd631e3aa3ca11"></a>
## `nk_button_set_behavior`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_button_behavior` | — |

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

**Call shape [`nk_button_set_behavior`](../ui.lm2#L5111):**

```lm2
ui\nuklear\nk_button_set_behavior(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3422](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3422) · [overview.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L222) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_190b7df37937f621"></a>
## `nk_button_symbol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_button_symbol`](../ui.lm2#L5339):**

```lm2
ui\nuklear\nk_button_symbol(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3408](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3408) · [overview.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L229) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6116f36634073d55"></a>
## `nk_button_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_button_symbol_label`](../ui.lm2#L5481):**

```lm2
ui\nuklear\nk_button_symbol_label(input_arg1 input_arg2 input_arg3 input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3410](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3410) · [overview.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L252) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_385de5a965399f1b"></a>
## `nk_button_symbol_label_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `style` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `symbol` | `enum_nk_symbol_type` | — |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_symbol_label_styled ( struct nk_context * ctx , const struct nk_style_button * style , enum nk_symbol_type symbol , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_symbol_label_styled`](../ui.lm2#L6428):**

```lm2
ui\nuklear\nk_button_symbol_label_styled(input_ctx input_style input_symbol input_title input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3419](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3419) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175)


<a id="method-capi_e27ea3ac1b836cde"></a>
## `nk_button_symbol_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `arg3` | `enum_nk_symbol_type` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_symbol_styled ( struct nk_context * , const struct nk_style_button * , enum nk_symbol_type )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_symbol_styled`](../ui.lm2#L6444):**

```lm2
ui\nuklear\nk_button_symbol_styled(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3416](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3416) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175)


<a id="method-capi_f84ab1d01417d6ac"></a>
## `nk_button_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_symbol_text`](../ui.lm2#L5358):**

```lm2
ui\nuklear\nk_button_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3411](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3411) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ac6fe29bf7bb8123"></a>
## `nk_button_symbol_text_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `arg3` | `enum_nk_symbol_type` | — |
| `arg4` | `const_char_ptr` | — |
| `arg5` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_symbol_text_styled ( struct nk_context * , const struct nk_style_button * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_symbol_text_styled`](../ui.lm2#L6409):**

```lm2
ui\nuklear\nk_button_symbol_text_styled(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3418](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3418) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175)


<a id="method-capi_2d0fbf4f5f440f9f"></a>
## `nk_button_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_button_text`](../ui.lm2#L3802):**

```lm2
ui\nuklear\nk_button_text(input_arg1 input_title input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3405](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3405) · [calculator.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L35) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d097665d9fa6207d"></a>
## `nk_button_text_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_button` | Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_button_text_styled ( struct nk_context * , const struct nk_style_button * , const char * title , int len )
```

**Native result:** `nk_bool`.

**Call shape [`nk_button_text_styled`](../ui.lm2#L6387):**

```lm2
ui\nuklear\nk_button_text_styled(input_arg1 input_arg2 input_title input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3414](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3414) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5175)


<a id="method-capi_27bd45722d95311d"></a>
## `nk_chart_add_slot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_enum_nk_chart_type` | — |
| `count` | `int` | — |
| `min_value` | `float` | — |
| `max_value` | `float` | — |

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

**Call shape [`nk_chart_add_slot`](../ui.lm2#L5054):**

```lm2
ui\nuklear\nk_chart_add_slot(input_ctx input_arg2 input_count input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3768](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3768) · [overview.c:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L769) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_9b3316e9131ee8ee"></a>
## `nk_chart_add_slot_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_enum_nk_chart_type` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `active` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `count` | `int` | — |
| `min_value` | `float` | — |
| `max_value` | `float` | — |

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

**Call shape [`nk_chart_add_slot_colored`](../ui.lm2#L5075):**

```lm2
ui\nuklear\nk_chart_add_slot_colored(input_ctx input_arg2 input_arg3 input_active input_count input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3769](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3769) · [overview.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L783) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_865053a488ca5a0b"></a>
## `nk_chart_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_chart_type` | — |
| `num` | `int` | — |
| `min` | `float` | — |
| `max` | `float` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_chart_begin`](../ui.lm2#L5166):**

```lm2
ui\nuklear\nk_chart_begin(input_arg1 input_arg2 input_num input_min input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3766](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3766) · [overview.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L105) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_bed8b4f8030e3121"></a>
## `nk_chart_begin_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_chart_type` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `active` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `num` | `int` | — |
| `min` | `float` | — |
| `max` | `float` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_chart_begin_colored`](../ui.lm2#L5209):**

```lm2
ui\nuklear\nk_chart_begin_colored(input_arg1 input_arg2 input_arg3 input_active input_num input_min input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3767](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3767) · [overview.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L782) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4b2713901acb3abe"></a>
## `nk_chart_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_chart_end`](../ui.lm2#L8789):**

```lm2
ui\nuklear\nk_chart_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3772](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3772) · [overview.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L108) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_53730b20aa755b1a"></a>
## `nk_chart_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `float` | — |

**LMX result type:** `nk_flags`.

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

**Call shape [`nk_chart_push`](../ui.lm2#L5723):**

```lm2
ui\nuklear\nk_chart_push(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3770](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3770) · [overview.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L107) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_15f8311bae7e4048"></a>
## `nk_chart_push_slot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `float` | — |
| `arg3` | `int` | — |

**LMX result type:** `nk_flags`.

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

**Call shape [`nk_chart_push_slot`](../ui.lm2#L5850):**

```lm2
ui\nuklear\nk_chart_push_slot(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3771](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3771) · [overview.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L772) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2e0764138e52335d"></a>
## `nk_check_flags_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `flags` | `uint` | — |
| `value` | `uint` | — |

**LMX result type:** `uint`.

```c
NK_API unsigned nk_check_flags_label ( struct nk_context * , const char * , unsigned int flags , unsigned int value )
```

**Native result:** `unsigned`.

**Call shape [`nk_check_flags_label`](../ui.lm2#L5037):**

```lm2
ui\nuklear\nk_check_flags_label(input_arg1 input_arg2 input_flags input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3433](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3433) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_5033fc37e8d775d8"></a>
## `nk_check_flags_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `flags` | `uint` | — |
| `value` | `uint` | — |

**LMX result type:** `uint`.

```c
NK_API unsigned nk_check_flags_text ( struct nk_context * , const char * , int , unsigned int flags , unsigned int value )
```

**Native result:** `unsigned`.

**Call shape [`nk_check_flags_text`](../ui.lm2#L4398):**

```lm2
ui\nuklear\nk_check_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3434](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3434) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_b6445d88bd15ac1c"></a>
## `nk_check_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `active` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_check_label ( struct nk_context * , const char * , nk_bool active )
```

**Native result:** `nk_bool`.

**Call shape [`nk_check_label`](../ui.lm2#L4413):**

```lm2
ui\nuklear\nk_check_label(input_arg1 input_arg2 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3430](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3430) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_93f7f980e8f45c5d"></a>
## `nk_check_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `active` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_check_text ( struct nk_context * , const char * , int , nk_bool active )
```

**Native result:** `nk_bool`.

**Call shape [`nk_check_text`](../ui.lm2#L3907):**

```lm2
ui\nuklear\nk_check_text(input_arg1 input_arg2 input_arg3 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3431](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3431) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_0805e5b5f48be561"></a>
## `nk_check_text_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `active` | `nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_check_text_align ( struct nk_context * , const char * , int , nk_bool active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_check_text_align`](../ui.lm2#L3937):**

```lm2
ui\nuklear\nk_check_text_align(input_arg1 input_arg2 input_arg3 input_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3432](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3432) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_18f1794e22b038e3"></a>
## `nk_checkbox_flags_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `flags` | `@uint` | — |
| `value` | `uint` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_checkbox_flags_label`](../ui.lm2#L4800):**

```lm2
ui\nuklear\nk_checkbox_flags_label(input_arg1 input_arg2 input_flags input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3439](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3439) · [overview.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L153) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ee71eed95c34f7af"></a>
## `nk_checkbox_flags_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `flags` | `@uint` | — |
| `value` | `uint` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_checkbox_flags_text ( struct nk_context * , const char * , int , unsigned int * flags , unsigned int value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_checkbox_flags_text`](../ui.lm2#L4326):**

```lm2
ui\nuklear\nk_checkbox_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3440](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3440) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_e2b46fb10d451634"></a>
## `nk_checkbox_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `active` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_checkbox_label`](../ui.lm2#L4730):**

```lm2
ui\nuklear\nk_checkbox_label(input_arg1 input_arg2 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3435](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3435) · [overview.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L58) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_b5907a8a2eddd3d4"></a>
## `nk_checkbox_label_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `label` | `const_char_ptr` | — |
| `active` | `@nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_checkbox_label_align`](../ui.lm2#L4756):**

```lm2
ui\nuklear\nk_checkbox_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3436](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3436) · [overview.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L281) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_294c93c0a03b23e7"></a>
## `nk_checkbox_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `active` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_checkbox_text ( struct nk_context * , const char * , int , nk_bool * active )
```

**Native result:** `nk_bool`.

**Call shape [`nk_checkbox_text`](../ui.lm2#L4268):**

```lm2
ui\nuklear\nk_checkbox_text(input_arg1 input_arg2 input_arg3 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3437](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3437) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_49ece4d902450412"></a>
## `nk_checkbox_text_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `text` | `const_char_ptr` | — |
| `len` | `int` | — |
| `active` | `@nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_checkbox_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_checkbox_text_align`](../ui.lm2#L4297):**

```lm2
ui\nuklear\nk_checkbox_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3438](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3438) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_51d1989995c3a660"></a>
## `nk_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |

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

**Call shape [`nk_clear`](../ui.lm2#L8795):**

```lm2
ui\nuklear\nk_clear(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:667](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L667) · [nuklear.h:680](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680) · [nuklear.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L678)


<a id="method-capi_a15376dbc751539b"></a>
## `nk_color_cf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `struct_nk_colorf`.

```c
NK_API struct nk_colorf nk_color_cf ( struct nk_color )
```

**Native result:** `struct nk_colorf`.

**Call shape [`nk_color_cf`](../ui.lm2#L9187):**

```lm2
ui\nuklear\nk_color_cf(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3995](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3995) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_29a48e9e4733a413"></a>
## `nk_color_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@double` | — |
| `g` | `@double` | — |
| `b` | `@double` | — |
| `a` | `@double` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_d ( double * r , double * g , double * b , double * a , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_d`](../ui.lm2#L2719):**

```lm2
ui\nuklear\nk_color_d(input_r input_g input_b input_a input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3996](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3996) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_5506a065a8649e62"></a>
## `nk_color_dv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba_out` | `@double` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_dv ( double * rgba_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_dv`](../ui.lm2#L2730):**

```lm2
ui\nuklear\nk_color_dv(input_rgba_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3997](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3997) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_1ed666d79dafab75"></a>
## `nk_color_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@float` | — |
| `g` | `@float` | — |
| `b` | `@float` | — |
| `a` | `@float` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_f ( float * r , float * g , float * b , float * a , struct nk_color )
```

color (conversion nuklear --> user)

**Native result:** `void`.

**Call shape [`nk_color_f`](../ui.lm2#L2764):**

```lm2
ui\nuklear\nk_color_f(input_r input_g input_b input_a input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3992](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3992) · [nuklear.h:3993](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3993) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_a5b09c1deccac6e7"></a>
## `nk_color_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba_out` | `@float` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_fv ( float * rgba_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_fv`](../ui.lm2#L2827):**

```lm2
ui\nuklear\nk_color_fv(input_rgba_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3994](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3994) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_68804166819f5f00"></a>
## `nk_color_hex_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `@char` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hex_rgb ( char * output , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hex_rgb`](../ui.lm2#L2102):**

```lm2
ui\nuklear\nk_color_hex_rgb(input_output input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4001](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4001) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_8ddd3f628badb982"></a>
## `nk_color_hex_rgba`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `@char` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hex_rgba ( char * output , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hex_rgba`](../ui.lm2#L2108):**

```lm2
ui\nuklear\nk_color_hex_rgba(input_output input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4000](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4000) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_adaeaf0cfc12bc3d"></a>
## `nk_color_hsv_b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_h` | `@nk_byte` | — |
| `out_s` | `@nk_byte` | — |
| `out_v` | `@nk_byte` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsv_b ( nk_byte * out_h , nk_byte * out_s , nk_byte * out_v , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsv_b`](../ui.lm2#L2923):**

```lm2
ui\nuklear\nk_color_hsv_b(input_out_h input_out_s input_out_v input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4004](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4004) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_75cf8f1ce1503f98"></a>
## `nk_color_hsv_bv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsv_out` | `@nk_byte` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsv_bv ( nk_byte * hsv_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsv_bv`](../ui.lm2#L2934):**

```lm2
ui\nuklear\nk_color_hsv_bv(input_hsv_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4006](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4006) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_20f124cf16cca9c1"></a>
## `nk_color_hsv_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_h` | `@float` | — |
| `out_s` | `@float` | — |
| `out_v` | `@float` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsv_f ( float * out_h , float * out_s , float * out_v , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsv_f`](../ui.lm2#L2796):**

```lm2
ui\nuklear\nk_color_hsv_f(input_out_h input_out_s input_out_v input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4007](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4007) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_aa2f2ed705af0edf"></a>
## `nk_color_hsv_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsv_out` | `@float` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsv_fv ( float * hsv_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsv_fv`](../ui.lm2#L2807):**

```lm2
ui\nuklear\nk_color_hsv_fv(input_hsv_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4008](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4008) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_95b970ba83a95117"></a>
## `nk_color_hsv_i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_h` | `@int` | — |
| `out_s` | `@int` | — |
| `out_v` | `@int` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsv_i ( int * out_h , int * out_s , int * out_v , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsv_i`](../ui.lm2#L2870):**

```lm2
ui\nuklear\nk_color_hsv_i(input_out_h input_out_s input_out_v input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4003](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4003) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_43face6545da4a10"></a>
## `nk_color_hsv_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsv_out` | `@int` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsv_iv ( int * hsv_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsv_iv`](../ui.lm2#L2881):**

```lm2
ui\nuklear\nk_color_hsv_iv(input_hsv_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4005](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4005) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_44ab7ede144a38ff"></a>
## `nk_color_hsva_b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `@nk_byte` | — |
| `s` | `@nk_byte` | — |
| `v` | `@nk_byte` | — |
| `a` | `@nk_byte` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsva_b ( nk_byte * h , nk_byte * s , nk_byte * v , nk_byte * a , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsva_b`](../ui.lm2#L2908):**

```lm2
ui\nuklear\nk_color_hsva_b(input_h input_s input_v input_a input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4011](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4011) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_ff83acbf36f0ce72"></a>
## `nk_color_hsva_bv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva_out` | `@nk_byte` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsva_bv ( nk_byte * hsva_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsva_bv`](../ui.lm2#L2944):**

```lm2
ui\nuklear\nk_color_hsva_bv(input_hsva_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4013](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4013) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_6a09c9d78f3b5379"></a>
## `nk_color_hsva_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_h` | `@float` | — |
| `out_s` | `@float` | — |
| `out_v` | `@float` | — |
| `out_a` | `@float` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsva_f ( float * out_h , float * out_s , float * out_v , float * out_a , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsva_f`](../ui.lm2#L2747):**

```lm2
ui\nuklear\nk_color_hsva_f(input_out_h input_out_s input_out_v input_out_a input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4014](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4014) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_4c28c160b5b19679"></a>
## `nk_color_hsva_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva_out` | `@float` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsva_fv ( float * hsva_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsva_fv`](../ui.lm2#L2817):**

```lm2
ui\nuklear\nk_color_hsva_fv(input_hsva_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4015](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4015) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_85e5dda63eeb4017"></a>
## `nk_color_hsva_i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `@int` | — |
| `s` | `@int` | — |
| `v` | `@int` | — |
| `a` | `@int` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsva_i ( int * h , int * s , int * v , int * a , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsva_i`](../ui.lm2#L2855):**

```lm2
ui\nuklear\nk_color_hsva_i(input_h input_s input_v input_a input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4010](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4010) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_df16eaee5cdc8e47"></a>
## `nk_color_hsva_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva_out` | `@int` | — |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_color_hsva_iv ( int * hsva_out , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_color_hsva_iv`](../ui.lm2#L2891):**

```lm2
ui\nuklear\nk_color_hsva_iv(input_hsva_out input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4012](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4012) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_72a025a7ef8ba719"></a>
## `nk_color_pick`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@struct_nk_colorf` | Display color with floating-point red, green, blue and opacity components. |
| `arg3` | `enum_nk_color_format` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_color_pick ( struct nk_context * , struct nk_colorf * , enum nk_color_format )
```

**Native result:** `nk_bool`.

**Call shape [`nk_color_pick`](../ui.lm2#L6730):**

```lm2
ui\nuklear\nk_color_pick(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3505) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)


<a id="method-capi_bf1da5449abed81a"></a>
## `nk_color_picker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_colorf` | Display color with floating-point red, green, blue and opacity components. |
| `arg3` | `enum_nk_color_format` | — |

**LMX result type:** `struct_nk_colorf`.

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

**Call shape [`nk_color_picker`](../ui.lm2#L6876):**

```lm2
ui\nuklear\nk_color_picker(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3504](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3504) · [overview.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L452) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)


<a id="method-capi_6f3677648d63bcac"></a>
## `nk_color_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `nk_uint`.

```c
NK_API nk_uint nk_color_u32 ( struct nk_color )
```

**Native result:** `nk_uint`.

**Call shape [`nk_color_u32`](../ui.lm2#L9178):**

```lm2
ui\nuklear\nk_color_u32(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3999](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3999) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_ceb7a6bedf9925b5"></a>
## `nk_colorf_hsva_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_h` | `@float` | — |
| `out_s` | `@float` | — |
| `out_v` | `@float` | — |
| `out_a` | `@float` | — |
| `in` | `struct_nk_colorf` | Display color with floating-point red, green, blue and opacity components. |

```c
NK_API void nk_colorf_hsva_f ( float * out_h , float * out_s , float * out_v , float * out_a , struct nk_colorf in )
```

**Native result:** `void`.

**Call shape [`nk_colorf_hsva_f`](../ui.lm2#L2781):**

```lm2
ui\nuklear\nk_colorf_hsva_f(input_out_h input_out_s input_out_v input_out_a input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3977) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)


<a id="method-capi_f00c8bb4770355ba"></a>
## `nk_colorf_hsva_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva` | `@float` | — |
| `in` | `struct_nk_colorf` | Display color with floating-point red, green, blue and opacity components. |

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

**Call shape [`nk_colorf_hsva_fv`](../ui.lm2#L2838):**

```lm2
ui\nuklear\nk_colorf_hsva_fv(input_hsva input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3978) · [overview.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L467) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)


<a id="method-capi_ca90941e8e168346"></a>
## `nk_combo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `items` | `const_char_ptr_const_ptr` | — |
| `count` | `int` | — |
| `selected` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `int`.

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

**Call shape [`nk_combo`](../ui.lm2#L3506):**

```lm2
ui\nuklear\nk_combo(input_arg1 input_items input_count input_selected input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3790](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3790) · [overview.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L141) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a69e5af71ed344d4"></a>
## `nk_combo_begin_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `color` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_combo_begin_color`](../ui.lm2#L6861):**

```lm2
ui\nuklear\nk_combo_begin_color(input_arg1 input_color input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3805](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3805) · [overview.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L433) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_ea7cea38a829a87b"></a>
## `nk_combo_begin_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_image ( struct nk_context * , struct nk_image img , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_image`](../ui.lm2#L7141):**

```lm2
ui\nuklear\nk_combo_begin_image(input_arg1 input_img input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3809](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3809) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_d80b5d5560be332c"></a>
## `nk_combo_begin_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `selected` | `const_char_ptr` | — |
| `arg3` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_image_label ( struct nk_context * , const char * selected , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_image_label`](../ui.lm2#L4878):**

```lm2
ui\nuklear\nk_combo_begin_image_label(input_arg1 input_selected input_arg3 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3810](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3810) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_0b24cd258c5fb79a"></a>
## `nk_combo_begin_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `selected` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_image_text ( struct nk_context * , const char * selected , int , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_image_text`](../ui.lm2#L4362):**

```lm2
ui\nuklear\nk_combo_begin_image_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3811](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3811) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_53c0c62f9f7503bf"></a>
## `nk_combo_begin_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `selected` | `const_char_ptr` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_combo_begin_label`](../ui.lm2#L4978):**

```lm2
ui\nuklear\nk_combo_begin_label(input_arg1 input_selected input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3804](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3804) · [overview.c:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L479) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_fb415f2398271656"></a>
## `nk_combo_begin_symbol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_symbol ( struct nk_context * , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_symbol`](../ui.lm2#L5534):**

```lm2
ui\nuklear\nk_combo_begin_symbol(input_arg1 input_arg2 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3806](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3806) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_674e8a21940c1e43"></a>
## `nk_combo_begin_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `selected` | `const_char_ptr` | — |
| `arg3` | `enum_nk_symbol_type` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_symbol_label ( struct nk_context * , const char * selected , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_symbol_label`](../ui.lm2#L3674):**

```lm2
ui\nuklear\nk_combo_begin_symbol_label(input_arg1 input_selected input_arg3 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3807](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3807) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_33852513f11ea04c"></a>
## `nk_combo_begin_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `selected` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `enum_nk_symbol_type` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_symbol_text ( struct nk_context * , const char * selected , int , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_symbol_text`](../ui.lm2#L3821):**

```lm2
ui\nuklear\nk_combo_begin_symbol_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3808](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3808) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_40fdf2d488d4cbbe"></a>
## `nk_combo_begin_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `selected` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_begin_text ( struct nk_context * , const char * selected , int , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_begin_text`](../ui.lm2#L4379):**

```lm2
ui\nuklear\nk_combo_begin_text(input_arg1 input_selected input_arg3 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3803](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3803) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_42f621e299bda0b9"></a>
## `nk_combo_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `item_getter` | `nk_combo_callback_item_getter_callback` | — |
| `userdata` | `@` | — |
| `selected` | `int` | — |
| `count` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `int`.

```c
NK_API int nk_combo_callback ( struct nk_context * , void ( * item_getter ) ( void * , int , const char * * ) , void * userdata , int selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Call shape [`nk_combo_callback`](../ui.lm2#L6035):**

```lm2
ui\nuklear\nk_combo_callback(input_arg1 input_item_getter input_userdata input_selected input_count input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3793](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3793) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d30abf6929b573d7"></a>
## `nk_combo_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_combo_close`](../ui.lm2#L8801):**

```lm2
ui\nuklear\nk_combo_close(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3818](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3818) · [overview.c:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L521) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a35b8ffd64cc5f2c"></a>
## `nk_combo_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_combo_end`](../ui.lm2#L8807):**

```lm2
ui\nuklear\nk_combo_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3819](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3819) · [overview.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L444) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_696855704329b567"></a>
## `nk_combo_item_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_item_image_label`](../ui.lm2#L7033):**

```lm2
ui\nuklear\nk_combo_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3814](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3814) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_ff7e9f3842714c00"></a>
## `nk_combo_item_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_item_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_item_image_text`](../ui.lm2#L6922):**

```lm2
ui\nuklear\nk_combo_item_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3815](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3815) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_76cf8b2d1f4ce806"></a>
## `nk_combo_item_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_item_label ( struct nk_context * , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_item_label`](../ui.lm2#L4481):**

```lm2
ui\nuklear\nk_combo_item_label(input_arg1 input_arg2 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3812](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3812) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ec0b7c1c7e97e77e"></a>
## `nk_combo_item_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_item_symbol_label`](../ui.lm2#L5447):**

```lm2
ui\nuklear\nk_combo_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3816](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3816) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_12e67b14eceeb38b"></a>
## `nk_combo_item_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_item_symbol_text`](../ui.lm2#L5368):**

```lm2
ui\nuklear\nk_combo_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3817](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3817) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d645d04a0d9b83d3"></a>
## `nk_combo_item_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combo_item_text ( struct nk_context * , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combo_item_text`](../ui.lm2#L3998):**

```lm2
ui\nuklear\nk_combo_item_text(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3813](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3813) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d8e484dd41f90981"></a>
## `nk_combo_separator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `items_separated_by_separator` | `const_char_ptr` | — |
| `separator` | `int` | — |
| `selected` | `int` | — |
| `count` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `int`.

```c
NK_API int nk_combo_separator ( struct nk_context * , const char * items_separated_by_separator , int separator , int selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Call shape [`nk_combo_separator`](../ui.lm2#L3869):**

```lm2
ui\nuklear\nk_combo_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3791](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3791) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ae9e7c1c7cc22229"></a>
## `nk_combo_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `items_separated_by_zeros` | `const_char_ptr` | — |
| `selected` | `int` | — |
| `count` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `int`.

```c
NK_API int nk_combo_string ( struct nk_context * , const char * items_separated_by_zeros , int selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `int`.

**Call shape [`nk_combo_string`](../ui.lm2#L3890):**

```lm2
ui\nuklear\nk_combo_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3792](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3792) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_35209b56bf1d7a93"></a>
## `nk_combobox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `items` | `const_char_ptr_const_ptr` | — |
| `count` | `int` | — |
| `selected` | `@int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combobox ( struct nk_context * , const char * const * items , int count , int * selected , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combobox`](../ui.lm2#L3527):**

```lm2
ui\nuklear\nk_combobox(input_arg1 input_items input_count input_selected input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3794) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8557bd3d43426aec"></a>
## `nk_combobox_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `item_getter` | `nk_combobox_callback_item_getter_callback` | — |
| `arg3` | `@` | — |
| `selected` | `@int` | — |
| `count` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combobox_callback ( struct nk_context * , void ( * item_getter ) ( void * , int , const char * * ) , void * , int * selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combobox_callback`](../ui.lm2#L6058):**

```lm2
ui\nuklear\nk_combobox_callback(input_arg1 input_item_getter input_arg3 input_selected input_count input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3797](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3797) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_cbea3c5b0d43875b"></a>
## `nk_combobox_separator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `items_separated_by_separator` | `const_char_ptr` | — |
| `separator` | `int` | — |
| `selected` | `@int` | — |
| `count` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combobox_separator ( struct nk_context * , const char * items_separated_by_separator , int separator , int * selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combobox_separator`](../ui.lm2#L4251):**

```lm2
ui\nuklear\nk_combobox_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3796) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1652549cdc73b70c"></a>
## `nk_combobox_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `items_separated_by_zeros` | `const_char_ptr` | — |
| `selected` | `@int` | — |
| `count` | `int` | — |
| `item_height` | `int` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_combobox_string ( struct nk_context * , const char * items_separated_by_zeros , int * selected , int count , int item_height , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_combobox_string`](../ui.lm2#L4715):**

```lm2
ui\nuklear\nk_combobox_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3795](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3795) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4cb6b045dfb82907"></a>
## `nk_contextual_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `arg3` | `struct_nk_vec2` | — |
| `trigger_bounds` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_contextual_begin`](../ui.lm2#L6180):**

```lm2
ui\nuklear\nk_contextual_begin(input_arg1 input_arg2 input_arg3 input_trigger_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3825](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3825) · [node_editor.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L320) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_8b1de52ddfbd8943"></a>
## `nk_contextual_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_contextual_close ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_contextual_close`](../ui.lm2#L8813):**

```lm2
ui\nuklear\nk_contextual_close(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3832](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3832) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_de30ae870a43683a"></a>
## `nk_contextual_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_contextual_end`](../ui.lm2#L8819):**

```lm2
ui\nuklear\nk_contextual_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3833](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3833) · [node_editor.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L328) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d8ad3cca82ac1055"></a>
## `nk_contextual_item_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_contextual_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_contextual_item_image_label`](../ui.lm2#L7043):**

```lm2
ui\nuklear\nk_contextual_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3828](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3828) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_4c0f1d15c5b96306"></a>
## `nk_contextual_item_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `len` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_contextual_item_image_text ( struct nk_context * , struct nk_image , const char * , int len , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_contextual_item_image_text`](../ui.lm2#L6941):**

```lm2
ui\nuklear\nk_contextual_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3829](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3829) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_6c98fba67cb75096"></a>
## `nk_contextual_item_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_contextual_item_label`](../ui.lm2#L4454):**

```lm2
ui\nuklear\nk_contextual_item_label(input_arg1 input_arg2 input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3827](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3827) · [node_editor.c:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L323) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d8b71a3df39fb06c"></a>
## `nk_contextual_item_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_contextual_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_contextual_item_symbol_label`](../ui.lm2#L5456):**

```lm2
ui\nuklear\nk_contextual_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3830](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3830) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_41b6475d87ad1fc8"></a>
## `nk_contextual_item_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_contextual_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_contextual_item_symbol_text`](../ui.lm2#L5378):**

```lm2
ui\nuklear\nk_contextual_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3831](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3831) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_106788335b145aba"></a>
## `nk_contextual_item_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_contextual_item_text ( struct nk_context * , const char * , int , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_contextual_item_text`](../ui.lm2#L3973):**

```lm2
ui\nuklear\nk_contextual_item_text(input_arg1 input_arg2 input_arg3 input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3826](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3826) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1b1696673d6f64fd"></a>
## `nk_convert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `cmds` | `@struct_nk_buffer` | [out] Must point to a previously initialized buffer to hold converted vertex draw commands |
| `vertices` | `@struct_nk_buffer` | [out] Must point to a previously initialized buffer to hold all produced vertices |
| `elements` | `@struct_nk_buffer` | [out] Must point to a previously initialized buffer to hold all produced vertex indices |
| `arg5` | `@const_struct_nk_convert_config` | Drawing conversion settings: global opacity, line/shape antialiasing, tessellation segment counts, white-pixel texture, output vertex layout, size and alignment. |

**LMX result type:** `nk_flags`.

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

**Call shape [`nk_convert`](../ui.lm2#L6700):**

```lm2
ui\nuklear\nk_convert(input_arg1 input_cmds input_vertices input_elements input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1270](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1270) · [nuklear.h:1299](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1213)


<a id="method-capi_c33651fc4f5b146f"></a>
## `nk_do_tooltip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

```c
NK_API void nk_do_tooltip ( struct nk_context * , const char * , struct nk_rect )
```

**Native result:** `void`.

**Call shape [`nk_do_tooltip`](../ui.lm2#L4892):**

```lm2
ui\nuklear\nk_do_tooltip(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3841](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3841) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_03820609ff2f353d"></a>
## `nk_do_tooltip_delay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg4` | `@float` | — |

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

**Call shape [`nk_do_tooltip_delay`](../ui.lm2#L4945):**

```lm2
ui\nuklear\nk_do_tooltip_delay(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3842](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3842) · [overview.c:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L887) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_31de100e81900ee8"></a>
## `nk_do_tooltip_delay_clicked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `timer` | `@float` | — |
| `arg5` | `@nk_bool` | — |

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

**Call shape [`nk_do_tooltip_delay_clicked`](../ui.lm2#L4963):**

```lm2
ui\nuklear\nk_do_tooltip_delay_clicked(input_arg1 input_arg2 input_arg3 input_timer input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3843](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3843) · [overview.c:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L899) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_b64894638a7f16a5"></a>
## `nk_draw_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg3` | `@const_struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_image ( struct nk_command_buffer * , struct nk_rect , const struct nk_image * , struct nk_color )
```

misc

**Native result:** `void`.

**Call shape [`nk_draw_image`](../ui.lm2#L3343):**

```lm2
ui\nuklear\nk_draw_image(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4914](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4914) · [nuklear.h:4915](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4915) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_98ced45ee9bfddb6"></a>
## `nk_draw_list_add_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `texture` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `rect` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_list_add_image ( struct nk_draw_list * , struct nk_image texture , struct nk_rect rect , struct nk_color )
```

misc

**Native result:** `void`.

**Call shape [`nk_draw_list_add_image`](../ui.lm2#L7314):**

```lm2
ui\nuklear\nk_draw_list_add_image(input_arg1 input_texture input_rect input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5125](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5125) · [nuklear.h:5126](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5126) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_aa191de0c8f3aed1"></a>
## `nk_draw_list_add_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `arg2` | `@const_struct_nk_user_font` | Application font interface: font height and text-width callback with user data, plus glyph-query callback and atlas texture when vertex output is enabled. |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `text` | `const_char_ptr` | — |
| `len` | `int` | — |
| `font_height` | `float` | — |
| `arg7` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_list_add_text ( struct nk_draw_list * , const struct nk_user_font * , struct nk_rect , const char * text , int len , float font_height , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_add_text`](../ui.lm2#L7228):**

```lm2
ui\nuklear\nk_draw_list_add_text(input_arg1 input_arg2 input_arg3 input_text input_len input_font_height input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5127](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5127) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:4262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4262) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_f472eb137f1936f8"></a>
## `nk_draw_list_fill_circle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `center` | `struct_nk_vec2` | — |
| `radius` | `float` | — |
| `col` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `segs` | `uint` | — |

```c
NK_API void nk_draw_list_fill_circle ( struct nk_draw_list * , struct nk_vec2 center , float radius , struct nk_color col , unsigned int segs )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_fill_circle`](../ui.lm2#L7437):**

```lm2
ui\nuklear\nk_draw_list_fill_circle(input_arg1 input_center input_radius input_col input_segs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5122](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5122) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_cf12bae55bb47461"></a>
## `nk_draw_list_fill_poly_convex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `points` | `@const_struct_nk_vec2` | — |
| `count` | `const_uint` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg5` | `enum_nk_anti_aliasing` | — |

```c
NK_API void nk_draw_list_fill_poly_convex ( struct nk_draw_list * , const struct nk_vec2 * points , const unsigned int count , struct nk_color , enum nk_anti_aliasing )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_fill_poly_convex`](../ui.lm2#L7246):**

```lm2
ui\nuklear\nk_draw_list_fill_poly_convex(input_arg1 input_points input_count input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5123](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5123) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_628139bff312d49a"></a>
## `nk_draw_list_fill_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `rect` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `rounding` | `float` | — |

```c
NK_API void nk_draw_list_fill_rect ( struct nk_draw_list * , struct nk_rect rect , struct nk_color , float rounding )
```

fill

**Native result:** `void`.

**Call shape [`nk_draw_list_fill_rect`](../ui.lm2#L7331):**

```lm2
ui\nuklear\nk_draw_list_fill_rect(input_arg1 input_rect input_arg3 input_rounding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5118](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5118) · [nuklear.h:5119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5119) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_5fdb33b1933aa75b"></a>
## `nk_draw_list_fill_rect_multi_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `rect` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `left` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `top` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `right` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `bottom` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_list_fill_rect_multi_color ( struct nk_draw_list * , struct nk_rect rect , struct nk_color left , struct nk_color top , struct nk_color right , struct nk_color bottom )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_fill_rect_multi_color`](../ui.lm2#L7369):**

```lm2
ui\nuklear\nk_draw_list_fill_rect_multi_color(input_arg1 input_rect input_left input_top input_right input_bottom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5120](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5120) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_1b23eae63d02dff6"></a>
## `nk_draw_list_fill_triangle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `a` | `struct_nk_vec2` | — |
| `b` | `struct_nk_vec2` | — |
| `c` | `struct_nk_vec2` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_list_fill_triangle ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_vec2 c , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_fill_triangle`](../ui.lm2#L7491):**

```lm2
ui\nuklear\nk_draw_list_fill_triangle(input_arg1 input_a input_b input_c input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5121](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5121) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_e7e11cfb4d43f71f"></a>
## `nk_draw_list_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |

```c
NK_API void nk_draw_list_init ( struct nk_draw_list * )
```

draw list

**Native result:** `void`.

**Call shape [`nk_draw_list_init`](../ui.lm2#L9018):**

```lm2
ui\nuklear\nk_draw_list_init(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5090](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5090) · [nuklear.h:5091](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5091) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_b2dabd51689e566d"></a>
## `nk_draw_list_path_arc_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `center` | `struct_nk_vec2` | — |
| `radius` | `float` | — |
| `a_min` | `float` | — |
| `a_max` | `float` | — |
| `segments` | `uint` | — |

```c
NK_API void nk_draw_list_path_arc_to ( struct nk_draw_list * , struct nk_vec2 center , float radius , float a_min , float a_max , unsigned int segments )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_arc_to`](../ui.lm2#L7401):**

```lm2
ui\nuklear\nk_draw_list_path_arc_to(input_arg1 input_center input_radius input_a_min input_a_max input_segments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5104](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5104) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_1441c396c4e2cd6f"></a>
## `nk_draw_list_path_arc_to_fast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `center` | `struct_nk_vec2` | — |
| `radius` | `float` | — |
| `a_min` | `int` | — |
| `a_max` | `int` | — |

```c
NK_API void nk_draw_list_path_arc_to_fast ( struct nk_draw_list * , struct nk_vec2 center , float radius , int a_min , int a_max )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_arc_to_fast`](../ui.lm2#L7419):**

```lm2
ui\nuklear\nk_draw_list_path_arc_to_fast(input_arg1 input_center input_radius input_a_min input_a_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5103](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5103) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_5ffcdcdfae5c0a2c"></a>
## `nk_draw_list_path_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |

```c
NK_API void nk_draw_list_path_clear ( struct nk_draw_list * )
```

path

**Native result:** `void`.

**Call shape [`nk_draw_list_path_clear`](../ui.lm2#L9025):**

```lm2
ui\nuklear\nk_draw_list_path_clear(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5100) · [nuklear.h:5101](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5101) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_5b436af724cbeead"></a>
## `nk_draw_list_path_curve_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `p2` | `struct_nk_vec2` | — |
| `p3` | `struct_nk_vec2` | — |
| `p4` | `struct_nk_vec2` | — |
| `num_segments` | `uint` | — |

```c
NK_API void nk_draw_list_path_curve_to ( struct nk_draw_list * , struct nk_vec2 p2 , struct nk_vec2 p3 , struct nk_vec2 p4 , unsigned int num_segments )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_curve_to`](../ui.lm2#L7572):**

```lm2
ui\nuklear\nk_draw_list_path_curve_to(input_arg1 input_p2 input_p3 input_p4 input_num_segments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5106](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5106) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_244679a958cdd273"></a>
## `nk_draw_list_path_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_list_path_fill ( struct nk_draw_list * , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_fill`](../ui.lm2#L7280):**

```lm2
ui\nuklear\nk_draw_list_path_fill(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5107](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5107) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_51969d82314c1918"></a>
## `nk_draw_list_path_line_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `pos` | `struct_nk_vec2` | — |

```c
NK_API void nk_draw_list_path_line_to ( struct nk_draw_list * , struct nk_vec2 pos )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_line_to`](../ui.lm2#L7381):**

```lm2
ui\nuklear\nk_draw_list_path_line_to(input_arg1 input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5102) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_42a852fd937b7663"></a>
## `nk_draw_list_path_rect_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `a` | `struct_nk_vec2` | — |
| `b` | `struct_nk_vec2` | — |
| `rounding` | `float` | — |

```c
NK_API void nk_draw_list_path_rect_to ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , float rounding )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_rect_to`](../ui.lm2#L7473):**

```lm2
ui\nuklear\nk_draw_list_path_rect_to(input_arg1 input_a input_b input_rounding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5105](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5105) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_4d7ca9c192f3188e"></a>
## `nk_draw_list_path_stroke`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `closed` | `enum_nk_draw_list_stroke` | — |
| `thickness` | `float` | — |

```c
NK_API void nk_draw_list_path_stroke ( struct nk_draw_list * , struct nk_color , enum nk_draw_list_stroke closed , float thickness )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_path_stroke`](../ui.lm2#L7296):**

```lm2
ui\nuklear\nk_draw_list_path_stroke(input_arg1 input_arg2 input_closed input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5108](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5108) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_a8bcc23b4616dfcf"></a>
## `nk_draw_list_push_userdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `userdata` | `nk_handle` | — |

```c
NK_API void nk_draw_list_push_userdata ( struct nk_draw_list * , nk_handle userdata )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_push_userdata`](../ui.lm2#L7179):**

```lm2
ui\nuklear\nk_draw_list_push_userdata(input_arg1 input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5129](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5129) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)


<a id="method-capi_54b9e1f98a7038cd"></a>
## `nk_draw_list_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `arg2` | `@const_struct_nk_convert_config` | Drawing conversion settings: global opacity, line/shape antialiasing, tessellation segment counts, white-pixel texture, output vertex layout, size and alignment. |
| `cmds` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `vertices` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `elements` | `@struct_nk_buffer` | GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters. |
| `line_aa` | `enum_nk_anti_aliasing` | — |
| `shape_aa` | `enum_nk_anti_aliasing` | — |

```c
NK_API void nk_draw_list_setup ( struct nk_draw_list * , const struct nk_convert_config * , struct nk_buffer * cmds , struct nk_buffer * vertices , struct nk_buffer * elements , enum nk_anti_aliasing line_aa , enum nk_anti_aliasing shape_aa )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_setup`](../ui.lm2#L7205):**

```lm2
ui\nuklear\nk_draw_list_setup(input_arg1 input_arg2 input_cmds input_vertices input_elements input_line_aa input_shape_aa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5092](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5092) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1213) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)


<a id="method-capi_8afd9f7819a233bc"></a>
## `nk_draw_list_stroke_circle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `center` | `struct_nk_vec2` | — |
| `radius` | `float` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `segs` | `uint` | — |
| `thickness` | `float` | — |

```c
NK_API void nk_draw_list_stroke_circle ( struct nk_draw_list * , struct nk_vec2 center , float radius , struct nk_color , unsigned int segs , float thickness )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_stroke_circle`](../ui.lm2#L7457):**

```lm2
ui\nuklear\nk_draw_list_stroke_circle(input_arg1 input_center input_radius input_arg4 input_segs input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5114](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5114) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_2f1f161555e7ba62"></a>
## `nk_draw_list_stroke_curve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `p0` | `struct_nk_vec2` | — |
| `cp0` | `struct_nk_vec2` | — |
| `cp1` | `struct_nk_vec2` | — |
| `p1` | `struct_nk_vec2` | — |
| `arg6` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `segments` | `uint` | — |
| `thickness` | `float` | — |

```c
NK_API void nk_draw_list_stroke_curve ( struct nk_draw_list * , struct nk_vec2 p0 , struct nk_vec2 cp0 , struct nk_vec2 cp1 , struct nk_vec2 p1 , struct nk_color , unsigned int segments , float thickness )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_stroke_curve`](../ui.lm2#L7515):**

```lm2
ui\nuklear\nk_draw_list_stroke_curve(input_arg1 input_p0 input_cp0 input_cp1 input_p1 input_arg6 input_segments input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5115](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5115) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_ee4be610d33fd9c6"></a>
## `nk_draw_list_stroke_line`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `a` | `struct_nk_vec2` | — |
| `b` | `struct_nk_vec2` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `thickness` | `float` | — |

```c
NK_API void nk_draw_list_stroke_line ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_color , float thickness )
```

stroke

**Native result:** `void`.

**Call shape [`nk_draw_list_stroke_line`](../ui.lm2#L7554):**

```lm2
ui\nuklear\nk_draw_list_stroke_line(input_arg1 input_a input_b input_arg4 input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5110](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5110) · [nuklear.h:5111](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5111) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_8f2e5e854d9afc3c"></a>
## `nk_draw_list_stroke_poly_line`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `pnts` | `@const_struct_nk_vec2` | — |
| `cnt` | `const_uint` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg5` | `enum_nk_draw_list_stroke` | — |
| `thickness` | `float` | — |
| `arg7` | `enum_nk_anti_aliasing` | — |

```c
NK_API void nk_draw_list_stroke_poly_line ( struct nk_draw_list * , const struct nk_vec2 * pnts , const unsigned int cnt , struct nk_color , enum nk_draw_list_stroke , float thickness , enum nk_anti_aliasing )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_stroke_poly_line`](../ui.lm2#L7268):**

```lm2
ui\nuklear\nk_draw_list_stroke_poly_line(input_arg1 input_pnts input_cnt input_arg4 input_arg5 input_thickness input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5116](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5116) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_e5acf309d69f19cd"></a>
## `nk_draw_list_stroke_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `rect` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `rounding` | `float` | — |
| `thickness` | `float` | — |

```c
NK_API void nk_draw_list_stroke_rect ( struct nk_draw_list * , struct nk_rect rect , struct nk_color , float rounding , float thickness )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_stroke_rect`](../ui.lm2#L7349):**

```lm2
ui\nuklear\nk_draw_list_stroke_rect(input_arg1 input_rect input_arg3 input_rounding input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5112](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5112) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_7727dc5186dc1583"></a>
## `nk_draw_list_stroke_triangle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_draw_list` | Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes. |
| `a` | `struct_nk_vec2` | — |
| `b` | `struct_nk_vec2` | — |
| `c` | `struct_nk_vec2` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `thickness` | `float` | — |

```c
NK_API void nk_draw_list_stroke_triangle ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_vec2 c , struct nk_color , float thickness )
```

**Native result:** `void`.

**Call shape [`nk_draw_list_stroke_triangle`](../ui.lm2#L7535):**

```lm2
ui\nuklear\nk_draw_list_stroke_triangle(input_arg1 input_a input_b input_c input_arg5 input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5113](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5113) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_205f2a48aebfe093"></a>
## `nk_draw_nine_slice`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg3` | `@const_struct_nk_nine_slice` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_nine_slice ( struct nk_command_buffer * , struct nk_rect , const struct nk_nine_slice * , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_draw_nine_slice`](../ui.lm2#L3325):**

```lm2
ui\nuklear\nk_draw_nine_slice(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4916](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4916) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_5a66c1a1c724fe5b"></a>
## `nk_draw_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `text` | `const_char_ptr` | — |
| `len` | `int` | — |
| `arg5` | `@const_struct_nk_user_font` | Application font interface: font height and text-width callback with user data, plus glyph-query callback and atlas texture when vertex output is enabled. |
| `arg6` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg7` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_draw_text ( struct nk_command_buffer * , struct nk_rect , const char * text , int len , const struct nk_user_font * , struct nk_color , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_draw_text`](../ui.lm2#L3243):**

```lm2
ui\nuklear\nk_draw_text(input_arg1 input_arg2 input_text input_len input_arg5 input_arg6 input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4917](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4917) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:4262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4262) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_d2ba97851c86a56d"></a>
## `nk_edit_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `arg3` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `arg4` | `nk_plugin_filter` | — |

**LMX result type:** `nk_flags`.

```c
NK_API nk_flags nk_edit_buffer ( struct nk_context * , nk_flags , struct nk_text_edit * , nk_plugin_filter )
```

**Native result:** `nk_flags`.

**Call shape [`nk_edit_buffer`](../ui.lm2#L6144):**

```lm2
ui\nuklear\nk_edit_buffer(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3758](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3758) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_a9757643aafe22a2"></a>
## `nk_edit_focus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `flags` | `nk_flags` | — |

```c
NK_API void nk_edit_focus ( struct nk_context * , nk_flags flags )
```

**Native result:** `void`.

**Call shape [`nk_edit_focus`](../ui.lm2#L6070):**

```lm2
ui\nuklear\nk_edit_focus(input_arg1 input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3759](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3759) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_26512761ebaef3bb"></a>
## `nk_edit_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `buffer` | `@char` | — |
| `len` | `@int` | — |
| `max` | `int` | — |
| `arg6` | `nk_plugin_filter` | — |

**LMX result type:** `nk_flags`.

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

**Call shape [`nk_edit_string`](../ui.lm2#L6126):**

```lm2
ui\nuklear\nk_edit_string(input_arg1 input_arg2 input_buffer input_len input_max input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3756](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3756) · [calculator.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L19) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_5a2d24e97efbe45b"></a>
## `nk_edit_string_zero_terminated`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `buffer` | `@char` | — |
| `max` | `int` | — |
| `arg5` | `nk_plugin_filter` | — |

**LMX result type:** `nk_flags`.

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

**Call shape [`nk_edit_string_zero_terminated`](../ui.lm2#L6105):**

```lm2
ui\nuklear\nk_edit_string_zero_terminated(input_arg1 input_arg2 input_buffer input_max input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3757](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3757) · [overview.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L962) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6ec0df1ca23506cd"></a>
## `nk_edit_unfocus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_edit_unfocus ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_edit_unfocus`](../ui.lm2#L8825):**

```lm2
ui\nuklear\nk_edit_unfocus(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3760](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3760) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_497ecf63b66acc89"></a>
## `nk_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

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

**Call shape [`nk_end`](../ui.lm2#L8989):**

```lm2
ui\nuklear\nk_end(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1584) · [nuklear.h:1598](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598) · [calculator.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L62)


<a id="method-capi_7e4d93b599a365c4"></a>
## `nk_fill_arc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `cx` | `float` | — |
| `cy` | `float` | — |
| `radius` | `float` | — |
| `a_min` | `float` | — |
| `a_max` | `float` | — |
| `arg7` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_fill_arc`](../ui.lm2#L3186):**

```lm2
ui\nuklear\nk_fill_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4910](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4910) · [canvas.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L63) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_e222a6085cb8f729"></a>
## `nk_fill_circle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_fill_circle`](../ui.lm2#L3357):**

```lm2
ui\nuklear\nk_fill_circle(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4909](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4909) · [canvas.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L61) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_935a11d991aaa49a"></a>
## `nk_fill_polygon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `points` | `const_float_ptr` | — |
| `point_count` | `int` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_fill_polygon`](../ui.lm2#L3061):**

```lm2
ui\nuklear\nk_fill_polygon(input_arg1 input_points input_point_count input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4912](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4912) · [canvas.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L73) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_117e44cc097a7762"></a>
## `nk_fill_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `rounding` | `float` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_fill_rect`](../ui.lm2#L3293):**

```lm2
ui\nuklear\nk_fill_rect(input_arg1 input_arg2 input_rounding input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4906](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4906) · [nuklear.h:4907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4907) · [canvas.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L57) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_4a3a9444a318050c"></a>
## `nk_fill_rect_multi_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `left` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `top` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `right` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `bottom` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_fill_rect_multi_color ( struct nk_command_buffer * , struct nk_rect , struct nk_color left , struct nk_color top , struct nk_color right , struct nk_color bottom )
```

**Native result:** `void`.

**Call shape [`nk_fill_rect_multi_color`](../ui.lm2#L3377):**

```lm2
ui\nuklear\nk_fill_rect_multi_color(input_arg1 input_arg2 input_left input_top input_right input_bottom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4908) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_4ef062c4e121d69e"></a>
## `nk_fill_triangle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `x0` | `float` | — |
| `y0` | `float` | — |
| `x1` | `float` | — |
| `y1` | `float` | — |
| `x2` | `float` | — |
| `y2` | `float` | — |
| `arg8` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_fill_triangle`](../ui.lm2#L3164):**

```lm2
ui\nuklear\nk_fill_triangle(input_arg1 input_x0 input_y0 input_x1 input_y1 input_x2 input_y2 input_arg8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4911](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4911) · [canvas.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L62) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_35acb85a2aa07290"></a>
## `nk_filter_ascii`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_ascii ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape [`nk_filter_ascii`](../ui.lm2#L2659):**

```lm2
ui\nuklear\nk_filter_ascii(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4623](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4623) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_ffcd70ada3b45eba"></a>
## `nk_filter_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_binary ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape [`nk_filter_binary`](../ui.lm2#L2666):**

```lm2
ui\nuklear\nk_filter_binary(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4628](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4628) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_8820e8d8ced66def"></a>
## `nk_filter_decimal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_decimal ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape [`nk_filter_decimal`](../ui.lm2#L2673):**

```lm2
ui\nuklear\nk_filter_decimal(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4625) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_1da694699efe3bde"></a>
## `nk_filter_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_default ( const struct nk_text_edit * , nk_rune unicode )
```

filter function

**Native result:** `nk_bool`.

**Call shape [`nk_filter_default`](../ui.lm2#L2681):**

```lm2
ui\nuklear\nk_filter_default(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4621](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4621) · [nuklear.h:4622](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4622) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_b5f6b15bd2ddf281"></a>
## `nk_filter_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_float ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape [`nk_filter_float`](../ui.lm2#L2688):**

```lm2
ui\nuklear\nk_filter_float(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4624](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4624) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_97472ab0156ec510"></a>
## `nk_filter_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_hex ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape [`nk_filter_hex`](../ui.lm2#L2695):**

```lm2
ui\nuklear\nk_filter_hex(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4626](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4626) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_d96ecb81144363cc"></a>
## `nk_filter_oct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_filter_oct ( const struct nk_text_edit * , nk_rune unicode )
```

**Native result:** `nk_bool`.

**Call shape [`nk_filter_oct`](../ui.lm2#L2702):**

```lm2
ui\nuklear\nk_filter_oct(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4627) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_ae0ce3f9f8bff94a"></a>
## `nk_font_atlas_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `arg2` | `@const_struct_nk_font_config` | Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention. |

**LMX result type:** `@struct_nk_font`.

```c
NK_API struct nk_font * nk_font_atlas_add ( struct nk_font_atlas * , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape [`nk_font_atlas_add`](../ui.lm2#L7719):**

```lm2
ui\nuklear\nk_font_atlas_add(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4365](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4365) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288)


<a id="method-capi_588b4bd87727164c"></a>
## `nk_font_atlas_add_compressed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `memory` | `@` | — |
| `size` | `nk_size` | — |
| `height` | `float` | — |
| `arg5` | `@const_struct_nk_font_config` | Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention. |

**LMX result type:** `@struct_nk_font`.

```c
NK_API struct nk_font * nk_font_atlas_add_compressed ( struct nk_font_atlas * , void * memory , nk_size size , float height , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape [`nk_font_atlas_add_compressed`](../ui.lm2#L7657):**

```lm2
ui\nuklear\nk_font_atlas_add_compressed(input_arg1 input_memory input_size input_height input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4373](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4373) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288)


<a id="method-capi_5e3941c507a1c551"></a>
## `nk_font_atlas_add_compressed_base85`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `data` | `const_char_ptr` | — |
| `height` | `float` | — |
| `config` | `@const_struct_nk_font_config` | Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention. |

**LMX result type:** `@struct_nk_font`.

```c
NK_API struct nk_font * nk_font_atlas_add_compressed_base85 ( struct nk_font_atlas * , const char * data , float height , const struct nk_font_config * config )
```

**Native result:** `struct nk_font *`.

**Call shape [`nk_font_atlas_add_compressed_base85`](../ui.lm2#L7590):**

```lm2
ui\nuklear\nk_font_atlas_add_compressed_base85(input_arg1 input_data input_height input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4374](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4374) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288)


<a id="method-capi_2ee2e31dace481c9"></a>
## `nk_font_atlas_add_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `height` | `float` | — |
| `arg3` | `@const_struct_nk_font_config` | Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention. |

**LMX result type:** `@struct_nk_font`.

```c
NK_API struct nk_font * nk_font_atlas_add_default ( struct nk_font_atlas * , float height , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape [`nk_font_atlas_add_default`](../ui.lm2#L7623):**

```lm2
ui\nuklear\nk_font_atlas_add_default(input_arg1 input_height input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4367](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4367) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288)


<a id="method-capi_b5b652c2b1f975c7"></a>
## `nk_font_atlas_add_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atlas` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `file_path` | `const_char_ptr` | — |
| `height` | `float` | — |
| `arg4` | `@const_struct_nk_font_config` | Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention. |

**LMX result type:** `@struct_nk_font`.

```c
NK_API struct nk_font * nk_font_atlas_add_from_file ( struct nk_font_atlas * atlas , const char * file_path , float height , const struct nk_font_config * )
```

**Native result:** `struct nk_font *`.

**Call shape [`nk_font_atlas_add_from_file`](../ui.lm2#L7607):**

```lm2
ui\nuklear\nk_font_atlas_add_from_file(input_atlas input_file_path input_height input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4371](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4371) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_bff94ae6b120038b"></a>
## `nk_font_atlas_add_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atlas` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `memory` | `@` | — |
| `size` | `nk_size` | — |
| `height` | `float` | — |
| `config` | `@const_struct_nk_font_config` | Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention. |

**LMX result type:** `@struct_nk_font`.

```c
NK_API struct nk_font * nk_font_atlas_add_from_memory ( struct nk_font_atlas * atlas , void * memory , nk_size size , float height , const struct nk_font_config * config )
```

**Native result:** `struct nk_font *`.

**Call shape [`nk_font_atlas_add_from_memory`](../ui.lm2#L7676):**

```lm2
ui\nuklear\nk_font_atlas_add_from_memory(input_atlas input_memory input_size input_height input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4369](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4369) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288)


<a id="method-capi_528070c148d3b8d9"></a>
## `nk_font_atlas_bake`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `width` | `@int` | — |
| `height` | `@int` | — |
| `arg4` | `enum_nk_font_atlas_format` | — |

**LMX result type:** `const_void_ptr`.

```c
NK_API const void * nk_font_atlas_bake ( struct nk_font_atlas * , int * width , int * height , enum nk_font_atlas_format )
```

**Native result:** `const void *`.

**Call shape [`nk_font_atlas_bake`](../ui.lm2#L7736):**

```lm2
ui\nuklear\nk_font_atlas_bake(input_arg1 input_width input_height input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4375](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4375) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_3ff98ecb6b62586e"></a>
## `nk_font_atlas_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |

```c
NK_API void nk_font_atlas_begin ( struct nk_font_atlas * )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_begin`](../ui.lm2#L9035):**

```lm2
ui\nuklear\nk_font_atlas_begin(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4363](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4363) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_225195f93b9f65a6"></a>
## `nk_font_atlas_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atlas` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |

```c
NK_API void nk_font_atlas_cleanup ( struct nk_font_atlas * atlas )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_cleanup`](../ui.lm2#L9056):**

```lm2
ui\nuklear\nk_font_atlas_cleanup(input_atlas)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4378](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4378) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_a5d1eb8b17162fdf"></a>
## `nk_font_atlas_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |

```c
NK_API void nk_font_atlas_clear ( struct nk_font_atlas * )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_clear`](../ui.lm2#L9041):**

```lm2
ui\nuklear\nk_font_atlas_clear(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4379](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4379) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_961bd8f842e69dda"></a>
## `nk_font_atlas_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `tex` | `nk_handle` | — |
| `arg3` | `@struct_nk_draw_null_texture` | — |

```c
NK_API void nk_font_atlas_end ( struct nk_font_atlas * , nk_handle tex , struct nk_draw_null_texture * )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_end`](../ui.lm2#L7637):**

```lm2
ui\nuklear\nk_font_atlas_end(input_arg1 input_tex input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4376](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4376) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_465a9237e88e7986"></a>
## `nk_font_atlas_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `arg2` | `@const_struct_nk_allocator` | Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them. |

```c
NK_API void nk_font_atlas_init ( struct nk_font_atlas * , const struct nk_allocator * )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_init`](../ui.lm2#L7689):**

```lm2
ui\nuklear\nk_font_atlas_init(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4361](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4361) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L512)


<a id="method-capi_d3986a1d2121be9b"></a>
## `nk_font_atlas_init_custom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |
| `persistent` | `@const_struct_nk_allocator` | Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them. |
| `transient` | `@const_struct_nk_allocator` | Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them. |

```c
NK_API void nk_font_atlas_init_custom ( struct nk_font_atlas * , const struct nk_allocator * persistent , const struct nk_allocator * transient )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_init_custom`](../ui.lm2#L7705):**

```lm2
ui\nuklear\nk_font_atlas_init_custom(input_arg1 input_persistent input_transient)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4362](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4362) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333) · [nuklear.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L512)


<a id="method-capi_3133e2c8868ab7fd"></a>
## `nk_font_atlas_init_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_font_atlas` | Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators. |

```c
NK_API void nk_font_atlas_init_default ( struct nk_font_atlas * )
```

**Native result:** `void`.

**Call shape [`nk_font_atlas_init_default`](../ui.lm2#L9047):**

```lm2
ui\nuklear\nk_font_atlas_init_default(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4359](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4359) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)


<a id="method-capi_a0d61ec036cfb78d"></a>
## `nk_font_chinese_glyph_ranges`

### Arguments

No arguments.

**LMX result type:** `@const_nk_rune`.

```c
NK_API const nk_rune * nk_font_chinese_glyph_ranges ( void )
```

**Native result:** `const nk_rune *`.

**Call shape [`nk_font_chinese_glyph_ranges`](../ui.lm2#L8303):**

```lm2
ui\nuklear\nk_font_chinese_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4354](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c55e0a5ecff3945d"></a>
## `nk_font_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pixel_height` | `float` | — |

**LMX result type:** `struct_nk_font_config`.

```c
NK_API struct nk_font_config nk_font_config ( float pixel_height )
```

**Native result:** `struct nk_font_config`.

**Call shape [`nk_font_config`](../ui.lm2#L1612):**

```lm2
ui\nuklear\nk_font_config(input_pixel_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4364](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4364)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42965cd47e7fdef5"></a>
## `nk_font_cyrillic_glyph_ranges`

### Arguments

No arguments.

**LMX result type:** `@const_nk_rune`.

```c
NK_API const nk_rune * nk_font_cyrillic_glyph_ranges ( void )
```

**Native result:** `const nk_rune *`.

**Call shape [`nk_font_cyrillic_glyph_ranges`](../ui.lm2#L8308):**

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

**LMX result type:** `@const_nk_rune`.

```c
NK_API const nk_rune * nk_font_default_glyph_ranges ( void )
```

some language glyph codepoint ranges

**Native result:** `const nk_rune *`.

**Call shape [`nk_font_default_glyph_ranges`](../ui.lm2#L8314):**

```lm2
ui\nuklear\nk_font_default_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4352](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4352) · [nuklear.h:4353](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4353)


<a id="method-capi_5500517c5e5ea639"></a>
## `nk_font_find_glyph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_font` | Baked font descriptor combining the user-facing font callbacks, metrics, glyph table, fallback glyph, scale and atlas texture/configuration. |
| `unicode` | `nk_rune` | — |

**LMX result type:** `@const_struct_nk_font_glyph`.

```c
NK_API const struct nk_font_glyph * nk_font_find_glyph ( const struct nk_font * , nk_rune unicode )
```

**Native result:** `const struct nk_font_glyph *`.

**Call shape [`nk_font_find_glyph`](../ui.lm2#L2437):**

```lm2
ui\nuklear\nk_font_find_glyph(input_arg1 input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4377](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4377) · [nuklear.h:4316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4316)


<a id="method-capi_5bb1001f66b73c18"></a>
## `nk_font_korean_glyph_ranges`

### Arguments

No arguments.

**LMX result type:** `@const_nk_rune`.

```c
NK_API const nk_rune * nk_font_korean_glyph_ranges ( void )
```

**Native result:** `const nk_rune *`.

**Call shape [`nk_font_korean_glyph_ranges`](../ui.lm2#L8319):**

```lm2
ui\nuklear\nk_font_korean_glyph_ranges()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4356](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4356)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d121012a0f9d66e"></a>
## `nk_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |

```c
NK_API void nk_free ( struct nk_context * )
```

Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

```c
void nk_free(struct nk_context *ctx);
```

**Native result:** `void`.

**Call shape [`nk_free`](../ui.lm2#L8831):**

```lm2
ui\nuklear\nk_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:682](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L682) · [nuklear.h:692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692) · [nuklear.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L690)


<a id="method-capi_d36094e3eb4d3fc2"></a>
## `nk_get_null_rect`

### Arguments

No arguments.

**LMX result type:** `struct_nk_rect`.

```c
NK_API struct nk_rect nk_get_null_rect ( void )
```

**Native result:** `struct nk_rect`.

**Call shape [`nk_get_null_rect`](../ui.lm2#L8327):**

```lm2
ui\nuklear\nk_get_null_rect()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:4055](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4055)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb04848447116e60"></a>
## `nk_group_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | [in] \| Must be an unique identifier for this group that is also used for the group header |
| `arg3` | `nk_flags` | [in] Combination of nk_panel_flags controlling the group panel behavior. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_group_begin`](../ui.lm2#L4537):**

```lm2
ui\nuklear\nk_group_begin(input_arg1 input_title input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2889) · [nuklear.h:2903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903) · [node_editor.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L192) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:2899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2899) · [nuklear.h:23535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23535)


<a id="method-capi_e0cdf75283f456e4"></a>
## `nk_group_begin_titled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `name` | `const_char_ptr` | — |
| `title` | `const_char_ptr` | [in] \| Group header title |
| `arg4` | `nk_flags` | [in] Combination of nk_panel_flags controlling the group panel behavior. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_group_begin_titled ( struct nk_context * , const char * name , const char * title , nk_flags )
```

Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape [`nk_group_begin_titled`](../ui.lm2#L3460):**

```lm2
ui\nuklear\nk_group_begin_titled(input_arg1 input_name input_title input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2905) · [nuklear.h:2918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:2914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2914) · [nuklear.h:23496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23496)


<a id="method-capi_e72ff9a24cc37db1"></a>
## `nk_group_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_group_end`](../ui.lm2#L8838):**

```lm2
ui\nuklear\nk_group_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2920](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2920) · [nuklear.h:2931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931) · [node_editor.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L213) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_eefeb4575f6b0fd7"></a>
## `nk_group_get_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `id` | `const_char_ptr` | [in] \| The id of the group to get the scroll position of |
| `x_offset` | `@nk_uint` | [in] \| A pointer to the x offset output (or NULL to ignore) |
| `y_offset` | `@nk_uint` | [in] \| A pointer to the y offset output (or NULL to ignore) |

```c
NK_API void nk_group_get_scroll ( struct nk_context * , const char * id , nk_uint * x_offset , nk_uint * y_offset )
```

# # nk_group_get_scroll Gets the scroll position of the given group. ```c void nk_group_get_scroll(struct nk_context*, const char *id, nk_uint *x_offset, nk_uint *y_offset); ```

Parameter    | Description
-------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_group_get_scroll`](../ui.lm2#L4783):**

```lm2
ui\nuklear\nk_group_get_scroll(input_arg1 input_id input_x_offset input_y_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2985](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2985) · [nuklear.h:2999](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2999) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_81bce14f63f5e337"></a>
## `nk_group_scrolled_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `off` | `@struct_nk_scroll` | [in] \| Both x- and y- scroll offset. Allows for manual scrollbar control |
| `title` | `const_char_ptr` | [in] \| Window unique group title used to both identify and display in the group header |
| `arg4` | `nk_flags` | [in] Combination of nk_panel_flags controlling the group panel behavior. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_group_scrolled_begin ( struct nk_context * , struct nk_scroll * off , const char * title , nk_flags )
```

# # nk_group_scrolled_begin Starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_begin(struct nk_context*, struct nk_scroll *off, const char *title, nk_flags); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape [`nk_group_scrolled_begin`](../ui.lm2#L6772):**

```lm2
ui\nuklear\nk_group_scrolled_begin(input_arg1 input_off input_title input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2953](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2953) · [nuklear.h:2970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2970) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:2966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2966) · [nuklear.h:23490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23490)


<a id="method-capi_45c6dd959d26dcf9"></a>
## `nk_group_scrolled_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_group_scrolled_end ( struct nk_context * )
```

# # nk_group_scrolled_end Ends a widget group after calling nk_group_scrolled_offset_begin or nk_group_scrolled_begin. ```c void nk_group_scrolled_end(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_group_scrolled_end`](../ui.lm2#L8846):**

```lm2
ui\nuklear\nk_group_scrolled_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2972) · [nuklear.h:2983](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2983) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_f4373d9ab0a3625d"></a>
## `nk_group_scrolled_offset_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `x_offset` | `@nk_uint` | [in] \| Scrollbar x-offset to offset all widgets inside the group horizontally. |
| `y_offset` | `@nk_uint` | [in] \| Scrollbar y-offset to offset all widgets inside the group vertically |
| `title` | `const_char_ptr` | [in] \| Window unique group title used to both identify and display in the group header |
| `flags` | `nk_flags` | [in] \| Window flags from the nk_panel_flags section |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_group_scrolled_offset_begin ( struct nk_context * , nk_uint * x_offset , nk_uint * y_offset , const char * title , nk_flags flags )
```

# # nk_group_scrolled_offset_begin starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_offset_begin(struct nk_context*, nk_uint *x_offset, nk_uint *y_offset, const char *title, nk_flags flags); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape [`nk_group_scrolled_offset_begin`](../ui.lm2#L6647):**

```lm2
ui\nuklear\nk_group_scrolled_offset_begin(input_arg1 input_x_offset input_y_offset input_title input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2933](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2933) · [nuklear.h:2951](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2951) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_441e904cfc04e35a"></a>
## `nk_group_set_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `id` | `const_char_ptr` | [in] \| The id of the group to scroll |
| `x_offset` | `nk_uint` | [in] \| The x offset to scroll to |
| `y_offset` | `nk_uint` | [in] \| The y offset to scroll to |

```c
NK_API void nk_group_set_scroll ( struct nk_context * , const char * id , nk_uint x_offset , nk_uint y_offset )
```

# # nk_group_set_scroll Sets the scroll position of the given group. ```c void nk_group_set_scroll(struct nk_context*, const char *id, nk_uint x_offset, nk_uint y_offset); ```

Parameter    | Description
-------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_group_set_scroll`](../ui.lm2#L4694):**

```lm2
ui\nuklear\nk_group_set_scroll(input_arg1 input_id input_x_offset input_y_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3001](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3001) · [nuklear.h:3015](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3015) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ac516eef22e79533"></a>
## `nk_handle_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `nk_handle`.

```c
NK_API nk_handle nk_handle_id ( int )
```

**Native result:** `nk_handle`.

**Call shape [`nk_handle_id`](../ui.lm2#L1676):**

```lm2
ui\nuklear\nk_handle_id(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e63e7ddb46512735"></a>
## `nk_handle_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |

**LMX result type:** `nk_handle`.

```c
NK_API nk_handle nk_handle_ptr ( void * )
```

**Native result:** `nk_handle`.

**Call shape [`nk_handle_ptr`](../ui.lm2#L8345):**

```lm2
ui\nuklear\nk_handle_ptr(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4021](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac591a093b82b70f"></a>
## `nk_hsv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `int` | — |
| `s` | `int` | — |
| `v` | `int` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsv ( int h , int s , int v )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsv`](../ui.lm2#L1698):**

```lm2
ui\nuklear\nk_hsv(input_h input_s input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3980)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e85dd5e94a74ec6b"></a>
## `nk_hsv_bv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsv` | `@const_nk_byte` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsv_bv ( const nk_byte * hsv )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsv_bv`](../ui.lm2#L8364):**

```lm2
ui\nuklear\nk_hsv_bv(input_hsv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3982](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3982)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b10eee5dbe1b1b6"></a>
## `nk_hsv_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `float` | — |
| `s` | `float` | — |
| `v` | `float` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsv_f ( float h , float s , float v )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsv_f`](../ui.lm2#L1573):**

```lm2
ui\nuklear\nk_hsv_f(input_h input_s input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3983](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3983)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfa0d71a8a80a6cb"></a>
## `nk_hsv_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsv` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsv_fv ( const float * hsv )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsv_fv`](../ui.lm2#L999):**

```lm2
ui\nuklear\nk_hsv_fv(input_hsv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3984](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3984)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b2276d440ccf77c"></a>
## `nk_hsv_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsv` | `const_int_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsv_iv ( const int * hsv )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsv_iv`](../ui.lm2#L1054):**

```lm2
ui\nuklear\nk_hsv_iv(input_hsv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3981](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3981)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa6e6d83a5557c22"></a>
## `nk_hsva`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `int` | — |
| `s` | `int` | — |
| `v` | `int` | — |
| `a` | `int` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsva ( int h , int s , int v , int a )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsva`](../ui.lm2#L1713):**

```lm2
ui\nuklear\nk_hsva(input_h input_s input_v input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3986](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3986)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31f38fcb2ee37a18"></a>
## `nk_hsva_bv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva` | `@const_nk_byte` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsva_bv ( const nk_byte * hsva )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsva_bv`](../ui.lm2#L8373):**

```lm2
ui\nuklear\nk_hsva_bv(input_hsva)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3988)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d864a24d1cf154dc"></a>
## `nk_hsva_colorf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `float` | — |
| `s` | `float` | — |
| `v` | `float` | — |
| `a` | `float` | — |

**LMX result type:** `struct_nk_colorf`.

```c
NK_API struct nk_colorf nk_hsva_colorf ( float h , float s , float v , float a )
```

**Native result:** `struct nk_colorf`.

**Call shape [`nk_hsva_colorf`](../ui.lm2#L1603):**

```lm2
ui\nuklear\nk_hsva_colorf(input_h input_s input_v input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3975)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c9a377283576eae"></a>
## `nk_hsva_colorfv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_colorf`.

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

**Call shape [`nk_hsva_colorfv`](../ui.lm2#L990):**

```lm2
ui\nuklear\nk_hsva_colorfv(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3976) · [overview.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L472)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71aa825ef40148bd"></a>
## `nk_hsva_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `float` | — |
| `s` | `float` | — |
| `v` | `float` | — |
| `a` | `float` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsva_f ( float h , float s , float v , float a )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsva_f`](../ui.lm2#L1588):**

```lm2
ui\nuklear\nk_hsva_f(input_h input_s input_v input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3989](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3989)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62e15260e9cee9f3"></a>
## `nk_hsva_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsva_fv ( const float * hsva )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsva_fv`](../ui.lm2#L1008):**

```lm2
ui\nuklear\nk_hsva_fv(input_hsva)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3990](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3990)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2f1b99486e11ee3"></a>
## `nk_hsva_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsva` | `const_int_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_hsva_iv ( const int * hsva )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_hsva_iv`](../ui.lm2#L1063):**

```lm2
ui\nuklear\nk_hsva_iv(input_hsva)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3987](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3987)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7e2746b8228d7724"></a>
## `nk_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |

```c
NK_API void nk_image ( struct nk_context * , struct nk_image )
```

**Native result:** `void`.

**Call shape [`nk_image`](../ui.lm2#L6889):**

```lm2
ui\nuklear\nk_image(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3364](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3364) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_27604de57003ef01"></a>
## `nk_image_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_image_color ( struct nk_context * , struct nk_image , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_image_color`](../ui.lm2#L7125):**

```lm2
ui\nuklear\nk_image_color(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3365](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3365) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_08caa56742bf1d25"></a>
## `nk_image_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | — |

**LMX result type:** `struct_nk_image`.

```c
NK_API struct nk_image nk_image_handle ( nk_handle )
```

**Native result:** `struct nk_image`.

**Call shape [`nk_image_handle`](../ui.lm2#L8214):**

```lm2
ui\nuklear\nk_image_handle(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4023](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4023)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3271304776b223c3"></a>
## `nk_image_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `struct_nk_image`.

```c
NK_API struct nk_image nk_image_id ( int )
```

**Native result:** `struct nk_image`.

**Call shape [`nk_image_id`](../ui.lm2#L1685):**

```lm2
ui\nuklear\nk_image_id(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4025](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4025)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17d4d056724d1516"></a>
## `nk_image_is_subimage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@const_struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_image_is_subimage ( const struct nk_image * img )
```

**Native result:** `nk_bool`.

**Call shape [`nk_image_is_subimage`](../ui.lm2#L8641):**

```lm2
ui\nuklear\nk_image_is_subimage(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4026](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4026) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_06ec17d396adfa6e"></a>
## `nk_image_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |

**LMX result type:** `struct_nk_image`.

```c
NK_API struct nk_image nk_image_ptr ( void * )
```

**Native result:** `struct nk_image`.

**Call shape [`nk_image_ptr`](../ui.lm2#L8354):**

```lm2
ui\nuklear\nk_image_ptr(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4024](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4024)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49f6b38ad3558d85"></a>
## `nk_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `arg2` | `@const_struct_nk_allocator` | [in] Must point to a previously allocated memory allocator |
| `arg3` | `@const_struct_nk_user_font` | [in] Must point to a previously initialized font handle for more info look at font documentation |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_init`](../ui.lm2#L6312):**

```lm2
ui\nuklear\nk_init(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L627) · [nuklear.h:645](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645) · [nuklear.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L639) · [nuklear.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L640) · [nuklear.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L641)


<a id="method-capi_0d577a8be5aa08e0"></a>
## `nk_init_custom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `cmds` | `@struct_nk_buffer` | [in] Must point to a previously initialized memory buffer either fixed or dynamic to store draw commands into |
| `pool` | `@struct_nk_buffer` | [in] Must point to a previously initialized memory buffer either fixed or dynamic to store windows, panels and tables |
| `arg4` | `@const_struct_nk_user_font` | [in] Must point to a previously initialized font handle for more info look at font documentation |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_init_custom`](../ui.lm2#L6668):**

```lm2
ui\nuklear\nk_init_custom(input_arg1 input_cmds input_pool input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L647) · [nuklear.h:665](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665) · [nuklear.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L658) · [nuklear.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L661)


<a id="method-capi_24bfb7f80e50d418"></a>
## `nk_init_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `arg2` | `@const_struct_nk_user_font` | [in] Must point to a previously initialized font handle for more info look at font documentation |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_init_default`](../ui.lm2#L6557):**

```lm2
ui\nuklear\nk_init_default(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L584) · [nuklear.h:600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600) · [nuklear.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L595) · [nuklear.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L596)


<a id="method-capi_08f70698b1f2d195"></a>
## `nk_init_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `memory` | `@` | [in] \| Must point to a previously allocated memory block |
| `size` | `nk_size` | [in] \| Must contain the total size of memory |
| `arg4` | `@const_struct_nk_user_font` | [in] Must point to a previously initialized font handle for more info look at font documentation |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_init_fixed`](../ui.lm2#L6293):**

```lm2
ui\nuklear\nk_init_fixed(input_arg1 input_memory input_size input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:602](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L602) · [nuklear.h:625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625) · [nuklear.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L618) · [nuklear.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L621)


<a id="method-capi_4d56cd26de1674ab"></a>
## `nk_input_any_mouse_click_in_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_any_mouse_click_in_rect ( const struct nk_input * , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_any_mouse_click_in_rect`](../ui.lm2#L2583):**

```lm2
ui\nuklear\nk_input_any_mouse_click_in_rect(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4966](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4966) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_ed63e76093658728"></a>
## `nk_input_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_input_begin ( struct nk_context * )
```

Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.

```c
void nk_input_begin(struct nk_context*);
```

**Native result:** `void`.

**Call shape [`nk_input_begin`](../ui.lm2#L8854):**

```lm2
ui\nuklear\nk_input_begin(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L835) · [nuklear.h:846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_b4630e8e1da6baa5"></a>
## `nk_input_button`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |
| `arg2` | `enum_nk_buttons` | [in] Must be any value specified in enum `nk_buttons` that needs to be mirrored |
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

**Call shape [`nk_input_button`](../ui.lm2#L5129):**

```lm2
ui\nuklear\nk_input_button(input_arg1 input_arg2 input_x input_y input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:876](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L876) · [nuklear.h:890](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L890) · [nuklear.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L884) · [nuklear.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L885)


<a id="method-capi_97c6f2dfbb6c9b56"></a>
## `nk_input_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |
| `arg2` | `char` | [in] Must be a single ASCII character preferable one that can be printed |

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

**Call shape [`nk_input_char`](../ui.lm2#L3389):**

```lm2
ui\nuklear\nk_input_char(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L908) · [nuklear.h:924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924) · [nuklear.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L921) · [nuklear.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L922)


<a id="method-capi_21e730ebd98c38d0"></a>
## `nk_input_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |

```c
NK_API void nk_input_end ( struct nk_context * )
```

End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.

```c
void nk_input_end(struct nk_context *ctx);
```

**Native result:** `void`.

**Call shape [`nk_input_end`](../ui.lm2#L8861):**

```lm2
ui\nuklear\nk_input_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L957) · [nuklear.h:968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968) · [nuklear.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L966)


<a id="method-capi_7a7545ccb702493b"></a>
## `nk_input_glyph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |
| `arg2` | `const_nk_glyph` | [in] UTF-32 unicode codepoint |

```c
NK_API void nk_input_glyph ( struct nk_context * , const nk_glyph )
```

Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.

**Native result:** `void`.

note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

```c
void nk_input_glyph(struct nk_context *ctx, const nk_glyph g);
```

**Call shape [`nk_input_glyph`](../ui.lm2#L5087):**

```lm2
ui\nuklear\nk_input_glyph(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:926](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L926) · [nuklear.h:939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L939) · [nuklear.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L936) · [nuklear.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L937)


<a id="method-capi_f583d75d667aab78"></a>
## `nk_input_has_mouse_click`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_has_mouse_click ( const struct nk_input * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_has_mouse_click`](../ui.lm2#L2450):**

```lm2
ui\nuklear\nk_input_has_mouse_click(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_464727fac2af597f"></a>
## `nk_input_has_mouse_click_down_in_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `down` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_has_mouse_click_down_in_rect`](../ui.lm2#L2527):**

```lm2
ui\nuklear\nk_input_has_mouse_click_down_in_rect(input_arg1 input_arg2 input_arg3 input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4963](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4963) · [node_editor.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L234) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_d5df41636853b6eb"></a>
## `nk_input_has_mouse_click_in_button_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_has_mouse_click_in_button_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_has_mouse_click_in_button_rect`](../ui.lm2#L2486):**

```lm2
ui\nuklear\nk_input_has_mouse_click_in_button_rect(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4962](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4962) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_68d43e2cdb6ef8d8"></a>
## `nk_input_has_mouse_click_in_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_has_mouse_click_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_has_mouse_click_in_rect`](../ui.lm2#L2494):**

```lm2
ui\nuklear\nk_input_has_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4961](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4961) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_4e8dd2f6a89c5a4a"></a>
## `nk_input_is_key_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_keys` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_key_down ( const struct nk_input * , enum nk_keys )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_key_down`](../ui.lm2#L2556):**

```lm2
ui\nuklear\nk_input_is_key_down(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_9e704cbe91da003f"></a>
## `nk_input_is_key_pressed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_keys` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_key_pressed ( const struct nk_input * , enum nk_keys )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_key_pressed`](../ui.lm2#L2563):**

```lm2
ui\nuklear\nk_input_is_key_pressed(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_9d2de3c33ee982fd"></a>
## `nk_input_is_key_released`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_keys` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_key_released ( const struct nk_input * , enum nk_keys )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_key_released`](../ui.lm2#L2570):**

```lm2
ui\nuklear\nk_input_is_key_released(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4979](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_bd1c6c553d849b36"></a>
## `nk_input_is_mouse_click_down_in_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `id` | `enum_nk_buttons` | — |
| `b` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `down` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_mouse_click_down_in_rect ( const struct nk_input * i , enum nk_buttons id , struct nk_rect b , nk_bool down )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_mouse_click_down_in_rect`](../ui.lm2#L2543):**

```lm2
ui\nuklear\nk_input_is_mouse_click_down_in_rect(input_i input_id input_b input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4965](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4965) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_c772194526f8abd5"></a>
## `nk_input_is_mouse_click_in_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_mouse_click_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_mouse_click_in_rect`](../ui.lm2#L2502):**

```lm2
ui\nuklear\nk_input_is_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4964](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4964) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_74362c17943e7200"></a>
## `nk_input_is_mouse_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_is_mouse_down`](../ui.lm2#L2457):**

```lm2
ui\nuklear\nk_input_is_mouse_down(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975) · [node_editor.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L335) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_1861e8d57a8ee7d4"></a>
## `nk_input_is_mouse_hovering_delay_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `arg2` | `struct_nk_rect` | [in] The rect area you're checking against |
| `arg3` | `@float` | [in\|out] Must point to a float used to track the total seconds hovered across frames |
| `arg4` | `float` | [in] The wait time in seconds |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_mouse_hovering_delay_rect ( const struct nk_context * , struct nk_rect , float * , float )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_mouse_hovering_delay_rect`](../ui.lm2#L2311):**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4970) · [nuklear.h:18520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18520) · [nuklear.h:18521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18521) · [nuklear.h:18522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18522) · [nuklear.h:18523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18523)


<a id="method-capi_1039e1176058c92e"></a>
## `nk_input_is_mouse_hovering_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_is_mouse_hovering_rect`](../ui.lm2#L2590):**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_rect(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4968) · [node_editor.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L260) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_c11fdfabd399bc11"></a>
## `nk_input_is_mouse_hovering_still_delay_clicked_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `arg2` | `struct_nk_rect` | [in] The rect area you're checking against |
| `arg3` | `@float` | [in\|out] Must point to a float used to track the total seconds hovered across frames |
| `arg4` | `float` | [in] The wait time in seconds |
| `arg5` | `@nk_bool` | [in\|out] Must point to an nk_bool used to indicate whether the item in question has been clicked (reset to false internally on mouse motion) |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_mouse_hovering_still_delay_clicked_rect ( const struct nk_context * , struct nk_rect , float * , float , nk_bool * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_mouse_hovering_still_delay_clicked_rect`](../ui.lm2#L2338):**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_still_delay_clicked_rect(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4972) · [nuklear.h:18593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18593) · [nuklear.h:18594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18594) · [nuklear.h:18595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18595) · [nuklear.h:18596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18596) · [nuklear.h:18597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18597)


<a id="method-capi_efec70ec48a28bac"></a>
## `nk_input_is_mouse_hovering_still_delay_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | [in] Must point to an either stack or heap allocated `nk_context` struct |
| `arg2` | `struct_nk_rect` | [in] The rect area you're checking against |
| `arg3` | `@float` | [in\|out] Must point to a float used to track the total seconds hovered across frames |
| `arg4` | `float` | [in] The wait time in seconds |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_is_mouse_hovering_still_delay_rect`](../ui.lm2#L2319):**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_still_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4971](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4971) · [overview.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L891) · [nuklear.h:18553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18553) · [nuklear.h:18554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18554) · [nuklear.h:18555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18555) · [nuklear.h:18556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18556)


<a id="method-capi_6f3b94e022234f63"></a>
## `nk_input_is_mouse_hovering_still_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_mouse_hovering_still_rect ( const struct nk_input * , struct nk_rect )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_mouse_hovering_still_rect`](../ui.lm2#L2597):**

```lm2
ui\nuklear\nk_input_is_mouse_hovering_still_rect(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4969](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4969) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_528c2ca2d5124a46"></a>
## `nk_input_is_mouse_moved`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_input_is_mouse_moved ( const struct nk_input * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_input_is_mouse_moved`](../ui.lm2#L8652):**

```lm2
ui\nuklear\nk_input_is_mouse_moved(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_68c2fd4c63cab2fa"></a>
## `nk_input_is_mouse_pressed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_is_mouse_pressed`](../ui.lm2#L2464):**

```lm2
ui\nuklear\nk_input_is_mouse_pressed(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976) · [overview.c:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1498) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_2cec70e455b1cfb0"></a>
## `nk_input_is_mouse_prev_hovering_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_is_mouse_prev_hovering_rect`](../ui.lm2#L2604):**

```lm2
ui\nuklear\nk_input_is_mouse_prev_hovering_rect(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4967](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4967) · [overview.c:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1352) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_6c29172f4ff28a2b"></a>
## `nk_input_is_mouse_released`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_is_mouse_released`](../ui.lm2#L2471):**

```lm2
ui\nuklear\nk_input_is_mouse_released(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977) · [node_editor.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L259) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)


<a id="method-capi_9aa49e8dcd45ec22"></a>
## `nk_input_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_keys` | [in] Nuklear logical key whose pressed/released state is being copied from the application input event. |
| `down` | `nk_bool` | [in] Must be 0 for key is up and 1 for key is down |

```c
NK_API void nk_input_key ( struct nk_context * , enum nk_keys , nk_bool down )
```

Mirrors the state of a specific key to nuklear

```c
void nk_input_key(struct nk_context*, enum nk_keys key, nk_bool down);
```

**Native result:** `void`.

**Call shape [`nk_input_key`](../ui.lm2#L5225):**

```lm2
ui\nuklear\nk_input_key(input_arg1 input_arg2 input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L862) · [nuklear.h:874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L871) · [nuklear.h:18337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18337)


<a id="method-capi_4c23222a9cbe76be"></a>
## `nk_input_motion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |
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

**Call shape [`nk_input_motion`](../ui.lm2#L5951):**

```lm2
ui\nuklear\nk_input_motion(input_arg1 input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L848) · [nuklear.h:860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860) · [nuklear.h:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L856)


<a id="method-capi_c75069b08a92e28c"></a>
## `nk_input_mouse_clicked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_input` | Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state. |
| `arg2` | `enum_nk_buttons` | — |
| `arg3` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_input_mouse_clicked`](../ui.lm2#L2510):**

```lm2
ui\nuklear\nk_input_mouse_clicked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4974](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974) · [node_editor.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L197) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_a5ea3929d14bdd72"></a>
## `nk_input_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |
| `val` | `struct_nk_vec2` | [in] \| vector with both X- as well as Y-scroll value |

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

**Call shape [`nk_input_scroll`](../ui.lm2#L7167):**

```lm2
ui\nuklear\nk_input_scroll(input_arg1 input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:892](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L892) · [nuklear.h:906](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L906) · [nuklear.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L903)


<a id="method-capi_588a399f23546598"></a>
## `nk_input_unicode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_rune` | — |

```c
NK_API void nk_input_unicode ( struct nk_context * , nk_rune )
```

Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

**Native result:** `void`.

note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

```c
void nk_input_unicode(struct nk_context*, nk_rune rune);
```

**Call shape [`nk_input_unicode`](../ui.lm2#L6205):**

```lm2
ui\nuklear\nk_input_unicode(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L941) · [nuklear.h:955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_c39c3e6581821802"></a>
## `nk_item_is_any_active`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_item_is_any_active`](../ui.lm2#L8498):**

```lm2
ui\nuklear\nk_item_is_any_active(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1972) · [nuklear.h:1988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)


<a id="method-capi_d1a5123aba165859"></a>
## `nk_knob_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min` | `float` | — |
| `val` | `@float` | — |
| `max` | `float` | — |
| `step` | `float` | — |
| `zero_direction` | `enum_nk_heading` | — |
| `dead_zone_degrees` | `float` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_knob_float`](../ui.lm2#L5925):**

```lm2
ui\nuklear\nk_knob_float(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3488) · [overview.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L308) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3a1adb3d0c8396ac"></a>
## `nk_knob_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min` | `int` | — |
| `val` | `@int` | — |
| `max` | `int` | — |
| `step` | `int` | — |
| `zero_direction` | `enum_nk_heading` | — |
| `dead_zone_degrees` | `float` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_knob_int`](../ui.lm2#L6012):**

```lm2
ui\nuklear\nk_knob_int(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3489](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3489) · [overview.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L306) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_cf9b8cffa70c7e72"></a>
## `nk_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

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

**Call shape [`nk_label`](../ui.lm2#L4467):**

```lm2
ui\nuklear\nk_label(input_arg1 input_arg2 input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3360](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3360) · [overview.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L128) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3a2555cb527745af"></a>
## `nk_label_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_label_colored`](../ui.lm2#L4623):**

```lm2
ui\nuklear\nk_label_colored(input_arg1 input_arg2 input_align input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3361](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3361) · [overview.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L183) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_a896947815831ed7"></a>
## `nk_label_colored_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_label_colored_wrap ( struct nk_context * , const char * , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_label_colored_wrap`](../ui.lm2#L4814):**

```lm2
ui\nuklear\nk_label_colored_wrap(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3363](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3363) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_07e12c9c4381649b"></a>
## `nk_label_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |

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

**Call shape [`nk_label_wrap`](../ui.lm2#L3401):**

```lm2
ui\nuklear\nk_label_wrap(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3362](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3362) · [overview.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L188) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_45c7b63a64550282"></a>
## `nk_labelf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `arg3` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
NK_API void nk_labelf ( struct nk_context * , nk_flags , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 3 )
```

**Native result:** `void`.

**Call form `nk_labelf`:** variadic arguments require a finite typed specialization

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

Source: [nuklear.h:3367](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3367) · [overview.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L296) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_57ace5f7d5ee8060"></a>
## `nk_labelf_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg4` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
NK_API void nk_labelf_colored ( struct nk_context * , nk_flags , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 4 )
```

**Native result:** `void`.

**Call form `nk_labelf_colored`:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3368](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3368) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_76391607b4a98198"></a>
## `nk_labelf_colored_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg3` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
NK_API void nk_labelf_colored_wrap ( struct nk_context * , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 3 )
```

**Native result:** `void`.

**Call form `nk_labelf_colored_wrap`:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3370](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3370) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_63eaa9e53fa9bfee"></a>
## `nk_labelf_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
NK_API void nk_labelf_wrap ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 2 )
```

**Native result:** `void`.

**Call form `nk_labelf_wrap`:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3369](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3369) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1ca64723801b2bc0"></a>
## `nk_labelfv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `arg3` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `arg4` | `va_list` | — |

```c
NK_API void nk_labelfv ( struct nk_context * , nk_flags , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 3 )
```

**Native result:** `void`.

**Call shape [`nk_labelfv`](../ui.lm2#L6086):**

```lm2
ui\nuklear\nk_labelfv(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3371](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3371) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_9543c4f00706c5f4"></a>
## `nk_labelfv_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `nk_flags` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg4` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `arg5` | `va_list` | — |

```c
NK_API void nk_labelfv_colored ( struct nk_context * , nk_flags , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 4 )
```

**Native result:** `void`.

**Call shape [`nk_labelfv_colored`](../ui.lm2#L6162):**

```lm2
ui\nuklear\nk_labelfv_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3372](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3372) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_3d2d53c19fab1b17"></a>
## `nk_labelfv_colored_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg3` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `arg4` | `va_list` | — |

```c
NK_API void nk_labelfv_colored_wrap ( struct nk_context * , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 3 )
```

**Native result:** `void`.

**Call shape [`nk_labelfv_colored_wrap`](../ui.lm2#L6846):**

```lm2
ui\nuklear\nk_labelfv_colored_wrap(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3374](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3374) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_8afa410dc11140a2"></a>
## `nk_labelfv_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `arg3` | `va_list` | — |

```c
NK_API void nk_labelfv_wrap ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 2 )
```

**Native result:** `void`.

**Call shape [`nk_labelfv_wrap`](../ui.lm2#L6263):**

```lm2
ui\nuklear\nk_labelfv_wrap(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3373](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3373) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_c93a3845fd63d1c1"></a>
## `nk_layout_ratio_from_pixel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `pixel_width` | `float` | — |

**LMX result type:** `float`.

```c
NK_API float nk_layout_ratio_from_pixel ( const struct nk_context * ctx , float pixel_width )
```

Utility functions to calculate window ratio from pixel size

```c
float nk_layout_ratio_from_pixel(struct nk_context*, float pixel_width);
```

**Result:** `nk_rect` with both position and size of the next row

**Call shape [`nk_layout_ratio_from_pixel`](../ui.lm2#L2213):**

```lm2
ui\nuklear\nk_layout_ratio_from_pixel(input_ctx input_pixel_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2490](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2490) · [nuklear.h:2503](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2503)


<a id="method-capi_0dc5b9531e1e6563"></a>
## `nk_layout_reset_min_row_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_layout_reset_min_row_height ( struct nk_context * )
```

Reset the currently used minimum row height back to `font_height + text_padding + padding` ```c void nk_layout_reset_min_row_height(struct nk_context*); ```

**Native result:** `void`.

**Call shape [`nk_layout_reset_min_row_height`](../ui.lm2#L8869):**

```lm2
ui\nuklear\nk_layout_reset_min_row_height(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2466) · [nuklear.h:2474](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2474) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8c322fbaed76900a"></a>
## `nk_layout_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_layout_format` | [in] Column sizing convention: NK_DYNAMIC uses fractions of available width; NK_STATIC uses fixed pixel widths. |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `cols` | `int` | — |
| `ratio` | `const_float_ptr` | — |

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

**Call shape [`nk_layout_row`](../ui.lm2#L5280):**

```lm2
ui\nuklear\nk_layout_row(input_arg1 input_arg2 input_height input_cols input_ratio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2578](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2578) · [nuklear.h:2591](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2591) · [overview.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L295) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2587) · [nuklear.h:22477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L22477)


<a id="method-capi_64c50adda544caa5"></a>
## `nk_layout_row_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `fmt` | `enum_nk_layout_format` | [in] \| either `NK_DYNAMIC` for window ratio or `NK_STATIC` for fixed size columns |
| `row_height` | `float` | — |
| `cols` | `int` | — |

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

**Call shape [`nk_layout_row_begin`](../ui.lm2#L5260):**

```lm2
ui\nuklear\nk_layout_row_begin(input_ctx input_fmt input_row_height input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2538](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2538) · [nuklear.h:2551](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2551) · [overview.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L44)


<a id="method-capi_9ab58dae79083606"></a>
## `nk_layout_row_dynamic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `cols` | `int` | — |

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

**Call shape [`nk_layout_row_dynamic`](../ui.lm2#L5865):**

```lm2
ui\nuklear\nk_layout_row_dynamic(input_ctx input_height input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2505) · [nuklear.h:2519](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2519) · [calculator.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L17)


<a id="method-capi_483b2ca832fbd497"></a>
## `nk_layout_row_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_layout_row_end`](../ui.lm2#L8876):**

```lm2
ui\nuklear\nk_layout_row_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2566](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2566) · [nuklear.h:2576](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2576) · [overview.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L590) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_e924f453a39a8dcf"></a>
## `nk_layout_row_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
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

**Call shape [`nk_layout_row_push`](../ui.lm2#L5774):**

```lm2
ui\nuklear\nk_layout_row_push(input_arg1 input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2553](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2553) · [nuklear.h:2564](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2564) · [overview.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L45) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d61d31e1c212e3d2"></a>
## `nk_layout_row_static`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `item_width` | `int` | — |
| `cols` | `int` | — |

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

**Call shape [`nk_layout_row_static`](../ui.lm2#L5883):**

```lm2
ui\nuklear\nk_layout_row_static(input_ctx input_height input_item_width input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2521](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2521) · [nuklear.h:2536](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2536) · [overview.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L187)


<a id="method-capi_aedf8f97e4515b68"></a>
## `nk_layout_row_template_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `row_height` | `float` | — |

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

**Call shape [`nk_layout_row_template_begin`](../ui.lm2#L5761):**

```lm2
ui\nuklear\nk_layout_row_template_begin(input_arg1 input_row_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2593](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2593) · [nuklear.h:2605](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2605) · [overview.c:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1049) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_f38025e5bebf887d"></a>
## `nk_layout_row_template_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_layout_row_template_end`](../ui.lm2#L8884):**

```lm2
ui\nuklear\nk_layout_row_template_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2649](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2649) · [nuklear.h:2660](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2660) · [overview.c:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1053) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_96d583d0b18f9b8a"></a>
## `nk_layout_row_template_push_dynamic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_layout_row_template_push_dynamic`](../ui.lm2#L8892):**

```lm2
ui\nuklear\nk_layout_row_template_push_dynamic(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2607](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2607) · [nuklear.h:2619](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2619) · [overview.c:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1050) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_5e47731525dc6e69"></a>
## `nk_layout_row_template_push_static`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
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

**Call shape [`nk_layout_row_template_push_static`](../ui.lm2#L5799):**

```lm2
ui\nuklear\nk_layout_row_template_push_static(input_arg1 input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2635) · [nuklear.h:2647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2647) · [overview.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1052) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4a052d8a50d0914a"></a>
## `nk_layout_row_template_push_variable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min_width` | `float` | — |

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

**Call shape [`nk_layout_row_template_push_variable`](../ui.lm2#L5748):**

```lm2
ui\nuklear\nk_layout_row_template_push_variable(input_arg1 input_min_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2621](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2621) · [nuklear.h:2633](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2633) · [overview.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1051) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2b39f40fca9905e4"></a>
## `nk_layout_set_min_row_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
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

**Call shape [`nk_layout_set_min_row_height`](../ui.lm2#L5735):**

```lm2
ui\nuklear\nk_layout_set_min_row_height(input_arg1 input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2452](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2452) · [nuklear.h:2464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2464) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_f3ec732a44bcf670"></a>
## `nk_layout_space_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_layout_format` | [in] Coordinate convention for freely placed widgets: NK_DYNAMIC uses relative ratios; NK_STATIC uses pixel coordinates and sizes. |
| `height` | `float` | [in] \| Holds height of each widget in row or zero for auto layouting |
| `widget_count` | `int` | — |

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

**Call shape [`nk_layout_space_begin`](../ui.lm2#L5244):**

```lm2
ui\nuklear\nk_layout_space_begin(input_arg1 input_arg2 input_height input_widget_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2662](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2662) · [nuklear.h:2676](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2676) · [node_editor.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L168) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:2672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2672) · [nuklear.h:22654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L22654)


<a id="method-capi_e36226d25a3be3ff"></a>
## `nk_layout_space_bounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_layout_space_bounds`](../ui.lm2#L8559):**

```lm2
ui\nuklear\nk_layout_space_bounds(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2705](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2705) · [nuklear.h:2718](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2718) · [node_editor.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L171)


<a id="method-capi_9371993d4c5c4296"></a>
## `nk_layout_space_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_layout_space_end`](../ui.lm2#L8899):**

```lm2
ui\nuklear\nk_layout_space_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2692) · [nuklear.h:2703](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2703) · [node_editor.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L331) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a9695fa654c36aa6"></a>
## `nk_layout_space_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `bounds` | `struct_nk_rect` | [in] \| Position and size in layout space local coordinates |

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

**Call shape [`nk_layout_space_push`](../ui.lm2#L7155):**

```lm2
ui\nuklear\nk_layout_space_push(input_arg1 input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2678](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2678) · [nuklear.h:2690](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2690) · [node_editor.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L188) · [nuklear.h:2687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2687)


<a id="method-capi_6f57cc3f1aa15671"></a>
## `nk_layout_space_rect_to_local`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `bounds` | `struct_nk_rect` | [in] \| Rectangle to convert from layout space into screen space |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_layout_space_rect_to_local`](../ui.lm2#L2285):**

```lm2
ui\nuklear\nk_layout_space_rect_to_local(input_ctx input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2768](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2768) · [nuklear.h:2782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2782) · [node_editor.c:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L219)


<a id="method-capi_d925e97217e6fa61"></a>
## `nk_layout_space_rect_to_screen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `bounds` | `struct_nk_rect` | [in] \| Rectangle to convert from layout space into screen space |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_layout_space_rect_to_screen`](../ui.lm2#L2295):**

```lm2
ui\nuklear\nk_layout_space_rect_to_screen(input_ctx input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2752) · [nuklear.h:2766](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2766) · [node_editor.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L199)


<a id="method-capi_337d25efc26bb5b1"></a>
## `nk_layout_space_to_local`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `vec` | `struct_nk_vec2` | [in] \| Position to convert from screen space into layout coordinate space |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_layout_space_to_local ( const struct nk_context * ctx , struct nk_vec2 vec )
```

# # nk_layout_space_to_local Converts vector from layout space into screen space ```c struct nk_vec2 nk_layout_space_to_local(struct nk_context*, struct nk_vec2); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** transformed `nk_vec2` in layout space coordinates

**Call shape [`nk_layout_space_to_local`](../ui.lm2#L2354):**

```lm2
ui\nuklear\nk_layout_space_to_local(input_ctx input_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2736](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2736) · [nuklear.h:2750](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2750)


<a id="method-capi_c5538d4193524ca5"></a>
## `nk_layout_space_to_screen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |
| `vec` | `struct_nk_vec2` | [in] \| Position to convert from layout space into screen coordinate space |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_layout_space_to_screen`](../ui.lm2#L2364):**

```lm2
ui\nuklear\nk_layout_space_to_screen(input_ctx input_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2720](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2720) · [nuklear.h:2734](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2734) · [node_editor.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L285)


<a id="method-capi_b92f234577a874cc"></a>
## `nk_layout_widget_bounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_begin_xxx` |

**LMX result type:** `struct_nk_rect`.

```c
NK_API struct nk_rect nk_layout_widget_bounds ( const struct nk_context * ctx )
```

Returns the width of the next row allocate by one of the layouting functions

```c
struct nk_rect nk_layout_widget_bounds(struct nk_context*);
```

**Result:** `nk_rect` with both position and size of the next row

**Call shape [`nk_layout_widget_bounds`](../ui.lm2#L8567):**

```lm2
ui\nuklear\nk_layout_widget_bounds(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2476](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2476) · [nuklear.h:2488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2488)


<a id="method-capi_568dfb5b2c633ded"></a>
## `nk_link_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_link_label`](../ui.lm2#L4503):**

```lm2
ui\nuklear\nk_link_label(input_arg1 input_title input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3389](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3389) · [overview.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L197) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_7ec7098709a3eb58"></a>
## `nk_link_label_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_link_label_colored`](../ui.lm2#L4639):**

```lm2
ui\nuklear\nk_link_label_colored(input_arg1 input_title input_align input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3399](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3399) · [overview.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L203) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_5764aa74f3f74a67"></a>
## `nk_link_label_hover_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_link_label_hover_underline`](../ui.lm2#L4511):**

```lm2
ui\nuklear\nk_link_label_hover_underline(input_arg1 input_title input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3395](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3395) · [overview.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L199) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d1db771203565e44"></a>
## `nk_link_label_no_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_link_label_no_underline`](../ui.lm2#L4519):**

```lm2
ui\nuklear\nk_link_label_no_underline(input_arg1 input_title input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3397](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3397) · [overview.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L201) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_fe74c865ea6def95"></a>
## `nk_link_label_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_link` | — |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_label_styled ( struct nk_context * , const struct nk_style_link * , const char * title , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_label_styled`](../ui.lm2#L6541):**

```lm2
ui\nuklear\nk_link_label_styled(input_arg1 input_arg2 input_title input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3391](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3391) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4f7e58ba110b7285"></a>
## `nk_link_label_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `arg4` | `enum_nk_link_underline` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_label_underline ( struct nk_context * , const char * title , nk_flags align , enum nk_link_underline )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_label_underline`](../ui.lm2#L4554):**

```lm2
ui\nuklear\nk_link_label_underline(input_arg1 input_title input_align input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3393](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3393) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_94c50a73d82209bf"></a>
## `nk_link_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_text ( struct nk_context * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_text`](../ui.lm2#L4029):**

```lm2
ui\nuklear\nk_link_text(input_arg1 input_title input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3388](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3388) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_5344749a54a2ff5e"></a>
## `nk_link_text_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |
| `align` | `nk_flags` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_text_colored ( struct nk_context * , const char * title , int len , nk_flags align , struct nk_color )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_text_colored`](../ui.lm2#L4161):**

```lm2
ui\nuklear\nk_link_text_colored(input_arg1 input_title input_len input_align input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3398](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3398) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_1534efba5304cc11"></a>
## `nk_link_text_hover_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_text_hover_underline ( struct nk_context * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_text_hover_underline`](../ui.lm2#L4038):**

```lm2
ui\nuklear\nk_link_text_hover_underline(input_arg1 input_title input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3394](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3394) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_7c1a3190459d4c0a"></a>
## `nk_link_text_no_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_text_no_underline ( struct nk_context * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_text_no_underline`](../ui.lm2#L4047):**

```lm2
ui\nuklear\nk_link_text_no_underline(input_arg1 input_title input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3396](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3396) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1be9400aaee9ee4c"></a>
## `nk_link_text_styled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_style_link` | — |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_text_styled ( struct nk_context * , const struct nk_style_link * , const char * title , int len , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_text_styled`](../ui.lm2#L6524):**

```lm2
ui\nuklear\nk_link_text_styled(input_arg1 input_arg2 input_title input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3390](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3390) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2ae17296c103b0dc"></a>
## `nk_link_text_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `len` | `int` | — |
| `align` | `nk_flags` | — |
| `arg5` | `enum_nk_link_underline` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_link_text_underline ( struct nk_context * , const char * title , int len , nk_flags align , enum nk_link_underline )
```

**Native result:** `nk_bool`.

**Call shape [`nk_link_text_underline`](../ui.lm2#L4066):**

```lm2
ui\nuklear\nk_link_text_underline(input_arg1 input_title input_len input_align input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3392](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3392) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8351092d0cc2791f"></a>
## `nk_list_view_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `out` | `@struct_nk_list_view` | — |
| `id` | `const_char_ptr` | — |
| `arg4` | `nk_flags` | — |
| `row_height` | `int` | — |
| `row_count` | `int` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_list_view_begin ( struct nk_context * , struct nk_list_view * out , const char * id , nk_flags , int row_height , int row_count )
```

**Native result:** `nk_bool`.

**Call shape [`nk_list_view_begin`](../ui.lm2#L6751):**

```lm2
ui\nuklear\nk_list_view_begin(input_arg1 input_out input_id input_arg4 input_row_height input_row_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3302](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1a59149d7f1a8fbd"></a>
## `nk_list_view_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_list_view` | — |

```c
NK_API void nk_list_view_end ( struct nk_list_view * )
```

**Native result:** `void`.

**Call shape [`nk_list_view_end`](../ui.lm2#L9065):**

```lm2
ui\nuklear\nk_list_view_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3303](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28eecd3368adbfe7"></a>
## `nk_menu_begin_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_image ( struct nk_context * , const char * , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_image`](../ui.lm2#L4861):**

```lm2
ui\nuklear\nk_menu_begin_image(input_arg1 input_arg2 input_arg3 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3862) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_87e2c9e27229c15e"></a>
## `nk_menu_begin_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `arg4` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_image_label ( struct nk_context * , const char * , nk_flags align , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_image_label`](../ui.lm2#L4659):**

```lm2
ui\nuklear\nk_menu_begin_image_label(input_arg1 input_arg2 input_align input_arg4 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3864](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3864) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_939c584234419add"></a>
## `nk_menu_begin_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `align` | `nk_flags` | — |
| `arg5` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_image_text ( struct nk_context * , const char * , int , nk_flags align , struct nk_image , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_image_text`](../ui.lm2#L4183):**

```lm2
ui\nuklear\nk_menu_begin_image_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3863](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3863) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_f5bf541e7b95f252"></a>
## `nk_menu_begin_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_menu_begin_label`](../ui.lm2#L4676):**

```lm2
ui\nuklear\nk_menu_begin_label(input_arg1 input_arg2 input_align input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3861](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3861) · [overview.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L46) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1cd4507be05780e6"></a>
## `nk_menu_begin_symbol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `enum_nk_symbol_type` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_symbol ( struct nk_context * , const char * , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_symbol`](../ui.lm2#L3658):**

```lm2
ui\nuklear\nk_menu_begin_symbol(input_arg1 input_arg2 input_arg3 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3865](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3865) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_366f9f7bcf3ae631"></a>
## `nk_menu_begin_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `arg4` | `enum_nk_symbol_type` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_symbol_label ( struct nk_context * , const char * , nk_flags align , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_symbol_label`](../ui.lm2#L4573):**

```lm2
ui\nuklear\nk_menu_begin_symbol_label(input_arg1 input_arg2 input_align input_arg4 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3867](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3867) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4d675b963e750088"></a>
## `nk_menu_begin_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `align` | `nk_flags` | — |
| `arg5` | `enum_nk_symbol_type` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_symbol_text ( struct nk_context * , const char * , int , nk_flags align , enum nk_symbol_type , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_symbol_text`](../ui.lm2#L4087):**

```lm2
ui\nuklear\nk_menu_begin_symbol_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3866](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3866) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_c15071c9433d579c"></a>
## `nk_menu_begin_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `title` | `const_char_ptr` | — |
| `title_len` | `int` | — |
| `align` | `nk_flags` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_begin_text ( struct nk_context * , const char * title , int title_len , nk_flags align , struct nk_vec2 size )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_begin_text`](../ui.lm2#L4202):**

```lm2
ui\nuklear\nk_menu_begin_text(input_arg1 input_title input_title_len input_align input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3860) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3df82973286b0ac0"></a>
## `nk_menu_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_menu_close ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_menu_close`](../ui.lm2#L8905):**

```lm2
ui\nuklear\nk_menu_close(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3874) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3009e3ae6440a38c"></a>
## `nk_menu_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_menu_end`](../ui.lm2#L8911):**

```lm2
ui\nuklear\nk_menu_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3875](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3875) · [overview.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L59) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_f96446b2f3315ba3"></a>
## `nk_menu_item_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_item_image_label`](../ui.lm2#L7053):**

```lm2
ui\nuklear\nk_menu_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3870](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3870) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_44dc2e0f494c05e5"></a>
## `nk_menu_item_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `len` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_item_image_text ( struct nk_context * , struct nk_image , const char * , int len , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_item_image_text`](../ui.lm2#L6952):**

```lm2
ui\nuklear\nk_menu_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3871) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_47d4f413bbbf5faa"></a>
## `nk_menu_item_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_menu_item_label`](../ui.lm2#L4489):**

```lm2
ui\nuklear\nk_menu_item_label(input_arg1 input_arg2 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3869) · [overview.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L52) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_9d077bcb64a9a864"></a>
## `nk_menu_item_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_item_symbol_label`](../ui.lm2#L5465):**

```lm2
ui\nuklear\nk_menu_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3873](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3873) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3307bd533382ecbf"></a>
## `nk_menu_item_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_item_symbol_text`](../ui.lm2#L5388):**

```lm2
ui\nuklear\nk_menu_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3872](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3872) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_57450877b75547a0"></a>
## `nk_menu_item_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `align` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_menu_item_text ( struct nk_context * , const char * , int , nk_flags align )
```

**Native result:** `nk_bool`.

**Call shape [`nk_menu_item_text`](../ui.lm2#L3982):**

```lm2
ui\nuklear\nk_menu_item_text(input_arg1 input_arg2 input_arg3 input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3868](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3868) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3baf14e597a549af"></a>
## `nk_menubar_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_menubar_begin`](../ui.lm2#L8917):**

```lm2
ui\nuklear\nk_menubar_begin(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3858](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3858) · [overview.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L41) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2b6f6c2b1ebb6941"></a>
## `nk_menubar_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_menubar_end`](../ui.lm2#L8923):**

```lm2
ui\nuklear\nk_menubar_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3859](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3859) · [overview.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L118) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ab616455116cd9c1"></a>
## `nk_murmur_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_void_ptr` | — |
| `len` | `int` | — |
| `seed` | `nk_hash` | — |

**LMX result type:** `nk_hash`.

```c
NK_API nk_hash nk_murmur_hash ( const void * key , int len , nk_hash seed )
```

**Native result:** `nk_hash`.

**Call shape [`nk_murmur_hash`](../ui.lm2#L1903):**

```lm2
ui\nuklear\nk_murmur_hash(input_key input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4047](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8cdbdba79b0aa8e2"></a>
## `nk_nine_slice_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | — |
| `l` | `nk_ushort` | — |
| `t` | `nk_ushort` | — |
| `r` | `nk_ushort` | — |
| `b` | `nk_ushort` | — |

**LMX result type:** `struct_nk_nine_slice`.

```c
NK_API struct nk_nine_slice nk_nine_slice_handle ( nk_handle , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape [`nk_nine_slice_handle`](../ui.lm2#L1979):**

```lm2
ui\nuklear\nk_nine_slice_handle(input_arg1 input_l input_t input_r input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4035](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4035)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_25e238c1d0646e3f"></a>
## `nk_nine_slice_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `l` | `nk_ushort` | — |
| `t` | `nk_ushort` | — |
| `r` | `nk_ushort` | — |
| `b` | `nk_ushort` | — |

**LMX result type:** `struct_nk_nine_slice`.

```c
NK_API struct nk_nine_slice nk_nine_slice_id ( int , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape [`nk_nine_slice_id`](../ui.lm2#L1921):**

```lm2
ui\nuklear\nk_nine_slice_id(input_arg1 input_l input_t input_r input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4037](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4037)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1ccab77340b6ed6"></a>
## `nk_nine_slice_is_sub9slice`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@const_struct_nk_nine_slice` | — |

**LMX result type:** `int`.

```c
NK_API int nk_nine_slice_is_sub9slice ( const struct nk_nine_slice * img )
```

**Native result:** `int`.

**Call shape [`nk_nine_slice_is_sub9slice`](../ui.lm2#L8662):**

```lm2
ui\nuklear\nk_nine_slice_is_sub9slice(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4038)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2a6492509f7c39a"></a>
## `nk_nine_slice_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |
| `l` | `nk_ushort` | — |
| `t` | `nk_ushort` | — |
| `r` | `nk_ushort` | — |
| `b` | `nk_ushort` | — |

**LMX result type:** `struct_nk_nine_slice`.

```c
NK_API struct nk_nine_slice nk_nine_slice_ptr ( void * , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape [`nk_nine_slice_ptr`](../ui.lm2#L2051):**

```lm2
ui\nuklear\nk_nine_slice_ptr(input_arg1 input_l input_t input_r input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4036](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4036)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd3a8455263e0a03"></a>
## `nk_option_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `active` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_option_label`](../ui.lm2#L4421):**

```lm2
ui\nuklear\nk_option_label(input_arg1 input_arg2 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3450](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3450) · [overview.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L286) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_131e5afb640fe035"></a>
## `nk_option_label_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `label` | `const_char_ptr` | — |
| `active` | `nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_option_label_align`](../ui.lm2#L4439):**

```lm2
ui\nuklear\nk_option_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3451](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3451) · [overview.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L291) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6664d30f4a28e96e"></a>
## `nk_option_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `active` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_option_text ( struct nk_context * , const char * , int , nk_bool active )
```

**Native result:** `nk_bool`.

**Call shape [`nk_option_text`](../ui.lm2#L3916):**

```lm2
ui\nuklear\nk_option_text(input_arg1 input_arg2 input_arg3 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3452](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3452) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_7ddaa50ab77d856a"></a>
## `nk_option_text_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `text` | `const_char_ptr` | — |
| `len` | `int` | — |
| `is_active` | `nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_option_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool is_active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_option_text_align`](../ui.lm2#L3956):**

```lm2
ui\nuklear\nk_option_text_align(input_ctx input_text input_len input_is_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3453](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3453) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_484044f824c0bad6"></a>
## `nk_plot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_chart_type` | — |
| `values` | `const_float_ptr` | — |
| `count` | `int` | — |
| `offset` | `int` | — |

```c
NK_API void nk_plot ( struct nk_context * , enum nk_chart_type , const float * values , int count , int offset )
```

**Native result:** `void`.

**Call shape [`nk_plot`](../ui.lm2#L5147):**

```lm2
ui\nuklear\nk_plot(input_arg1 input_arg2 input_values input_count input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3773) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_40482db08a3d1a60"></a>
## `nk_plot_function`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_chart_type` | — |
| `userdata` | `@` | — |
| `value_getter` | `nk_plot_function_value_getter_callback` | — |
| `count` | `int` | — |
| `offset` | `int` | — |

```c
NK_API void nk_plot_function ( struct nk_context * , enum nk_chart_type , void * userdata , float ( * value_getter ) ( void * user , int index ) , int count , int offset )
```

**Native result:** `void`.

**Call shape [`nk_plot_function`](../ui.lm2#L5186):**

```lm2
ui\nuklear\nk_plot_function(input_arg1 input_arg2 input_userdata input_value_getter input_count input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3774](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3774) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_cb19a20e33be4fe6"></a>
## `nk_popup_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_popup_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `nk_flags` | — |
| `bounds` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_popup_begin`](../ui.lm2#L5299):**

```lm2
ui\nuklear\nk_popup_begin(input_arg1 input_arg2 input_arg3 input_arg4 input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3780](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780) · [overview.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L125) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_f25c3740b48aa74f"></a>
## `nk_popup_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_popup_close`](../ui.lm2#L8929):**

```lm2
ui\nuklear\nk_popup_close(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3781](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781) · [overview.c:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L867) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ac5885985bc8ee3e"></a>
## `nk_popup_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_popup_end`](../ui.lm2#L8935):**

```lm2
ui\nuklear\nk_popup_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782) · [overview.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L131) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_b7b46ecc70909937"></a>
## `nk_popup_get_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `offset_x` | `@nk_uint` | — |
| `offset_y` | `@nk_uint` | — |

```c
NK_API void nk_popup_get_scroll ( const struct nk_context * , nk_uint * offset_x , nk_uint * offset_y )
```

**Native result:** `void`.

**Call shape [`nk_popup_get_scroll`](../ui.lm2#L2256):**

```lm2
ui\nuklear\nk_popup_get_scroll(input_arg1 input_offset_x input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3783](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3783) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3a89a06565b455d3"></a>
## `nk_popup_set_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `offset_x` | `nk_uint` | — |
| `offset_y` | `nk_uint` | — |

```c
NK_API void nk_popup_set_scroll ( struct nk_context * , nk_uint offset_x , nk_uint offset_y )
```

**Native result:** `void`.

**Call shape [`nk_popup_set_scroll`](../ui.lm2#L6236):**

```lm2
ui\nuklear\nk_popup_set_scroll(input_arg1 input_offset_x input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3784](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3784) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ba299f9dd1b55b4a"></a>
## `nk_prog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `cur` | `nk_size` | — |
| `max` | `nk_size` | — |
| `modifyable` | `nk_bool` | — |

**LMX result type:** `nk_size`.

```c
NK_API nk_size nk_prog ( struct nk_context * , nk_size cur , nk_size max , nk_bool modifyable )
```

**Native result:** `nk_size`.

**Call shape [`nk_prog`](../ui.lm2#L6222):**

```lm2
ui\nuklear\nk_prog(input_arg1 input_cur input_max input_modifyable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3497](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3497) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a3f157ba6e1ee000"></a>
## `nk_progress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `cur` | `@nk_size` | — |
| `max` | `nk_size` | — |
| `modifyable` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_progress`](../ui.lm2#L6624):**

```lm2
ui\nuklear\nk_progress(input_arg1 input_cur input_max input_modifyable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3496](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3496) · [overview.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L56) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_0ba32387f8b34bce"></a>
## `nk_property_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `name` | `const_char_ptr` | [in] \| String used both as a label as well as a unique identifier |
| `min` | `double` | [in] \| Minimum value not allowed to be underflown |
| `val` | `@double` | [in] \| Double pointer to be modified |
| `max` | `double` | [in] \| Maximum value not allowed to be overflown |
| `step` | `double` | [in] \| Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] \| Value per pixel added or subtracted on dragging |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_property_double`](../ui.lm2#L3577):**

```lm2
ui\nuklear\nk_property_double(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3630](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3630) · [nuklear.h:3652](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3652) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_388c0dbb79f3c57b"></a>
## `nk_property_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an previously initialized `nk_context` struct after calling a layouting function |
| `name` | `const_char_ptr` | [in] \| String used both as a label as well as a unique identifier |
| `min` | `float` | [in] \| Minimum value not allowed to be underflown |
| `val` | `@float` | [in] \| Float pointer to be modified |
| `max` | `float` | [in] \| Maximum value not allowed to be overflown |
| `step` | `float` | [in] \| Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] \| Value per pixel added or subtracted on dragging |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_property_float`](../ui.lm2#L3753):**

```lm2
ui\nuklear\nk_property_float(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3606](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3606) · [nuklear.h:3628](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3628) · [overview.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L312) · [nuklear.h:3618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3618)


<a id="method-capi_ab3d76a2782a8fc3"></a>
## `nk_property_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an previously initialized `nk_context` struct after calling a layouting function |
| `name` | `const_char_ptr` | [in] \| String used both as a label as well as a unique identifier |
| `min` | `int` | [in] \| Minimum value not allowed to be underflown |
| `val` | `@int` | [in] \| Integer pointer to be modified |
| `max` | `int` | [in] \| Maximum value not allowed to be overflown |
| `step` | `int` | [in] \| Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] \| Value per pixel added or subtracted on dragging |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_property_int`](../ui.lm2#L4228):**

```lm2
ui\nuklear\nk_property_int(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3511](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3511) · [nuklear.h:3604](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3604) · [overview.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L314) · [nuklear.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3594)


<a id="method-capi_55bed1b9610e37be"></a>
## `nk_propertyd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `name` | `const_char_ptr` | [in] String used both as a label as well as a unique identifier |
| `min` | `double` | [in] Minimum value not allowed to be underflown |
| `val` | `double` | [in] Current double value to be modified and returned |
| `max` | `double` | [in] Maximum value not allowed to be overflown |
| `step` | `double` | [in] Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] Value per pixel added or subtracted on dragging |

**LMX result type:** `double`.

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

**Call shape [`nk_propertyd`](../ui.lm2#L3552):**

```lm2
ui\nuklear\nk_propertyd(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3698](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3698) · [nuklear.h:3718](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3718) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_659ec75029032d58"></a>
## `nk_propertyf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an previously initialized `nk_context` struct after calling a layouting function |
| `name` | `const_char_ptr` | [in] String used both as a label as well as a unique identifier |
| `min` | `float` | [in] Minimum value not allowed to be underflown |
| `val` | `float` | [in] Current float value to be modified and returned |
| `max` | `float` | [in] Maximum value not allowed to be overflown |
| `step` | `float` | [in] Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] Value per pixel added or subtracted on dragging |

**LMX result type:** `float`.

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

**Call shape [`nk_propertyf`](../ui.lm2#L3728):**

```lm2
ui\nuklear\nk_propertyf(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3676](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3676) · [nuklear.h:3696](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3696) · [overview.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L461) · [nuklear.h:3686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3686)


<a id="method-capi_82aec9f2ce36c76b"></a>
## `nk_propertyi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to an previously initialized `nk_context` struct after calling a layouting function |
| `name` | `const_char_ptr` | [in] String used both as a label as well as a unique identifier |
| `min` | `int` | [in] Minimum value not allowed to be underflown |
| `val` | `int` | [in] Current integer value to be modified and returned |
| `max` | `int` | [in] Maximum value not allowed to be overflown |
| `step` | `int` | [in] Increment added and subtracted on increment and decrement button |
| `inc_per_pixel` | `float` | [in] Value per pixel added or subtracted on dragging |

**LMX result type:** `int`.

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

**Call shape [`nk_propertyi`](../ui.lm2#L3846):**

```lm2
ui\nuklear\nk_propertyi(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3654) · [nuklear.h:3674](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3674) · [node_editor.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L208) · [nuklear.h:3664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3664)


<a id="method-capi_0c98889bf49eb63f"></a>
## `nk_push_custom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg3` | `nk_command_custom_callback` | — |
| `usr` | `nk_handle` | — |

```c
NK_API void nk_push_custom ( struct nk_command_buffer * , struct nk_rect , nk_command_custom_callback , nk_handle usr )
```

**Native result:** `void`.

**Call shape [`nk_push_custom`](../ui.lm2#L3309):**

```lm2
ui\nuklear\nk_push_custom(input_arg1 input_arg2 input_arg3 input_usr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4919](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4919) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_f052dc2bc48cc29e"></a>
## `nk_push_scissor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

```c
NK_API void nk_push_scissor ( struct nk_command_buffer * , struct nk_rect )
```

**Native result:** `void`.

**Call shape [`nk_push_scissor`](../ui.lm2#L3220):**

```lm2
ui\nuklear\nk_push_scissor(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4918) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_24dc51396ac1ec6f"></a>
## `nk_radio_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `active` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_radio_label ( struct nk_context * , const char * , nk_bool * active )
```

**Native result:** `nk_bool`.

**Call shape [`nk_radio_label`](../ui.lm2#L4738):**

```lm2
ui\nuklear\nk_radio_label(input_arg1 input_arg2 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3446](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3446) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_e56820687cfa7b30"></a>
## `nk_radio_label_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `label` | `const_char_ptr` | — |
| `active` | `@nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_radio_label_align ( struct nk_context * ctx , const char * label , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_radio_label_align`](../ui.lm2#L4765):**

```lm2
ui\nuklear\nk_radio_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3447](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3447) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1fbbdaafed5aafc4"></a>
## `nk_radio_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `active` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_radio_text ( struct nk_context * , const char * , int , nk_bool * active )
```

**Native result:** `nk_bool`.

**Call shape [`nk_radio_text`](../ui.lm2#L4277):**

```lm2
ui\nuklear\nk_radio_text(input_arg1 input_arg2 input_arg3 input_active)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3448](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3448) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1e80fe78526c0410"></a>
## `nk_radio_text_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `text` | `const_char_ptr` | — |
| `len` | `int` | — |
| `active` | `@nk_bool` | — |
| `widget_alignment` | `nk_flags` | — |
| `text_alignment` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_radio_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )
```

**Native result:** `nk_bool`.

**Call shape [`nk_radio_text_align`](../ui.lm2#L4307):**

```lm2
ui\nuklear\nk_radio_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3449](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3449) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8f687397fc6da765"></a>
## `nk_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | — |
| `y` | `float` | — |
| `w` | `float` | — |
| `h` | `float` | — |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_rect`](../ui.lm2#L1666):**

```lm2
ui\nuklear\nk_rect(input_x input_y input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4056](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4056) · [calculator.c:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L5)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f965509a36425859"></a>
## `nk_rect_pos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_rect_pos ( struct nk_rect )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_rect_pos`](../ui.lm2#L9382):**

```lm2
ui\nuklear\nk_rect_pos(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4061](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4061) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_95bf46e65626fbac"></a>
## `nk_rect_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_rect_size ( struct nk_rect )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_rect_size`](../ui.lm2#L9387):**

```lm2
ui\nuklear\nk_rect_size(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4062](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4062) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_f6b5b004204bd5a1"></a>
## `nk_recta`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pos` | `struct_nk_vec2` | — |
| `size` | `struct_nk_vec2` | — |

**LMX result type:** `struct_nk_rect`.

```c
NK_API struct nk_rect nk_recta ( struct nk_vec2 pos , struct nk_vec2 size )
```

**Native result:** `struct nk_rect`.

**Call shape [`nk_recta`](../ui.lm2#L9449):**

```lm2
ui\nuklear\nk_recta(input_pos input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4058](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4058)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_748af6d966dd51c9"></a>
## `nk_recti`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | — |
| `y` | `int` | — |
| `w` | `int` | — |
| `h` | `int` | — |

**LMX result type:** `struct_nk_rect`.

```c
NK_API struct nk_rect nk_recti ( int x , int y , int w , int h )
```

**Native result:** `struct nk_rect`.

**Call shape [`nk_recti`](../ui.lm2#L1767):**

```lm2
ui\nuklear\nk_recti(input_x input_y input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4057](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4057)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1dc61381afc91398"></a>
## `nk_rectiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xywh` | `const_int_ptr` | — |

**LMX result type:** `struct_nk_rect`.

```c
NK_API struct nk_rect nk_rectiv ( const int * xywh )
```

**Native result:** `struct nk_rect`.

**Call shape [`nk_rectiv`](../ui.lm2#L1099):**

```lm2
ui\nuklear\nk_rectiv(input_xywh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4060](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4060)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3518efc05bd7e5e"></a>
## `nk_rectv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xywh` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_rect`.

```c
NK_API struct nk_rect nk_rectv ( const float * xywh )
```

**Native result:** `struct nk_rect`.

**Call shape [`nk_rectv`](../ui.lm2#L1044):**

```lm2
ui\nuklear\nk_rectv(input_xywh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4059](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4059)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ce6935ae3b0c3a4"></a>
## `nk_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `int` | — |
| `g` | `int` | — |
| `b` | `int` | — |

**LMX result type:** `struct_nk_color`.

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

**Call shape [`nk_rgb`](../ui.lm2#L1726):**

```lm2
ui\nuklear\nk_rgb(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3957) · [canvas.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b648df8f9ecabe1"></a>
## `nk_rgb_bv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `@const_nk_byte` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgb_bv ( const nk_byte * rgb )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgb_bv`](../ui.lm2#L8382):**

```lm2
ui\nuklear\nk_rgb_bv(input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3959](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3959)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f897587b2b61620"></a>
## `nk_rgb_cf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `struct_nk_colorf` | Display color with floating-point red, green, blue and opacity components. |

**LMX result type:** `struct_nk_color`.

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

**Call shape [`nk_rgb_cf`](../ui.lm2#L9216):**

```lm2
ui\nuklear\nk_rgb_cf(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3962](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3962) · [overview.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L447) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)


<a id="method-capi_1ff2c3d88dfdb447"></a>
## `nk_rgb_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | — |
| `g` | `float` | — |
| `b` | `float` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgb_f ( float r , float g , float b )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgb_f`](../ui.lm2#L1625):**

```lm2
ui\nuklear\nk_rgb_f(input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3960)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b412b890669f4bd9"></a>
## `nk_rgb_factor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `factor` | `float` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgb_factor ( struct nk_color col , float factor )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgb_factor`](../ui.lm2#L8134):**

```lm2
ui\nuklear\nk_rgb_factor(input_col input_factor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3964](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3964) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_b8ef74fae8e936ee"></a>
## `nk_rgb_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgb_fv ( const float * rgb )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgb_fv`](../ui.lm2#L1017):**

```lm2
ui\nuklear\nk_rgb_fv(input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3961](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3961)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7aa82e8f7616063c"></a>
## `nk_rgb_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const_char_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgb_hex ( const char * rgb )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgb_hex`](../ui.lm2#L934):**

```lm2
ui\nuklear\nk_rgb_hex(input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3963](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3963)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19279726c1e6d0bc"></a>
## `nk_rgb_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const_int_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgb_iv ( const int * rgb )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgb_iv`](../ui.lm2#L1072):**

```lm2
ui\nuklear\nk_rgb_iv(input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3958](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3958)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_baa963325988524c"></a>
## `nk_rgba`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `int` | — |
| `g` | `int` | — |
| `b` | `int` | — |
| `a` | `int` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba ( int r , int g , int b , int a )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba`](../ui.lm2#L1741):**

```lm2
ui\nuklear\nk_rgba(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3966](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3966)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b21960eb4c58737f"></a>
## `nk_rgba_bv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `@const_nk_byte` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_bv ( const nk_byte * rgba )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_bv`](../ui.lm2#L8391):**

```lm2
ui\nuklear\nk_rgba_bv(input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3969](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3969)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68809e04bcad8e22"></a>
## `nk_rgba_cf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `struct_nk_colorf` | Display color with floating-point red, green, blue and opacity components. |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_cf ( struct nk_colorf c )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_cf`](../ui.lm2#L9221):**

```lm2
ui\nuklear\nk_rgba_cf(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3972) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)


<a id="method-capi_a092f11a4fe221ab"></a>
## `nk_rgba_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `float` | — |
| `g` | `float` | — |
| `b` | `float` | — |
| `a` | `float` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_f ( float r , float g , float b , float a )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_f`](../ui.lm2#L1640):**

```lm2
ui\nuklear\nk_rgba_f(input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3970)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b627dfbb9e9e9a34"></a>
## `nk_rgba_fv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_fv ( const float * rgba )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_fv`](../ui.lm2#L1026):**

```lm2
ui\nuklear\nk_rgba_fv(input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3971](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3971)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09ec9cf526995a02"></a>
## `nk_rgba_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgb` | `const_char_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_hex ( const char * rgb )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_hex`](../ui.lm2#L939):**

```lm2
ui\nuklear\nk_rgba_hex(input_rgb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3973)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9a81066a2f28bc2"></a>
## `nk_rgba_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rgba` | `const_int_ptr` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_iv ( const int * rgba )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_iv`](../ui.lm2#L1081):**

```lm2
ui\nuklear\nk_rgba_iv(input_rgba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3968)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8072c0b362e01c7d"></a>
## `nk_rgba_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `nk_uint` | — |

**LMX result type:** `struct_nk_color`.

```c
NK_API struct nk_color nk_rgba_u32 ( nk_uint )
```

**Native result:** `struct nk_color`.

**Call shape [`nk_rgba_u32`](../ui.lm2#L8284):**

```lm2
ui\nuklear\nk_rgba_u32(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3967](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3967)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b304b3cdf65b998a"></a>
## `nk_rule_horizontal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `color` | `struct_nk_color` | [in] \| Color of the horizontal line |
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

**Call shape [`nk_rule_horizontal`](../ui.lm2#L6830):**

```lm2
ui\nuklear\nk_rule_horizontal(input_ctx input_color input_rounding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2151](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2151) · [nuklear.h:2164](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2164) · [overview.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L690)


<a id="method-capi_bc7cd47094929870"></a>
## `nk_select_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `value` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_select_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_select_image_label`](../ui.lm2#L7090):**

```lm2
ui\nuklear\nk_select_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3468) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_e21860d3cf741265"></a>
## `nk_select_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `align` | `nk_flags` | — |
| `value` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_select_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_select_image_text`](../ui.lm2#L6993):**

```lm2
ui\nuklear\nk_select_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3469) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_26eaeb97705499dc"></a>
## `nk_select_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `value` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_select_label ( struct nk_context * , const char * , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_select_label`](../ui.lm2#L4590):**

```lm2
ui\nuklear\nk_select_label(input_arg1 input_arg2 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3466) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8acc460ed6ad5bef"></a>
## `nk_select_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `value` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_select_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_select_symbol_label`](../ui.lm2#L5500):**

```lm2
ui\nuklear\nk_select_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3470) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_124fe27d38804293"></a>
## `nk_select_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `align` | `nk_flags` | — |
| `value` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_select_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_select_symbol_text`](../ui.lm2#L5409):**

```lm2
ui\nuklear\nk_select_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3471](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3471) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2af1cb34b1eae6de"></a>
## `nk_select_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `align` | `nk_flags` | — |
| `value` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_select_text ( struct nk_context * , const char * , int , nk_flags align , nk_bool value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_select_text`](../ui.lm2#L4106):**

```lm2
ui\nuklear\nk_select_text(input_arg1 input_arg2 input_arg3 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3467) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_38b4cb85e8ee2d69"></a>
## `nk_selectable_image_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `value` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_selectable_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_selectable_image_label`](../ui.lm2#L7110):**

```lm2
ui\nuklear\nk_selectable_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3461) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_f01d4142f75808a6"></a>
## `nk_selectable_image_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `align` | `nk_flags` | — |
| `value` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_selectable_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_selectable_image_text`](../ui.lm2#L7015):**

```lm2
ui\nuklear\nk_selectable_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3462) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_21a72346b4434d3f"></a>
## `nk_selectable_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `value` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_selectable_label`](../ui.lm2#L4607):**

```lm2
ui\nuklear\nk_selectable_label(input_arg1 input_arg2 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3459](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3459) · [overview.c:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L361) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_72e0edde69be8ebb"></a>
## `nk_selectable_symbol_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `align` | `nk_flags` | — |
| `value` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_selectable_symbol_label`](../ui.lm2#L5519):**

```lm2
ui\nuklear\nk_selectable_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3463) · [overview.c:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1122) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a0a62d2beefa78e7"></a>
## `nk_selectable_symbol_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_symbol_type` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `align` | `nk_flags` | — |
| `value` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_selectable_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_selectable_symbol_text`](../ui.lm2#L5430):**

```lm2
ui\nuklear\nk_selectable_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3464) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d06786296caa69b4"></a>
## `nk_selectable_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `align` | `nk_flags` | — |
| `value` | `@nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_selectable_text ( struct nk_context * , const char * , int , nk_flags align , nk_bool * value )
```

**Native result:** `nk_bool`.

**Call shape [`nk_selectable_text`](../ui.lm2#L4125):**

```lm2
ui\nuklear\nk_selectable_text(input_arg1 input_arg2 input_arg3 input_align input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3460) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a6ec798f94be84f4"></a>
## `nk_set_user_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | [in] Must point to a previously initialized `nk_context` struct |
| `handle` | `nk_handle` | [in] Handle with either pointer or index to be passed into every draw commands |

```c
NK_API void nk_set_user_data ( struct nk_context * , nk_handle handle )
```

Sets the currently passed userdata passed down into each draw command.

```c
void nk_set_user_data(struct nk_context *ctx, nk_handle data);
```

**Native result:** `void`.

**Call shape [`nk_set_user_data`](../ui.lm2#L6192):**

```lm2
ui\nuklear\nk_set_user_data(input_arg1 input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:695](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L695) · [nuklear.h:706](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706) · [nuklear.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L703) · [nuklear.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L704)


<a id="method-capi_5327ff951976f18c"></a>
## `nk_slide_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min` | `float` | — |
| `val` | `float` | — |
| `max` | `float` | — |
| `step` | `float` | — |

**LMX result type:** `float`.

```c
NK_API float nk_slide_float ( struct nk_context * , float min , float val , float max , float step )
```

**Native result:** `float`.

**Call shape [`nk_slide_float`](../ui.lm2#L5835):**

```lm2
ui\nuklear\nk_slide_float(input_arg1 input_min input_val input_max input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3478](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3478) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8e4737d20d182237"></a>
## `nk_slide_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min` | `int` | — |
| `val` | `int` | — |
| `max` | `int` | — |
| `step` | `int` | — |

**LMX result type:** `int`.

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

**Call shape [`nk_slide_int`](../ui.lm2#L5970):**

```lm2
ui\nuklear\nk_slide_int(input_arg1 input_min input_val input_max input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3479](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3479) · [overview.c:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L437) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_cc48ebd6850611ef"></a>
## `nk_slider_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min` | `float` | — |
| `val` | `@float` | — |
| `max` | `float` | — |
| `step` | `float` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_slider_float`](../ui.lm2#L5902):**

```lm2
ui\nuklear\nk_slider_float(input_arg1 input_min input_val input_max input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3480](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3480) · [overview.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L300) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_f0dc553455fd9bfe"></a>
## `nk_slider_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `min` | `int` | — |
| `val` | `@int` | — |
| `max` | `int` | — |
| `step` | `int` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_slider_int`](../ui.lm2#L5989):**

```lm2
ui\nuklear\nk_slider_int(input_arg1 input_min input_val input_max input_step)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3481](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3481) · [overview.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L57) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ef408c5dbef63637"></a>
## `nk_spacer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct after call `nk_layout_space_begin` |

```c
NK_API void nk_spacer ( struct nk_context * ctx )
```

# # nk_spacer Spacer is a dummy widget that consumes space as usual but doesn't draw anything ```c void nk_spacer(struct nk_context* ); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_spacer`](../ui.lm2#L8997):**

```lm2
ui\nuklear\nk_spacer(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2784](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2784) · [nuklear.h:2796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2796)


<a id="method-capi_fe7314f11e816f4e"></a>
## `nk_spacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `cols` | `int` | — |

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

**Call shape [`nk_spacing`](../ui.lm2#L5937):**

```lm2
ui\nuklear\nk_spacing(input_arg1 input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3335](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3335) · [overview.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L607) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_c5ca31253640f840"></a>
## `nk_str_append_str_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_append_str_char ( struct nk_str * , const char * )
```

**Native result:** `int`.

**Call shape [`nk_str_append_str_char`](../ui.lm2#L7774):**

```lm2
ui\nuklear\nk_str_append_str_char(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4496](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4496) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_67f3750148e9ab0d"></a>
## `nk_str_append_str_runes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `@const_nk_rune` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_append_str_runes ( struct nk_str * , const nk_rune * )
```

**Native result:** `int`.

**Call shape [`nk_str_append_str_runes`](../ui.lm2#L8004):**

```lm2
ui\nuklear\nk_str_append_str_runes(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4500](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4500) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_ab44dee372834552"></a>
## `nk_str_append_str_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_append_str_utf8 ( struct nk_str * , const char * )
```

**Native result:** `int`.

**Call shape [`nk_str_append_str_utf8`](../ui.lm2#L7781):**

```lm2
ui\nuklear\nk_str_append_str_utf8(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4498](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4498) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_b08bcf42e0780803"></a>
## `nk_str_append_text_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_append_text_char ( struct nk_str * , const char * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_append_text_char`](../ui.lm2#L7796):**

```lm2
ui\nuklear\nk_str_append_text_char(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4495](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4495) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_d18ecd9a1ba2b650"></a>
## `nk_str_append_text_runes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `@const_nk_rune` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_append_text_runes ( struct nk_str * , const nk_rune * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_append_text_runes`](../ui.lm2#L8019):**

```lm2
ui\nuklear\nk_str_append_text_runes(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4499](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4499) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_b944ea843a35d78a"></a>
## `nk_str_append_text_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_append_text_utf8 ( struct nk_str * , const char * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_append_text_utf8`](../ui.lm2#L7804):**

```lm2
ui\nuklear\nk_str_append_text_utf8(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4497](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4497) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_0aa659f5434cfad8"></a>
## `nk_str_at_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |

**LMX result type:** `@char`.

```c
NK_API char * nk_str_at_char ( struct nk_str * , int pos )
```

**Native result:** `char *`.

**Call shape [`nk_str_at_char`](../ui.lm2#L7828):**

```lm2
ui\nuklear\nk_str_at_char(input_arg1 input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4517](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4517) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_009d8c5143397d56"></a>
## `nk_str_at_char_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
NK_API const char * nk_str_at_char_const ( const struct nk_str * , int pos )
```

**Native result:** `const char *`.

**Call shape [`nk_str_at_char_const`](../ui.lm2#L2617):**

```lm2
ui\nuklear\nk_str_at_char_const(input_arg1 input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4520](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4520) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_8ef7f14653648a81"></a>
## `nk_str_at_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `unicode` | `@nk_rune` | — |
| `len` | `@int` | — |

**LMX result type:** `const_char_ptr`.

```c
NK_API const char * nk_str_at_const ( const struct nk_str * , int pos , nk_rune * unicode , int * len )
```

**Native result:** `const char *`.

**Call shape [`nk_str_at_const`](../ui.lm2#L2646):**

```lm2
ui\nuklear\nk_str_at_const(input_arg1 input_pos input_unicode input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4521](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4521) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_b0efcf5327eee886"></a>
## `nk_str_at_rune`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `unicode` | `@nk_rune` | — |
| `len` | `@int` | — |

**LMX result type:** `@char`.

```c
NK_API char * nk_str_at_rune ( struct nk_str * , int pos , nk_rune * unicode , int * len )
```

**Native result:** `char *`.

**Call shape [`nk_str_at_rune`](../ui.lm2#L7977):**

```lm2
ui\nuklear\nk_str_at_rune(input_arg1 input_pos input_unicode input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4518](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4518) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_fe0c7ac3c626f6ef"></a>
## `nk_str_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

```c
NK_API void nk_str_clear ( struct nk_str * )
```

**Native result:** `void`.

**Call shape [`nk_str_clear`](../ui.lm2#L9085):**

```lm2
ui\nuklear\nk_str_clear(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4492](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4492) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_71d9501b68fa36b2"></a>
## `nk_str_delete_chars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `len` | `int` | — |

```c
NK_API void nk_str_delete_chars ( struct nk_str * , int pos , int len )
```

**Native result:** `void`.

**Call shape [`nk_str_delete_chars`](../ui.lm2#L7920):**

```lm2
ui\nuklear\nk_str_delete_chars(input_arg1 input_pos input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4514](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4514) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_d03bf49accdd465c"></a>
## `nk_str_delete_runes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `len` | `int` | — |

```c
NK_API void nk_str_delete_runes ( struct nk_str * , int pos , int len )
```

**Native result:** `void`.

**Call shape [`nk_str_delete_runes`](../ui.lm2#L7928):**

```lm2
ui\nuklear\nk_str_delete_runes(input_arg1 input_pos input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4515](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4515) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_b9bac94579067d58"></a>
## `nk_str_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

```c
NK_API void nk_str_free ( struct nk_str * )
```

**Native result:** `void`.

**Call shape [`nk_str_free`](../ui.lm2#L9091):**

```lm2
ui\nuklear\nk_str_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4493](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4493) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_221c7ae77b2a0d45"></a>
## `nk_str_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

**LMX result type:** `@char`.

```c
NK_API char * nk_str_get ( struct nk_str * )
```

**Native result:** `char *`.

**Call shape [`nk_str_get`](../ui.lm2#L9076):**

```lm2
ui\nuklear\nk_str_get(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4523](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4523) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_8c5438742e7f03ec"></a>
## `nk_str_get_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

**LMX result type:** `const_char_ptr`.

```c
NK_API const char * nk_str_get_const ( const struct nk_str * )
```

**Native result:** `const char *`.

**Call shape [`nk_str_get_const`](../ui.lm2#L8673):**

```lm2
ui\nuklear\nk_str_get_const(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4524](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4524) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_5648aa1b78e6d76e"></a>
## `nk_str_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `arg2` | `@const_struct_nk_allocator` | Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them. |
| `size` | `nk_size` | — |

```c
NK_API void nk_str_init ( struct nk_str * , const struct nk_allocator * , nk_size size )
```

**Native result:** `void`.

**Call shape [`nk_str_init`](../ui.lm2#L8034):**

```lm2
ui\nuklear\nk_str_init(input_arg1 input_arg2 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4490](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4490) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482) · [nuklear.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L512)


<a id="method-capi_8c7d9a8b063cae77"></a>
## `nk_str_init_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

```c
NK_API void nk_str_init_default ( struct nk_str * )
```

**Native result:** `void`.

**Call shape [`nk_str_init_default`](../ui.lm2#L9097):**

```lm2
ui\nuklear\nk_str_init_default(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4488) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_b447b950c2ca3d52"></a>
## `nk_str_init_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `memory` | `@` | — |
| `size` | `nk_size` | — |

```c
NK_API void nk_str_init_fixed ( struct nk_str * , void * memory , nk_size size )
```

**Native result:** `void`.

**Call shape [`nk_str_init_fixed`](../ui.lm2#L7991):**

```lm2
ui\nuklear\nk_str_init_fixed(input_arg1 input_memory input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4491](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4491) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_d5dd134eaff9f054"></a>
## `nk_str_insert_at_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_at_char ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_at_char`](../ui.lm2#L7879):**

```lm2
ui\nuklear\nk_str_insert_at_char(input_arg1 input_pos input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4502](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4502) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_b50effded4a6df5f"></a>
## `nk_str_insert_at_rune`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_at_rune ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_at_rune`](../ui.lm2#L7888):**

```lm2
ui\nuklear\nk_str_insert_at_rune(input_arg1 input_pos input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4503](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4503) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_6300bdbab0fb0972"></a>
## `nk_str_insert_str_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_str_char ( struct nk_str * , int pos , const char * )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_str_char`](../ui.lm2#L7854):**

```lm2
ui\nuklear\nk_str_insert_str_char(input_arg1 input_pos input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4506](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4506) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_bf437a01d4c32765"></a>
## `nk_str_insert_str_runes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `@const_nk_rune` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_str_runes ( struct nk_str * , int pos , const nk_rune * )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_str_runes`](../ui.lm2#L7943):**

```lm2
ui\nuklear\nk_str_insert_str_runes(input_arg1 input_pos input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4510](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4510) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_cfba6f4d0a574645"></a>
## `nk_str_insert_str_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_str_utf8 ( struct nk_str * , int pos , const char * )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_str_utf8`](../ui.lm2#L7862):**

```lm2
ui\nuklear\nk_str_insert_str_utf8(input_arg1 input_pos input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4508](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4508) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_7019699817a0121f"></a>
## `nk_str_insert_text_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_text_char ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_text_char`](../ui.lm2#L7897):**

```lm2
ui\nuklear\nk_str_insert_text_char(input_arg1 input_pos input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4505) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_55515f68e834d37b"></a>
## `nk_str_insert_text_runes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `@const_nk_rune` | — |
| `arg4` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_text_runes ( struct nk_str * , int pos , const nk_rune * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_text_runes`](../ui.lm2#L7960):**

```lm2
ui\nuklear\nk_str_insert_text_runes(input_arg1 input_pos input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4509](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4509) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_d4ae6936700f7362"></a>
## `nk_str_insert_text_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_str_insert_text_utf8 ( struct nk_str * , int pos , const char * , int )
```

**Native result:** `int`.

**Call shape [`nk_str_insert_text_utf8`](../ui.lm2#L7906):**

```lm2
ui\nuklear\nk_str_insert_text_utf8(input_arg1 input_pos input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4507](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4507) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_0d50edddd812c115"></a>
## `nk_str_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

**LMX result type:** `int`.

```c
NK_API int nk_str_len ( const struct nk_str * )
```

**Native result:** `int`.

**Call shape [`nk_str_len`](../ui.lm2#L8683):**

```lm2
ui\nuklear\nk_str_len(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4525](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4525) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_6d099b19ea273bb1"></a>
## `nk_str_len_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |

**LMX result type:** `int`.

```c
NK_API int nk_str_len_char ( const struct nk_str * )
```

**Native result:** `int`.

**Call shape [`nk_str_len_char`](../ui.lm2#L8689):**

```lm2
ui\nuklear\nk_str_len_char(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4526](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4526) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_41ded7d6bd659bac"></a>
## `nk_str_remove_chars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `len` | `int` | — |

```c
NK_API void nk_str_remove_chars ( struct nk_str * , int len )
```

**Native result:** `void`.

**Call shape [`nk_str_remove_chars`](../ui.lm2#L7816):**

```lm2
ui\nuklear\nk_str_remove_chars(input_arg1 input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4512](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4512) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_84984517c89e8617"></a>
## `nk_str_remove_runes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `len` | `int` | — |

```c
NK_API void nk_str_remove_runes ( struct nk_str * str , int len )
```

**Native result:** `void`.

**Call shape [`nk_str_remove_runes`](../ui.lm2#L7839):**

```lm2
ui\nuklear\nk_str_remove_runes(input_str input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4513](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4513) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_c799a8f91cfdb4be"></a>
## `nk_str_rune_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_str` | Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes. |
| `pos` | `int` | — |

**LMX result type:** `nk_rune`.

```c
NK_API nk_rune nk_str_rune_at ( const struct nk_str * , int pos )
```

**Native result:** `nk_rune`.

**Call shape [`nk_str_rune_at`](../ui.lm2#L2629):**

```lm2
ui\nuklear\nk_str_rune_at(input_arg1 input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4519](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4519) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)


<a id="method-capi_8f8423aaa10bef36"></a>
## `nk_strfilter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_char_ptr` | — |
| `regexp` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
NK_API int nk_strfilter ( const char * text , const char * regexp )
```

**Native result:** `int`.

**Call shape [`nk_strfilter`](../ui.lm2#L970):**

```lm2
ui\nuklear\nk_strfilter(input_text input_regexp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4078](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4078)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_528ac2690a93368c"></a>
## `nk_stricmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_char_ptr` | — |
| `s2` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
NK_API int nk_stricmp ( const char * s1 , const char * s2 )
```

**Native result:** `int`.

**Call shape [`nk_stricmp`](../ui.lm2#L950):**

```lm2
ui\nuklear\nk_stricmp(input_s1 input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4069](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4069)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41dd82314cc43c2f"></a>
## `nk_stricmpn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_char_ptr` | — |
| `s2` | `const_char_ptr` | — |
| `n` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_stricmpn ( const char * s1 , const char * s2 , int n )
```

**Native result:** `int`.

**Call shape [`nk_stricmpn`](../ui.lm2#L1781):**

```lm2
ui\nuklear\nk_stricmpn(input_s1 input_s2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4070](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4070)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de420af4d5515780"></a>
## `nk_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | — |

**LMX result type:** `int`.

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

**Call shape [`nk_strlen`](../ui.lm2#L959):**

```lm2
ui\nuklear\nk_strlen(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4068](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4068) · [overview.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d1435ccfb2d161b"></a>
## `nk_strmatch_fuzzy_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | — |
| `pattern` | `const_char_ptr` | — |
| `out_score` | `@int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_strmatch_fuzzy_string ( char const * str , char const * pattern , int * out_score )
```

**Native result:** `int`.

**Call shape [`nk_strmatch_fuzzy_string`](../ui.lm2#L1795):**

```lm2
ui\nuklear\nk_strmatch_fuzzy_string(input_str input_pattern input_out_score)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4079](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4079)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_303abd7fd70b68e9"></a>
## `nk_strmatch_fuzzy_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `txt` | `const_char_ptr` | — |
| `txt_len` | `int` | — |
| `pattern` | `const_char_ptr` | — |
| `out_score` | `@int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_strmatch_fuzzy_text ( const char * txt , int txt_len , const char * pattern , int * out_score )
```

**Native result:** `int`.

**Call shape [`nk_strmatch_fuzzy_text`](../ui.lm2#L1823):**

```lm2
ui\nuklear\nk_strmatch_fuzzy_text(input_txt input_txt_len input_pattern input_out_score)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4080](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4080)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3c679e961c12238"></a>
## `nk_stroke_arc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `cx` | `float` | — |
| `cy` | `float` | — |
| `radius` | `float` | — |
| `a_min` | `float` | — |
| `a_max` | `float` | — |
| `line_thickness` | `float` | — |
| `arg8` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_arc`](../ui.lm2#L3141):**

```lm2
ui\nuklear\nk_stroke_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_line_thickness input_arg8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4901](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4901) · [canvas.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L101) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_1d111926d79208b5"></a>
## `nk_stroke_circle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `line_thickness` | `float` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_circle`](../ui.lm2#L3277):**

```lm2
ui\nuklear\nk_stroke_circle(input_arg1 input_arg2 input_line_thickness input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4900](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4900) · [canvas.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L99) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_fa323dbe1b99d4d3"></a>
## `nk_stroke_curve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `float` | — |
| `arg3` | `float` | — |
| `arg4` | `float` | — |
| `arg5` | `float` | — |
| `arg6` | `float` | — |
| `arg7` | `float` | — |
| `arg8` | `float` | — |
| `arg9` | `float` | — |
| `line_thickness` | `float` | — |
| `arg11` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_curve`](../ui.lm2#L3091):**

```lm2
ui\nuklear\nk_stroke_curve(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_line_thickness input_arg11)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4898](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4898) · [canvas.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L98) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_26b2098bee7a2825"></a>
## `nk_stroke_line`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `x0` | `float` | — |
| `y0` | `float` | — |
| `x1` | `float` | — |
| `y1` | `float` | — |
| `line_thickness` | `float` | — |
| `arg7` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_line`](../ui.lm2#L3208):**

```lm2
ui\nuklear\nk_stroke_line(input_b input_x0 input_y0 input_x1 input_y1 input_line_thickness input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4896](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4896) · [nuklear.h:4897](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4897) · [canvas.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L96) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888)


<a id="method-capi_24bddefac7ef9efc"></a>
## `nk_stroke_polygon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `points` | `const_float_ptr` | — |
| `point_count` | `int` | — |
| `line_thickness` | `float` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_polygon`](../ui.lm2#L3028):**

```lm2
ui\nuklear\nk_stroke_polygon(input_arg1 input_points input_point_count input_line_thickness input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4904](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4904) · [canvas.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L84) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_a99f35f7d3c95415"></a>
## `nk_stroke_polyline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `points` | `const_float_ptr` | — |
| `point_count` | `int` | — |
| `line_thickness` | `float` | — |
| `col` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_polyline`](../ui.lm2#L3045):**

```lm2
ui\nuklear\nk_stroke_polyline(input_arg1 input_points input_point_count input_line_thickness input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4903) · [canvas.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L93) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_4a98783847176bc7"></a>
## `nk_stroke_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `rounding` | `float` | — |
| `line_thickness` | `float` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_rect`](../ui.lm2#L3261):**

```lm2
ui\nuklear\nk_stroke_rect(input_arg1 input_arg2 input_rounding input_line_thickness input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4899](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4899) · [canvas.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L97) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_6e16fc3c75d88581"></a>
## `nk_stroke_triangle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_command_buffer` | Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets. |
| `arg2` | `float` | — |
| `arg3` | `float` | — |
| `arg4` | `float` | — |
| `arg5` | `float` | — |
| `arg6` | `float` | — |
| `arg7` | `float` | — |
| `line_thichness` | `float` | — |
| `arg9` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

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

**Call shape [`nk_stroke_triangle`](../ui.lm2#L3117):**

```lm2
ui\nuklear\nk_stroke_triangle(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_line_thichness input_arg9)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4902](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4902) · [canvas.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L100) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_15c7c28291af5bbc"></a>
## `nk_strtod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | — |
| `endptr` | `@@char` | — |

**LMX result type:** `double`.

```c
NK_API double nk_strtod ( const char * str , char * * endptr )
```

**Native result:** `double`.

**Call shape [`nk_strtod`](../ui.lm2#L1867):**

```lm2
ui\nuklear\nk_strtod(input_str input_endptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4076](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4076)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a99b60b3fa344e95"></a>
## `nk_strtof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | — |
| `endptr` | `@@char` | — |

**LMX result type:** `float`.

```c
NK_API float nk_strtof ( const char * str , char * * endptr )
```

**Native result:** `float`.

**Call shape [`nk_strtof`](../ui.lm2#L1878):**

```lm2
ui\nuklear\nk_strtof(input_str input_endptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4072](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4072)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3beaea7a9d583664"></a>
## `nk_strtoi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | — |
| `endptr` | `@@char` | — |

**LMX result type:** `int`.

```c
NK_API int nk_strtoi ( const char * str , char * * endptr )
```

**Native result:** `int`.

**Call shape [`nk_strtoi`](../ui.lm2#L1889):**

```lm2
ui\nuklear\nk_strtoi(input_str input_endptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4071)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc3be71f0040cef6"></a>
## `nk_style_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_style_default ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_style_default`](../ui.lm2#L8941):**

```lm2
ui\nuklear\nk_style_default(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3929](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3929) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_bf146f8e47e3f525"></a>
## `nk_style_from_table`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_style_from_table ( struct nk_context * , const struct nk_color * )
```

**Native result:** `void`.

**Call shape [`nk_style_from_table`](../ui.lm2#L6325):**

```lm2
ui\nuklear\nk_style_from_table(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3930](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3930) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_710a340570033087"></a>
## `nk_style_get_color_by_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `enum_nk_style_colors` | — |

**LMX result type:** `const_char_ptr`.

```c
NK_API const char * nk_style_get_color_by_name ( enum nk_style_colors )
```

**Native result:** `const char *`.

**Call shape [`nk_style_get_color_by_name`](../ui.lm2#L1509):**

```lm2
ui\nuklear\nk_style_get_color_by_name(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3933](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3933)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5a0c684f76a5114"></a>
## `nk_style_hide_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_style_hide_cursor ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_style_hide_cursor`](../ui.lm2#L8947):**

```lm2
ui\nuklear\nk_style_hide_cursor(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3937](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_fb66355b563faf31"></a>
## `nk_style_item_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `struct_nk_style_item`.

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

**Call shape [`nk_style_item_color`](../ui.lm2#L9196):**

```lm2
ui\nuklear\nk_style_item_color(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5651](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5651) · [canvas.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L21) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_7db956857cc70ed3"></a>
## `nk_style_item_hide`

### Arguments

No arguments.

**LMX result type:** `struct_nk_style_item`.

```c
NK_API struct nk_style_item nk_style_item_hide ( void )
```

**Native result:** `struct nk_style_item`.

**Call shape [`nk_style_item_hide`](../ui.lm2#L8335):**

```lm2
ui\nuklear\nk_style_item_hide()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nuklear.h:5654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e719b6fb01b6302d"></a>
## `nk_style_item_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |

**LMX result type:** `struct_nk_style_item`.

```c
NK_API struct nk_style_item nk_style_item_image ( struct nk_image img )
```

**Native result:** `struct nk_style_item`.

**Call shape [`nk_style_item_image`](../ui.lm2#L9312):**

```lm2
ui\nuklear\nk_style_item_image(input_img)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5652](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5652) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_423bf10fd737c163"></a>
## `nk_style_item_nine_slice`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `slice` | `struct_nk_nine_slice` | — |

**LMX result type:** `struct_nk_style_item`.

```c
NK_API struct nk_style_item nk_style_item_nine_slice ( struct nk_nine_slice slice )
```

**Native result:** `struct nk_style_item`.

**Call shape [`nk_style_item_nine_slice`](../ui.lm2#L9352):**

```lm2
ui\nuklear\nk_style_item_nine_slice(input_slice)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:5653](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5653)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80f91765b4382b13"></a>
## `nk_style_load_all_cursors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_cursor` | — |

```c
NK_API void nk_style_load_all_cursors ( struct nk_context * , const struct nk_cursor * )
```

**Native result:** `void`.

**Call shape [`nk_style_load_all_cursors`](../ui.lm2#L6353):**

```lm2
ui\nuklear\nk_style_load_all_cursors(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3932](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3932) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_5cdf09a75f220080"></a>
## `nk_style_load_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_style_cursor` | — |
| `arg3` | `@const_struct_nk_cursor` | — |

```c
NK_API void nk_style_load_cursor ( struct nk_context * , enum nk_style_cursor , const struct nk_cursor * )
```

**Native result:** `void`.

**Call shape [`nk_style_load_cursor`](../ui.lm2#L5326):**

```lm2
ui\nuklear\nk_style_load_cursor(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3931) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2246b4a8ad055fd3"></a>
## `nk_style_pop_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_pop_color ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_pop_color`](../ui.lm2#L8738):**

```lm2
ui\nuklear\nk_style_pop_color(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3951](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3951) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_802058d68ae163e2"></a>
## `nk_style_pop_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_pop_flags ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_pop_flags`](../ui.lm2#L8744):**

```lm2
ui\nuklear\nk_style_pop_flags(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3950](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3950) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_c59d91329b46b7d8"></a>
## `nk_style_pop_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_style_pop_float`](../ui.lm2#L8750):**

```lm2
ui\nuklear\nk_style_pop_float(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3947](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3947) · [overview.c:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1159) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6b6b41f47e14c91a"></a>
## `nk_style_pop_font`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_pop_font ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_pop_font`](../ui.lm2#L8756):**

```lm2
ui\nuklear\nk_style_pop_font(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3946](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3946) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_9dfd2c12ee0dd9c5"></a>
## `nk_style_pop_style_item`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_pop_style_item ( struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_pop_style_item`](../ui.lm2#L8762):**

```lm2
ui\nuklear\nk_style_pop_style_item(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3949](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3949) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6dac48410905e479"></a>
## `nk_style_pop_vec2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_style_pop_vec2`](../ui.lm2#L8768):**

```lm2
ui\nuklear\nk_style_pop_vec2(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3948](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3948) · [overview.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1165) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_47cafc29b29dc96f"></a>
## `nk_style_push_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_push_color ( struct nk_context * , struct nk_color * , struct nk_color )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_push_color`](../ui.lm2#L6715):**

```lm2
ui\nuklear\nk_style_push_color(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3944](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3944) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_dfc7f4e69d18c5b9"></a>
## `nk_style_push_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@nk_flags` | — |
| `arg3` | `nk_flags` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_push_flags ( struct nk_context * , nk_flags * , nk_flags )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_push_flags`](../ui.lm2#L6607):**

```lm2
ui\nuklear\nk_style_push_flags(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3943](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3943) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_fd37e9cdfde7c8e7"></a>
## `nk_style_push_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@float` | — |
| `arg3` | `float` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_style_push_float`](../ui.lm2#L6592):**

```lm2
ui\nuklear\nk_style_push_float(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3940](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3940) · [overview.c:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1143) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4a0a2f6e00d6f60c"></a>
## `nk_style_push_font`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_user_font` | Application font interface: font height and text-width callback with user data, plus glyph-query callback and atlas texture when vertex output is enabled. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_push_font ( struct nk_context * , const struct nk_user_font * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_push_font`](../ui.lm2#L6565):**

```lm2
ui\nuklear\nk_style_push_font(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3939) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:4262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4262)


<a id="method-capi_54b023914d1897f9"></a>
## `nk_style_push_style_item`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@struct_nk_style_item` | — |
| `arg3` | `struct_nk_style_item` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_push_style_item ( struct nk_context * , struct nk_style_item * , struct nk_style_item )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_push_style_item`](../ui.lm2#L6787):**

```lm2
ui\nuklear\nk_style_push_style_item(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3942](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3942) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_837e79c0956088ad"></a>
## `nk_style_push_vec2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@struct_nk_vec2` | — |
| `arg3` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_style_push_vec2`](../ui.lm2#L6802):**

```lm2
ui\nuklear\nk_style_push_vec2(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3941) · [overview.c:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1142) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_55957c74b9575ee2"></a>
## `nk_style_set_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_style_cursor` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_style_set_cursor ( struct nk_context * , enum nk_style_cursor )
```

**Native result:** `nk_bool`.

**Call shape [`nk_style_set_cursor`](../ui.lm2#L5312):**

```lm2
ui\nuklear\nk_style_set_cursor(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3935](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3935) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_9690dc8b64844b99"></a>
## `nk_style_set_font`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@const_struct_nk_user_font` | Application font interface: font height and text-width callback with user data, plus glyph-query callback and atlas texture when vertex output is enabled. |

```c
NK_API void nk_style_set_font ( struct nk_context * , const struct nk_user_font * )
```

**Native result:** `void`.

**Call shape [`nk_style_set_font`](../ui.lm2#L6577):**

```lm2
ui\nuklear\nk_style_set_font(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3934](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3934) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:4262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4262)


<a id="method-capi_2442a1e628b1408d"></a>
## `nk_style_show_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_style_show_cursor ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_style_show_cursor`](../ui.lm2#L8953):**

```lm2
ui\nuklear\nk_style_show_cursor(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3936](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_dd63ad3c000448be"></a>
## `nk_sub9slice_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | — |
| `w` | `nk_ushort` | — |
| `h` | `nk_ushort` | — |
| `sub_region` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `l` | `nk_ushort` | — |
| `t` | `nk_ushort` | — |
| `r` | `nk_ushort` | — |
| `b` | `nk_ushort` | — |

**LMX result type:** `struct_nk_nine_slice`.

```c
NK_API struct nk_nine_slice nk_sub9slice_handle ( nk_handle , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape [`nk_sub9slice_handle`](../ui.lm2#L2019):**

```lm2
ui\nuklear\nk_sub9slice_handle(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4041](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4041) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_fc834d1e2a520f42"></a>
## `nk_sub9slice_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `w` | `nk_ushort` | — |
| `h` | `nk_ushort` | — |
| `sub_region` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `l` | `nk_ushort` | — |
| `t` | `nk_ushort` | — |
| `r` | `nk_ushort` | — |
| `b` | `nk_ushort` | — |

**LMX result type:** `struct_nk_nine_slice`.

```c
NK_API struct nk_nine_slice nk_sub9slice_id ( int , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape [`nk_sub9slice_id`](../ui.lm2#L1961):**

```lm2
ui\nuklear\nk_sub9slice_id(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4040](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4040) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_1010430f6eae0792"></a>
## `nk_sub9slice_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |
| `w` | `nk_ushort` | — |
| `h` | `nk_ushort` | — |
| `sub_region` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `l` | `nk_ushort` | — |
| `t` | `nk_ushort` | — |
| `r` | `nk_ushort` | — |
| `b` | `nk_ushort` | — |

**LMX result type:** `struct_nk_nine_slice`.

```c
NK_API struct nk_nine_slice nk_sub9slice_ptr ( void * , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )
```

**Native result:** `struct nk_nine_slice`.

**Call shape [`nk_sub9slice_ptr`](../ui.lm2#L2091):**

```lm2
ui\nuklear\nk_sub9slice_ptr(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4039](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4039) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_6f01a5fe3f0b7fdb"></a>
## `nk_subimage_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `nk_handle` | — |
| `w` | `nk_ushort` | — |
| `h` | `nk_ushort` | — |
| `sub_region` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `struct_nk_image`.

```c
NK_API struct nk_image nk_subimage_handle ( nk_handle , nk_ushort w , nk_ushort h , struct nk_rect sub_region )
```

**Native result:** `struct nk_image`.

**Call shape [`nk_subimage_handle`](../ui.lm2#L1995):**

```lm2
ui\nuklear\nk_subimage_handle(input_arg1 input_w input_h input_sub_region)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4029](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4029) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_43b53faa7d23ce6f"></a>
## `nk_subimage_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `w` | `nk_ushort` | — |
| `h` | `nk_ushort` | — |
| `sub_region` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `struct_nk_image`.

```c
NK_API struct nk_image nk_subimage_id ( int , nk_ushort w , nk_ushort h , struct nk_rect sub_region )
```

**Native result:** `struct nk_image`.

**Call shape [`nk_subimage_id`](../ui.lm2#L1937):**

```lm2
ui\nuklear\nk_subimage_id(input_arg1 input_w input_h input_sub_region)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4028](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4028) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_873069c5c1a6dd91"></a>
## `nk_subimage_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |
| `w` | `nk_ushort` | — |
| `h` | `nk_ushort` | — |
| `sub_region` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |

**LMX result type:** `struct_nk_image`.

```c
NK_API struct nk_image nk_subimage_ptr ( void * , nk_ushort w , nk_ushort h , struct nk_rect sub_region )
```

**Native result:** `struct nk_image`.

**Call shape [`nk_subimage_ptr`](../ui.lm2#L2067):**

```lm2
ui\nuklear\nk_subimage_ptr(input_arg1 input_w input_h input_sub_region)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4027](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4027) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_e17645f86d713037"></a>
## `nk_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `nk_flags` | — |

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

**Call shape [`nk_text`](../ui.lm2#L4013):**

```lm2
ui\nuklear\nk_text(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3356](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3356) · [overview.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L185) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_fd7a20de933e7e34"></a>
## `nk_text_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `nk_flags` | — |
| `arg5` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_text_colored ( struct nk_context * , const char * , int , nk_flags , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_text_colored`](../ui.lm2#L4143):**

```lm2
ui\nuklear\nk_text_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3357](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3357) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_14949e21f7607f62"></a>
## `nk_text_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

```c
NK_API void nk_text_wrap ( struct nk_context * , const char * , int )
```

**Native result:** `void`.

**Call shape [`nk_text_wrap`](../ui.lm2#L3767):**

```lm2
ui\nuklear\nk_text_wrap(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3358](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3358) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_d696245e1dd2d5bd"></a>
## `nk_text_wrap_colored`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_text_wrap_colored ( struct nk_context * , const char * , int , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_text_wrap_colored`](../ui.lm2#L4342):**

```lm2
ui\nuklear\nk_text_wrap_colored(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3359](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3359) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_7459266e6222238e"></a>
## `nk_textedit_cut`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_textedit_cut ( struct nk_text_edit * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_textedit_cut`](../ui.lm2#L9108):**

```lm2
ui\nuklear\nk_textedit_cut(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4641](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4641) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_27c184e6037e4752"></a>
## `nk_textedit_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `where` | `int` | — |
| `len` | `int` | — |

```c
NK_API void nk_textedit_delete ( struct nk_text_edit * , int where , int len )
```

**Native result:** `void`.

**Call shape [`nk_textedit_delete`](../ui.lm2#L8076):**

```lm2
ui\nuklear\nk_textedit_delete(input_arg1 input_where input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4638](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4638) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_6a3c12cecb190f31"></a>
## `nk_textedit_delete_selection`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

```c
NK_API void nk_textedit_delete_selection ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape [`nk_textedit_delete_selection`](../ui.lm2#L9117):**

```lm2
ui\nuklear\nk_textedit_delete_selection(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4639](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4639) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_291d19503322b363"></a>
## `nk_textedit_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

```c
NK_API void nk_textedit_free ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape [`nk_textedit_free`](../ui.lm2#L9123):**

```lm2
ui\nuklear\nk_textedit_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4636](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4636) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_ce9959ff7819d8ef"></a>
## `nk_textedit_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `arg2` | `@const_struct_nk_allocator` | Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them. |
| `size` | `nk_size` | — |

```c
NK_API void nk_textedit_init ( struct nk_text_edit * , const struct nk_allocator * , nk_size size )
```

**Native result:** `void`.

**Call shape [`nk_textedit_init`](../ui.lm2#L8105):**

```lm2
ui\nuklear\nk_textedit_init(input_arg1 input_arg2 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4634](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4634) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601) · [nuklear.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L512)


<a id="method-capi_7cf94e8ea44d964d"></a>
## `nk_textedit_init_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

```c
NK_API void nk_textedit_init_default ( struct nk_text_edit * )
```

text editor

**Native result:** `void`.

**Call shape [`nk_textedit_init_default`](../ui.lm2#L9130):**

```lm2
ui\nuklear\nk_textedit_init_default(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4630](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4630) · [nuklear.h:4632](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4632) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_f7938f3c7cf151cb"></a>
## `nk_textedit_init_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `memory` | `@` | — |
| `size` | `nk_size` | — |

```c
NK_API void nk_textedit_init_fixed ( struct nk_text_edit * , void * memory , nk_size size )
```

**Native result:** `void`.

**Call shape [`nk_textedit_init_fixed`](../ui.lm2#L8090):**

```lm2
ui\nuklear\nk_textedit_init_fixed(input_arg1 input_memory input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4635) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_a87f1069cd500e57"></a>
## `nk_textedit_paste`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `arg2` | `const_char_ptr` | — |
| `len` | `int` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_textedit_paste ( struct nk_text_edit * , char const * , int len )
```

**Native result:** `nk_bool`.

**Call shape [`nk_textedit_paste`](../ui.lm2#L8049):**

```lm2
ui\nuklear\nk_textedit_paste(input_arg1 input_arg2 input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4642](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4642) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_96817f3ca103294e"></a>
## `nk_textedit_redo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

```c
NK_API void nk_textedit_redo ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape [`nk_textedit_redo`](../ui.lm2#L9136):**

```lm2
ui\nuklear\nk_textedit_redo(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4644](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4644) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_701196cbfd3ace0e"></a>
## `nk_textedit_select_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

```c
NK_API void nk_textedit_select_all ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape [`nk_textedit_select_all`](../ui.lm2#L9142):**

```lm2
ui\nuklear\nk_textedit_select_all(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4640](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4640) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_0c53efc7a041b69c"></a>
## `nk_textedit_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |
| `arg2` | `const_char_ptr` | — |
| `total_len` | `int` | — |

```c
NK_API void nk_textedit_text ( struct nk_text_edit * , const char * , int total_len )
```

**Native result:** `void`.

**Call shape [`nk_textedit_text`](../ui.lm2#L8062):**

```lm2
ui\nuklear\nk_textedit_text(input_arg1 input_arg2 input_total_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4637](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4637) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_c56a09053f5761ed"></a>
## `nk_textedit_undo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_text_edit` | Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history. |

```c
NK_API void nk_textedit_undo ( struct nk_text_edit * )
```

**Native result:** `void`.

**Call shape [`nk_textedit_undo`](../ui.lm2#L9148):**

```lm2
ui\nuklear\nk_textedit_undo(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4643](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4643) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)


<a id="method-capi_050a942ddf9b75c0"></a>
## `nk_tooltip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `const_char_ptr` | — |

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

**Call shape [`nk_tooltip`](../ui.lm2#L3408):**

```lm2
ui\nuklear\nk_tooltip(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3839](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3839) · [overview.c:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L882) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_24b33a5b77607f00"></a>
## `nk_tooltip_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `width` | `float` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tooltip_begin ( struct nk_context * , float width )
```

**Native result:** `nk_bool`.

**Call shape [`nk_tooltip_begin`](../ui.lm2#L5786):**

```lm2
ui\nuklear\nk_tooltip_begin(input_arg1 input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3850](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3850) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6c42ef2bcd1775c5"></a>
## `nk_tooltip_begin_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `float` | — |
| `arg3` | `enum_nk_tooltip_pos` | — |
| `arg4` | `struct_nk_vec2` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tooltip_begin_offset ( struct nk_context * , float , enum nk_tooltip_pos , struct nk_vec2 )
```

**Native result:** `nk_bool`.

**Call shape [`nk_tooltip_begin_offset`](../ui.lm2#L5816):**

```lm2
ui\nuklear\nk_tooltip_begin_offset(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3851](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3851) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a5c1dfa34906a8fb"></a>
## `nk_tooltip_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_tooltip_end ( struct nk_context * )
```

**Native result:** `void`.

**Call shape [`nk_tooltip_end`](../ui.lm2#L8959):**

```lm2
ui\nuklear\nk_tooltip_end(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3852](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3852) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6c0a3b5f6601844a"></a>
## `nk_tooltip_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `text` | `const_char_ptr` | — |
| `position` | `enum_nk_tooltip_pos` | — |
| `offset` | `struct_nk_vec2` | — |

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

**Call shape [`nk_tooltip_offset`](../ui.lm2#L3689):**

```lm2
ui\nuklear\nk_tooltip_offset(input_ctx input_text input_position input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3840](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3840) · [overview.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L906) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_b0309f1d9e234ef1"></a>
## `nk_tooltipf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
NK_API void nk_tooltipf ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 2 )
```

**Native result:** `void`.

**Call form `nk_tooltipf`:** variadic arguments require a finite typed specialization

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

Source: [nuklear.h:3845](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3845) · [overview.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L740) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_40bb0246da276755"></a>
## `nk_tooltipf_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tooltip_pos` | — |
| `arg3` | `struct_nk_vec2` | — |
| `arg4` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
NK_API void nk_tooltipf_offset ( struct nk_context * , enum nk_tooltip_pos , struct nk_vec2 , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 4 )
```

**Native result:** `void`.

**Call form `nk_tooltipf_offset`:** variadic arguments require a finite typed specialization

Source: [nuklear.h:3847](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3847) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a08c719a748a7a68"></a>
## `nk_tooltipfv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `arg3` | `va_list` | — |

```c
NK_API void nk_tooltipfv ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 2 )
```

**Native result:** `void`.

**Call shape [`nk_tooltipfv`](../ui.lm2#L6271):**

```lm2
ui\nuklear\nk_tooltipfv(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3846) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_4d756c1bd6accc83"></a>
## `nk_tooltipfv_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tooltip_pos` | — |
| `arg3` | `struct_nk_vec2` | — |
| `arg4` | `@NK_PRINTF_FORMAT_STRING_const_char` | — |
| `arg5` | `va_list` | — |

```c
NK_API void nk_tooltipfv_offset ( struct nk_context * , enum nk_tooltip_pos , struct nk_vec2 , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 4 )
```

**Native result:** `void`.

**Call shape [`nk_tooltipfv_offset`](../ui.lm2#L5552):**

```lm2
ui\nuklear\nk_tooltipfv_offset(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3848) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_8c873117540aa331"></a>
## `nk_tree_element_image_push_hashed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tree_type` | — |
| `arg3` | `struct_nk_image` | Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use. |
| `title` | `const_char_ptr` | — |
| `initial_state` | `enum_nk_collapse_states` | — |
| `selected` | `@nk_bool` | — |
| `hash` | `const_char_ptr` | — |
| `len` | `int` | — |
| `seed` | `int` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tree_element_image_push_hashed ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states initial_state , nk_bool * selected , const char * hash , int len , int seed )
```

**Native result:** `nk_bool`.

**Call shape [`nk_tree_element_image_push_hashed`](../ui.lm2#L5679):**

```lm2
ui\nuklear\nk_tree_element_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_selected input_hash input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3285](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3285) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)


<a id="method-capi_1e7d4b45c273d94c"></a>
## `nk_tree_element_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_tree_element_pop`](../ui.lm2#L8965):**

```lm2
ui\nuklear\nk_tree_element_pop(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3286](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3286) · [overview.c:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1123) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_ccecac541ae04e23"></a>
## `nk_tree_element_push_hashed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tree_type` | — |
| `title` | `const_char_ptr` | — |
| `initial_state` | `enum_nk_collapse_states` | — |
| `selected` | `@nk_bool` | — |
| `hash` | `const_char_ptr` | — |
| `len` | `int` | — |
| `seed` | `int` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tree_element_push_hashed ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states initial_state , nk_bool * selected , const char * hash , int len , int seed )
```

**Native result:** `nk_bool`.

**Call shape [`nk_tree_element_push_hashed`](../ui.lm2#L5605):**

```lm2
ui\nuklear\nk_tree_element_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_selected input_hash input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3284](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3284) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_79dac62e85860ae5"></a>
## `nk_tree_image_push_hashed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tree_type` | [in] Tree-header presentation: NK_TREE_TAB for a collapsible UI section or NK_TREE_NODE for a tree node. |
| `arg3` | `struct_nk_image` | [in] Image displayed in the tree header to the left of its text label. |
| `title` | `const_char_ptr` | [in] \| Label printed in the tree header |
| `initial_state` | `enum_nk_collapse_states` | — |
| `hash` | `const_char_ptr` | [in] \| Memory block or string to generate the ID from |
| `len` | `int` | [in] \| Size of passed memory block or string in __hash__ |
| `seed` | `int` | [in] \| Seeding value if this function is called in a loop or default to `0` |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tree_image_push_hashed ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states initial_state , const char * hash , int len , int seed )
```

# # nk_tree_image_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_image_push_hashed(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape [`nk_tree_image_push_hashed`](../ui.lm2#L5710):**

```lm2
ui\nuklear\nk_tree_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_hash input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3196](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3196) · [nuklear.h:3217](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3217) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:3207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3207) · [nuklear.h:23200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23200) · [nuklear.h:3208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3208)


<a id="method-capi_32608a5b40f2167e"></a>
## `nk_tree_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_tree_pop`](../ui.lm2#L8972):**

```lm2
ui\nuklear\nk_tree_pop(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3219](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3219) · [nuklear.h:3230](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3230) · [overview.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L77) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_efd02c6a1e819926"></a>
## `nk_tree_push_hashed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tree_type` | [in] Tree-header presentation: NK_TREE_TAB for a collapsible UI section or NK_TREE_NODE for a tree node. |
| `title` | `const_char_ptr` | [in] \| Label printed in the tree header |
| `initial_state` | `enum_nk_collapse_states` | — |
| `hash` | `const_char_ptr` | [in] \| Memory block or string to generate the ID from |
| `len` | `int` | [in] \| Size of passed memory block or string in __hash__ |
| `seed` | `int` | [in] \| Seeding value if this function is called in a loop or default to `0` |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tree_push_hashed ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states initial_state , const char * hash , int len , int seed )
```

# # nk_tree_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_push_hashed(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape [`nk_tree_push_hashed`](../ui.lm2#L5580):**

```lm2
ui\nuklear\nk_tree_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_hash input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3129](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3129) · [nuklear.h:3149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3149) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:3140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3140) · [nuklear.h:23193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23193)


<a id="method-capi_1b34de6b30d66330"></a>
## `nk_tree_state_image_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tree_type` | [in] Tree-header presentation: NK_TREE_TAB for a collapsible UI section or NK_TREE_NODE for a tree node. |
| `arg3` | `struct_nk_image` | [in] Image displayed in the tree header to the left of its text label. |
| `title` | `const_char_ptr` | [in] \| Label printed in the tree header |
| `state` | `@enum_nk_collapse_states` | [in] \| Persistent state to update |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_tree_state_image_push ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states * state )
```

# # nk_tree_state_image_push Start a collapsible UI section with image and label header and external state management ```c nk_bool nk_tree_state_image_push(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states *state); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

**Call shape [`nk_tree_state_image_push`](../ui.lm2#L5651):**

```lm2
ui\nuklear\nk_tree_state_image_push(input_arg1 input_arg2 input_arg3 input_title input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3250](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3250) · [nuklear.h:3267](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3267) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:3261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3261) · [nuklear.h:23168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23168) · [nuklear.h:3260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3260)


<a id="method-capi_ba3a825a2699b783"></a>
## `nk_tree_state_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

```c
NK_API void nk_tree_state_pop ( struct nk_context * )
```

# # nk_tree_state_pop Ends a collapsabale UI section ```c void nk_tree_state_pop(struct nk_context*); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_tree_state_pop`](../ui.lm2#L8979):**

```lm2
ui\nuklear\nk_tree_state_pop(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3269](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3269) · [nuklear.h:3280](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3280) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_2ab42c87768c7937"></a>
## `nk_tree_state_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_tree_type` | [in] Tree-header presentation: NK_TREE_TAB for a collapsible UI section or NK_TREE_NODE for a tree node. |
| `title` | `const_char_ptr` | [in] \| Label printed in the tree header |
| `state` | `@enum_nk_collapse_states` | [in] \| Persistent state to update |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_tree_state_push`](../ui.lm2#L5627):**

```lm2
ui\nuklear\nk_tree_state_push(input_arg1 input_arg2 input_title input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3232](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3232) · [nuklear.h:3248](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3248) · [overview.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L70) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:3242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3242) · [nuklear.h:23162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L23162)


<a id="method-capi_e9b574c66e59db49"></a>
## `nk_triangle_from_direction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@struct_nk_vec2` | — |
| `r` | `struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `pad_x` | `float` | — |
| `pad_y` | `float` | — |
| `arg5` | `enum_nk_heading` | — |

```c
NK_API void nk_triangle_from_direction ( struct nk_vec2 * result , struct nk_rect r , float pad_x , float pad_y , enum nk_heading )
```

**Native result:** `void`.

**Call shape [`nk_triangle_from_direction`](../ui.lm2#L8122):**

```lm2
ui\nuklear\nk_triangle_from_direction(input_result input_r input_pad_x input_pad_y input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4048](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4048) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)


<a id="method-capi_ccef0908ebf2c811"></a>
## `nk_utf_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_char_ptr` | — |
| `length` | `int` | — |
| `index` | `int` | — |
| `unicode` | `@nk_rune` | — |
| `len` | `@int` | — |

**LMX result type:** `const_char_ptr`.

```c
NK_API const char * nk_utf_at ( const char * buffer , int length , int index , nk_rune * unicode , int * len )
```

**Native result:** `const char *`.

**Call shape [`nk_utf_at`](../ui.lm2#L1841):**

```lm2
ui\nuklear\nk_utf_at(input_buffer input_length input_index input_unicode input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4089](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4089)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27724940f9cd028a"></a>
## `nk_utf_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `@nk_rune` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_utf_decode ( const char * , nk_rune * , int )
```

**Native result:** `int`.

**Call shape [`nk_utf_decode`](../ui.lm2#L1855):**

```lm2
ui\nuklear\nk_utf_decode(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4086)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40dc31df401139f1"></a>
## `nk_utf_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `nk_rune` | — |
| `arg2` | `@char` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_utf_encode ( nk_rune , char * , int )
```

**Native result:** `int`.

**Call shape [`nk_utf_encode`](../ui.lm2#L2033):**

```lm2
ui\nuklear\nk_utf_encode(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4087](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4087)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9639d1458ff17a8"></a>
## `nk_utf_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `byte_len` | `int` | — |

**LMX result type:** `int`.

```c
NK_API int nk_utf_len ( const char * , int byte_len )
```

**Native result:** `int`.

**Call shape [`nk_utf_len`](../ui.lm2#L1807):**

```lm2
ui\nuklear\nk_utf_len(input_arg1 input_byte_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4088](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4088)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2924798567e57118"></a>
## `nk_value_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `int` | — |

```c
NK_API void nk_value_bool ( struct nk_context * , const char * prefix , int )
```

**Native result:** `void`.

**Call shape [`nk_value_bool`](../ui.lm2#L3780):**

```lm2
ui\nuklear\nk_value_bool(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3375](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3375) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_3f65388a67432577"></a>
## `nk_value_color_byte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_value_color_byte ( struct nk_context * , const char * prefix , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_value_color_byte`](../ui.lm2#L4827):**

```lm2
ui\nuklear\nk_value_color_byte(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3379](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3379) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_fb87ab334baf4aea"></a>
## `nk_value_color_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_value_color_float ( struct nk_context * , const char * prefix , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_value_color_float`](../ui.lm2#L4835):**

```lm2
ui\nuklear\nk_value_color_float(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3380](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3380) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_b6fcbc01b4a3a433"></a>
## `nk_value_color_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `struct_nk_color` | Display color with red, green, blue and opacity components stored as bytes (0–255). |

```c
NK_API void nk_value_color_hex ( struct nk_context * , const char * prefix , struct nk_color )
```

**Native result:** `void`.

**Call shape [`nk_value_color_hex`](../ui.lm2#L4843):**

```lm2
ui\nuklear\nk_value_color_hex(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3381](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3381) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)


<a id="method-capi_4e5e2dadefae1841"></a>
## `nk_value_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `float` | — |

```c
NK_API void nk_value_float ( struct nk_context * , const char * prefix , float )
```

**Native result:** `void`.

**Call shape [`nk_value_float`](../ui.lm2#L3703):**

```lm2
ui\nuklear\nk_value_float(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3378](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3378) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a93ded5c6fc6d38c"></a>
## `nk_value_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `int` | — |

```c
NK_API void nk_value_int ( struct nk_context * , const char * prefix , int )
```

**Native result:** `void`.

**Call shape [`nk_value_int`](../ui.lm2#L3788):**

```lm2
ui\nuklear\nk_value_int(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3376](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3376) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_0c820a467410a3b2"></a>
## `nk_value_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `prefix` | `const_char_ptr` | — |
| `arg3` | `uint` | — |

```c
NK_API void nk_value_uint ( struct nk_context * , const char * prefix , unsigned int )
```

**Native result:** `void`.

**Call shape [`nk_value_uint`](../ui.lm2#L5020):**

```lm2
ui\nuklear\nk_value_uint(input_arg1 input_prefix input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3377](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3377) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_b428487a7d4e1d0f"></a>
## `nk_vec2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | — |
| `y` | `float` | — |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_vec2`](../ui.lm2#L1651):**

```lm2
ui\nuklear\nk_vec2(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4050](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050) · [canvas.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26d1a063be19cc6d"></a>
## `nk_vec2i`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | — |
| `y` | `int` | — |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_vec2i ( int x , int y )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_vec2i`](../ui.lm2#L1752):**

```lm2
ui\nuklear\nk_vec2i(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa456cd26b908126"></a>
## `nk_vec2iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xy` | `const_int_ptr` | — |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_vec2iv ( const int * xy )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_vec2iv`](../ui.lm2#L1090):**

```lm2
ui\nuklear\nk_vec2iv(input_xy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90960ed95cbdea23"></a>
## `nk_vec2v`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xy` | `const_float_ptr` | — |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_vec2v ( const float * xy )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_vec2v`](../ui.lm2#L1035):**

```lm2
ui\nuklear\nk_vec2v(input_xy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:4052](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7137042199abccbc"></a>
## `nk_widget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_nk_rect` | Rectangular layout/drawing region described by its x/y origin and width/height. |
| `arg2` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `enum_nk_widget_layout_states`.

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

**Call shape [`nk_widget`](../ui.lm2#L7761):**

```lm2
ui\nuklear\nk_widget(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3325](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3325) · [canvas.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L32) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_f82a5e7873553b85"></a>
## `nk_widget_bounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_widget_bounds`](../ui.lm2#L8449):**

```lm2
ui\nuklear\nk_widget_bounds(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3327](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3327) · [overview.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L810) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_7e593afa9f63654c"></a>
## `nk_widget_disable_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_widget_disable_begin`](../ui.lm2#L9002):**

```lm2
ui\nuklear\nk_widget_disable_begin(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3336](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3336) · [overview.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L165) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_1e227fafbaafc8ad"></a>
## `nk_widget_disable_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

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

**Call shape [`nk_widget_disable_end`](../ui.lm2#L9007):**

```lm2
ui\nuklear\nk_widget_disable_end(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3337](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3337) · [overview.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L212) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_6257222150e73413"></a>
## `nk_widget_has_mouse_click_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_buttons` | — |
| `down` | `nk_bool` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_widget_has_mouse_click_down ( const struct nk_context * , enum nk_buttons , nk_bool down )
```

**Native result:** `nk_bool`.

**Call shape [`nk_widget_has_mouse_click_down`](../ui.lm2#L2198):**

```lm2
ui\nuklear\nk_widget_has_mouse_click_down(input_arg1 input_arg2 input_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3334](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3334) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_e1a3889ec7cf8385"></a>
## `nk_widget_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `float`.

```c
NK_API float nk_widget_height ( const struct nk_context * )
```

**Native result:** `float`.

**Call shape [`nk_widget_height`](../ui.lm2#L8423):**

```lm2
ui\nuklear\nk_widget_height(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3331](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3331) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_7ea49e098da3ca97"></a>
## `nk_widget_is_hovered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_widget_is_hovered ( const struct nk_context * )
```

**Native result:** `nk_bool`.

**Call shape [`nk_widget_is_hovered`](../ui.lm2#L8439):**

```lm2
ui\nuklear\nk_widget_is_hovered(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3332](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3332) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_10b6a923c4fc0907"></a>
## `nk_widget_is_mouse_clicked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |
| `arg2` | `enum_nk_buttons` | — |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_widget_is_mouse_clicked ( const struct nk_context * , enum nk_buttons )
```

**Native result:** `nk_bool`.

**Call shape [`nk_widget_is_mouse_clicked`](../ui.lm2#L2183):**

```lm2
ui\nuklear\nk_widget_is_mouse_clicked(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3333](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3333) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_38b1d80646c68ca9"></a>
## `nk_widget_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_widget_position ( const struct nk_context * )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_widget_position`](../ui.lm2#L8459):**

```lm2
ui\nuklear\nk_widget_position(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3328](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3328) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_5c324c5388a17c3c"></a>
## `nk_widget_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `struct_nk_vec2`.

```c
NK_API struct nk_vec2 nk_widget_size ( const struct nk_context * )
```

**Native result:** `struct nk_vec2`.

**Call shape [`nk_widget_size`](../ui.lm2#L8465):**

```lm2
ui\nuklear\nk_widget_size(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3329](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3329) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_a690eca7f174f7ec"></a>
## `nk_widget_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_struct_nk_context` | Nuklear GUI context holding window, memory, input, style, command and timing state. |

**LMX result type:** `float`.

```c
NK_API float nk_widget_width ( const struct nk_context * )
```

**Native result:** `float`.

**Call shape [`nk_widget_width`](../ui.lm2#L8429):**

```lm2
ui\nuklear\nk_widget_width(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:3330](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3330) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)


<a id="method-capi_81682c171170f2e5"></a>
## `nk_window_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to close |

```c
NK_API void nk_window_close ( struct nk_context * ctx , const char * name )
```

# # nk_window_close Closes a window and marks it for being freed at the end of the frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_close`](../ui.lm2#L3432):**

```lm2
ui\nuklear\nk_window_close(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2071) · [nuklear.h:2084](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)


<a id="method-capi_01b1405ed6a0267e"></a>
## `nk_window_collapse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to close |
| `state` | `enum_nk_collapse_states` | [in] \| value out of nk_collapse_states section |

```c
NK_API void nk_window_collapse ( struct nk_context * ctx , const char * name , enum nk_collapse_states state )
```

# # nk_window_collapse Updates collapse state of a window with given name ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_collapse`](../ui.lm2#L3592):**

```lm2
ui\nuklear\nk_window_collapse(input_ctx input_name input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2086) · [nuklear.h:2100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)


<a id="method-capi_b3372cc955e56e13"></a>
## `nk_window_collapse_if`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to either collapse or maximize |
| `state` | `enum_nk_collapse_states` | [in] \| value out of nk_collapse_states section the window should be put into |
| `cond` | `int` | [in] \| condition that has to be met to actually commit the collapse state change |

```c
NK_API void nk_window_collapse_if ( struct nk_context * ctx , const char * name , enum nk_collapse_states state , int cond )
```

# # nk_window_collapse_if Updates collapse state of a window with given name if given condition is met ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_collapse_if`](../ui.lm2#L3609):**

```lm2
ui\nuklear\nk_window_collapse_if(input_ctx input_name input_state input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2102) · [nuklear.h:2117](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)


<a id="method-capi_39b2c246ebed4243"></a>
## `nk_window_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Window identifier |

**LMX result type:** `@struct_nk_window`.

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

**Call shape [`nk_window_find`](../ui.lm2#L2170):**

```lm2
ui\nuklear\nk_window_find(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1600) · [nuklear.h:1616](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)


<a id="method-capi_e626cb3cee8535f9"></a>
## `nk_window_get_bounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_window_get_bounds`](../ui.lm2#L8575):**

```lm2
ui\nuklear\nk_window_get_bounds(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1618](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1618) · [nuklear.h:1635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1635) · [node_editor.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L320)


<a id="method-capi_11c04f70d2b9ff7c"></a>
## `nk_window_get_canvas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `@struct_nk_command_buffer`.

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

**Call shape [`nk_window_get_canvas`](../ui.lm2#L8534):**

```lm2
ui\nuklear\nk_window_get_canvas(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1816](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1816) · [nuklear.h:1833](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1833) · [canvas.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L33)


<a id="method-capi_2ff381b020e1590f"></a>
## `nk_window_get_content_region`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `struct_nk_rect`.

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

**Call shape [`nk_window_get_content_region`](../ui.lm2#L8584):**

```lm2
ui\nuklear\nk_window_get_content_region(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1733](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1733) · [nuklear.h:1752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752) · [canvas.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L30)


<a id="method-capi_9cc8bcbc39b46d05"></a>
## `nk_window_get_content_region_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_window_get_content_region_max`](../ui.lm2#L8597):**

```lm2
ui\nuklear\nk_window_get_content_region_max(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1775](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1775) · [nuklear.h:1794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)


<a id="method-capi_f57870da2e627d6c"></a>
## `nk_window_get_content_region_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct  returns `nk_vec2` struct with  upper left screen position (no scrollbar offset) of the visible space inside the current window |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_window_get_content_region_min`](../ui.lm2#L8607):**

```lm2
ui\nuklear\nk_window_get_content_region_min(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1754](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1754) · [nuklear.h:1773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)


<a id="method-capi_cf18c435182968e4"></a>
## `nk_window_get_content_region_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_window_get_content_region_size`](../ui.lm2#L8615):**

```lm2
ui\nuklear\nk_window_get_content_region_size(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1796) · [nuklear.h:1814](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1814)


<a id="method-capi_bdfa85cb93b0793e"></a>
## `nk_window_get_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `float`.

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

**Call shape [`nk_window_get_height`](../ui.lm2#L8476):**

```lm2
ui\nuklear\nk_window_get_height(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1693](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1693) · [nuklear.h:1710](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)


<a id="method-capi_c526e77ab4497639"></a>
## `nk_window_get_panel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `@struct_nk_panel`.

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

**Call shape [`nk_window_get_panel`](../ui.lm2#L8546):**

```lm2
ui\nuklear\nk_window_get_panel(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1712](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1712) · [nuklear.h:1731](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1731) · [node_editor.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L196)


<a id="method-capi_7b960735a66dcc12"></a>
## `nk_window_get_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_window_get_position`](../ui.lm2#L8622):**

```lm2
ui\nuklear\nk_window_get_position(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1637](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1637) · [nuklear.h:1654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1654)


<a id="method-capi_bca3f8c9d8469224"></a>
## `nk_window_get_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `offset_x` | `@nk_uint` | [in] \| A pointer to the x offset output (or NULL to ignore) |
| `offset_y` | `@nk_uint` | [in] \| A pointer to the y offset output (or NULL to ignore) |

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

**Call shape [`nk_window_get_scroll`](../ui.lm2#L2269):**

```lm2
ui\nuklear\nk_window_get_scroll(input_ctx input_offset_x input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1835) · [nuklear.h:1851](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1851)


<a id="method-capi_101be88a5c4fdcf0"></a>
## `nk_window_get_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `struct_nk_vec2`.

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

**Call shape [`nk_window_get_size`](../ui.lm2#L8630):**

```lm2
ui\nuklear\nk_window_get_size(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1656](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1656) · [nuklear.h:1673](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1673)


<a id="method-capi_7bec1053f7d2c881"></a>
## `nk_window_get_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `float`.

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

**Call shape [`nk_window_get_width`](../ui.lm2#L8483):**

```lm2
ui\nuklear\nk_window_get_width(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1675](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1675) · [nuklear.h:1691](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)


<a id="method-capi_22bbcc1e9c6fa228"></a>
## `nk_window_has_focus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_window_has_focus`](../ui.lm2#L8506):**

```lm2
ui\nuklear\nk_window_has_focus(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1853](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1853) · [nuklear.h:1869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)


<a id="method-capi_14f0c6c51a7d24c8"></a>
## `nk_window_is_active`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of window you want to check if it is active |

**LMX result type:** `nk_bool`.

```c
NK_API nk_bool nk_window_is_active ( const struct nk_context * ctx , const char * name )
```

# # nk_window_is_active Same as nk_window_has_focus for some reason ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Result:** `true(1)` if current window is active or `false(0)` window not found or not active

**Call shape [`nk_window_is_active`](../ui.lm2#L2123):**

```lm2
ui\nuklear\nk_window_is_active(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1941) · [nuklear.h:1955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)


<a id="method-capi_c15626a7b4bdf484"></a>
## `nk_window_is_any_hovered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_window_is_any_hovered`](../ui.lm2#L8515):**

```lm2
ui\nuklear\nk_window_is_any_hovered(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1957) · [nuklear.h:1970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)


<a id="method-capi_76a3eaa3ba1ebda7"></a>
## `nk_window_is_closed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of window you want to check if it is closed |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_window_is_closed`](../ui.lm2#L2134):**

```lm2
ui\nuklear\nk_window_is_closed(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1907) · [nuklear.h:1922](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922) · [node_editor.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L341)


<a id="method-capi_46cda6dda97548c5"></a>
## `nk_window_is_collapsed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of window you want to check if it is collapsed |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_window_is_collapsed`](../ui.lm2#L2145):**

```lm2
ui\nuklear\nk_window_is_collapsed(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1889) · [nuklear.h:1905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)


<a id="method-capi_a5c0017a31a4ea13"></a>
## `nk_window_is_hidden`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of window you want to check if it is hidden |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_window_is_hidden`](../ui.lm2#L2156):**

```lm2
ui\nuklear\nk_window_is_hidden(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1924) · [nuklear.h:1939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)


<a id="method-capi_d1653c6c04ea3c32"></a>
## `nk_window_is_hovered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |

**LMX result type:** `nk_bool`.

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

**Call shape [`nk_window_is_hovered`](../ui.lm2#L8522):**

```lm2
ui\nuklear\nk_window_is_hovered(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1871) · [nuklear.h:1887](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)


<a id="method-capi_a3e72a3af5d11adc"></a>
## `nk_window_set_bounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to modify both position and size |
| `bounds` | `struct_nk_rect` | [in] \| Must point to a `nk_rect` struct with the new position and size |

```c
NK_API void nk_window_set_bounds ( struct nk_context * ctx , const char * name , struct nk_rect bounds )
```

# # nk_window_set_bounds Updates position and size of window with passed in name ```c void nk_window_set_bounds(struct nk_context*, const char *name, struct nk_rect bounds); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_set_bounds`](../ui.lm2#L4906):**

```lm2
ui\nuklear\nk_window_set_bounds(input_ctx input_name input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:1990](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1990) · [nuklear.h:2004](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2004)


<a id="method-capi_8ffda1c85d951b9d"></a>
## `nk_window_set_focus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to set focus on |

```c
NK_API void nk_window_set_focus ( struct nk_context * ctx , const char * name )
```

# # nk_window_set_focus Sets the window with given name as active ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_set_focus`](../ui.lm2#L3440):**

```lm2
ui\nuklear\nk_window_set_focus(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2038) · [nuklear.h:2051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)


<a id="method-capi_ea9cbae9607ba08c"></a>
## `nk_window_set_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to modify both position |
| `pos` | `struct_nk_vec2` | [in] \| Must point to a `nk_vec2` struct with the new position |

```c
NK_API void nk_window_set_position ( struct nk_context * ctx , const char * name , struct nk_vec2 pos )
```

# # nk_window_set_position Updates position of window with passed name ```c void nk_window_set_position(struct nk_context*, const char *name, struct nk_vec2 pos); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_set_position`](../ui.lm2#L4992):**

```lm2
ui\nuklear\nk_window_set_position(input_ctx input_name input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2006](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2006) · [nuklear.h:2020](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2020)


<a id="method-capi_493d51c4b21bc0a8"></a>
## `nk_window_set_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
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

**Call shape [`nk_window_set_scroll`](../ui.lm2#L6249):**

```lm2
ui\nuklear\nk_window_set_scroll(input_ctx input_offset_x input_offset_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2053) · [nuklear.h:2069](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2069)


<a id="method-capi_01ccb98dda8c1abc"></a>
## `nk_window_set_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to modify both window size |
| `size` | `struct_nk_vec2` | [in] \| Must point to a `nk_vec2` struct with new window size |

```c
NK_API void nk_window_set_size ( struct nk_context * ctx , const char * name , struct nk_vec2 size )
```

# # nk_window_set_size Updates size of window with passed in name ```c void nk_window_set_size(struct nk_context*, const char *name, struct nk_vec2); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_set_size`](../ui.lm2#L5006):**

```lm2
ui\nuklear\nk_window_set_size(input_ctx input_name input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2022) · [nuklear.h:2036](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2036)


<a id="method-capi_025f17053cb97ace"></a>
## `nk_window_show`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to either collapse or maximize |
| `state` | `enum_nk_show_states` | [in] \| state with either visible or hidden to modify the window with |

```c
NK_API void nk_window_show ( struct nk_context * ctx , const char * name , enum nk_show_states state )
```

# # nk_window_show updates visibility state of a window with given name ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_show`](../ui.lm2#L3624):**

```lm2
ui\nuklear\nk_window_show(input_ctx input_name input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2119) · [nuklear.h:2132](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)


<a id="method-capi_5d38556863a2f341"></a>
## `nk_window_show_if`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_nk_context` | [in] \| Must point to an previously initialized `nk_context` struct |
| `name` | `const_char_ptr` | [in] \| Identifier of the window to either hide or show |
| `state` | `enum_nk_show_states` | [in] \| state with either visible or hidden to modify the window with |
| `cond` | `int` | [in] \| condition that has to be met to actually commit the visibility state change |

```c
NK_API void nk_window_show_if ( struct nk_context * ctx , const char * name , enum nk_show_states state , int cond )
```

# # nk_window_show_if Updates visibility state of a window with given name if a given condition is met ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

Parameter   | Description
------------|-----------------------------------------------------------

**Native result:** `void`.

**Call shape [`nk_window_show_if`](../ui.lm2#L3641):**

```lm2
ui\nuklear\nk_window_show_if(input_ctx input_name input_state input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nuklear.h:2134](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2134) · [nuklear.h:2149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)
