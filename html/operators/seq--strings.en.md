# String sequences

String sequences — the Apache APR, klib, netCDF, SDL 3 and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2101) | Containers, hash tables, strings, sorting and numerical utilities. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4910) | Typed containers, strings, views and regular expressions. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L12) | Arrays, tables and hash tables associated with APR memory pools. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4269) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4103) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-strings"></a>
## String sequences

A string view describes a range without copying, while a mutable string owns its buffer. Search and splitting preserve that distinction; cregex separately compiles and applies a pattern.

### String views without copying

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | String views, a searched string/substring and separator. A view refers to source bytes, which must remain valid while it is used. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Slice position/length. U8pos/u8len counts UTF-8 code points, while ordinary view positions select byte ranges; p1/p2 supplies boundaries. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L5528)

  csview is a non-zero-terminated string view.

  **Call shape [`csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L5528):**

  ```lm2
  seq\stc\csview_advance(input_it input_u8pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L23) · [csview.h:36](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d73ba06d5a316230).

- [`seq\csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L5113)

  utf8 iterator

  **Call shape [`csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L5113):**

  ```lm2
  seq\stc\csview_begin(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L108) · [csview.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3d136fae3eabdd3e).

- [`seq\csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6311)

  **Call shape [`csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6311):**

  ```lm2
  seq\stc\csview_clear(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:48](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_01bb36a15bdac590).

- [`seq\csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L5156)

  ---- Container helper functions ----

  **Call shape [`csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L5156):**

  ```lm2
  seq\stc\csview_cmp(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L141) · [csview.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4b3d9d7666f1931d).

- [`seq\csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L5454)

  **Call shape [`csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L5454):**

  ```lm2
  seq\stc\csview_contains(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d3f2372a5a2fcf13).

- [`seq\csview_end`](../../docs/core_catalog/bindings/seq.lm2#L5118)

  **Call shape [`csview_end`](../../docs/core_catalog/bindings/seq.lm2#L5118):**

  ```lm2
  seq\stc\csview_end(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:114](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5d64417bf3d54354).

- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L5460)

  **Call shape [`csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L5460):**

  ```lm2
  seq\stc\csview_ends_with(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:77](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ff9bba2b0e0578f8).

- [`seq\csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L5138)

  **Call shape [`csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L5138):**

  ```lm2
  seq\stc\csview_eq(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_15ed5985ac226be1).

- [`seq\csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L5466)

  **Call shape [`csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L5466):**

  ```lm2
  seq\stc\csview_equals(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:55](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_04ddced93b6bd8e3).

- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L4949)

  **Call shape [`csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L4949):**

  ```lm2
  seq\stc\csview_equals_sv(input_sv1 input_sv2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:52](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_24e075150bf3ea2e).

- [`seq\csview_find`](../../docs/core_catalog/bindings/seq.lm2#L5501)

  **Call shape [`csview_find`](../../docs/core_catalog/bindings/seq.lm2#L5501):**

  ```lm2
  seq\stc\csview_find(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:66](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_20db4cab7d6d259c).

- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L4967)

  **Call shape [`csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L4967):**

  ```lm2
  seq\stc\csview_find_sv(input_sv input_search)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:61](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1e7e1084a18d279c).

- [`seq\csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5072)

  **Call shape [`csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5072):**

  ```lm2
  seq\stc\csview_from(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5d176f98dd5ad980).

- [`seq\csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L5162)

  **Call shape [`csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L5162):**

  ```lm2
  seq\stc\csview_icmp(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fa601d4c0760af48).

- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L5472)

  **Call shape [`csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L5472):**

  ```lm2
  seq\stc\csview_iends_with(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:171](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cc02524c840fca3a).

- [`seq\csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L5144)

  **Call shape [`csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L5144):**

  ```lm2
  seq\stc\csview_ieq(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:160](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d9b68960329e4183).

- [`seq\csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L5478)

  **Call shape [`csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L5478):**

  ```lm2
  seq\stc\csview_iequals(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0c8577a3577edfec).

- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L4956)

  ---- case insensitive ----

  **Call shape [`csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L4956):**

  ```lm2
  seq\stc\csview_iequals_sv(input_sv1 input_sv2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:152](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L152) · [csview.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3f771b71a4b7c883).

- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L4976)

  **Call shape [`csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L4976):**

  ```lm2
  seq\stc\csview_is_empty(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:50](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b4c9b43d9ca46063).

- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L5484)

  **Call shape [`csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L5484):**

  ```lm2
  seq\stc\csview_istarts_with(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:166](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_657acf5241be31c7).

- [`seq\csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6320)

  **Call shape [`csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6320):**

  ```lm2
  seq\stc\csview_next(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:117](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b872d8deb60c3d3c).

- [`seq\csview_size`](../../docs/core_catalog/bindings/seq.lm2#L4990)

  **Call shape [`csview_size`](../../docs/core_catalog/bindings/seq.lm2#L4990):**

  ```lm2
  seq\stc\csview_size(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:49](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b94c8d68fe07fb64).

- [`seq\csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L5403)

  **Call shape [`csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L5403):**

  ```lm2
  seq\stc\csview_slice(input_sv input_p1 input_p2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_387e1b17e88b626b).

- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L5490)

  **Call shape [`csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L5490):**

  ```lm2
  seq\stc\csview_starts_with(input_sv input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:72](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_275877dc7eb8208f).

- [`seq\csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L5416)

  **Call shape [`csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L5416):**

  ```lm2
  seq\stc\csview_subview(input_sv input_pos input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_752c9c7fd337df97).

- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L5429)

  **Call shape [`csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L5429):**

  ```lm2
  seq\stc\csview_subview_pro(input_sv input_pos input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:37](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_583fb1001eb866f5).

- [`seq\csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L5367)

  **Call shape [`csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L5367):**

  ```lm2
  seq\stc\csview_tail(input_sv input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aa7872e77a77c67f).

- [`seq\csview_token`](../../docs/core_catalog/bindings/seq.lm2#L5515)

  **Call shape [`csview_token`](../../docs/core_catalog/bindings/seq.lm2#L5515):**

  ```lm2
  seq\stc\csview_token(input_sv input_sep input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5fce2c51790b68de).

- [`seq\csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L4928)

  **Call shape [`csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L4928):**

  ```lm2
  seq\stc\csview_trim(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aec28bc82f1ddabd).

- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L4933)

  **Call shape [`csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L4933):**

  ```lm2
  seq\stc\csview_trim_end(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_213874c493ba56e7).

- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L4938)

  **Call shape [`csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L4938):**

  ```lm2
  seq\stc\csview_trim_start(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:96](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c326b2858b44109e).

- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L5389)

  **Call shape [`csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L5389):**

  ```lm2
  seq\stc\csview_u8_at(input_sv input_u8pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0e643c6b67ea4204).

- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5590)

  utf8

  **Call shape [`csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5590):**

  ```lm2
  seq\stc\csview_u8_from(input_str input_u8pos input_u8len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L123) · [csview.h:124](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_745660c36cb4cebd).

- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L4995)

  **Call shape [`csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L4995):**

  ```lm2
  seq\stc\csview_u8_size(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:127](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4a7b1db97cc467fa).

- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L5442)

  **Call shape [`csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L5442):**

  ```lm2
  seq\stc\csview_u8_subview(input_sv input_u8pos input_u8len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:39](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_653e4eea2dc7f258).

- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L5378)

  **Call shape [`csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L5378):**

  ```lm2
  seq\stc\csview_u8_tail(input_sv input_u8len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0b3dbbcd329b9350).

- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L4981)

  **Call shape [`csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L4981):**

  ```lm2
  seq\stc\csview_u8_valid(input_sv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:130](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1cafc644f0651393).

- [`seq\csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5575)

  **Call shape [`csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5575):**

  ```lm2
  seq\stc\csview_with_n(input_str input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [csview.h:45](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3e2d0ff770cd8847).

- [`seq\zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L5940)

  **Call shape [`zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L5940):**

  ```lm2
  seq\stc\zsview_advance(input_it input_u8pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:132](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aa707f0518b2dce5).

- [`seq\zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L5173)

  utf8 iterator

  **Call shape [`zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L5173):**

  ```lm2
  seq\stc\zsview_begin(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:116](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L116) · [zsview.h:118](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4bc26f6ed19700b1).

- [`seq\zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6329)

  **Call shape [`zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6329):**

  ```lm2
  seq\stc\zsview_clear(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ae80b219be7f75b2).

- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L5216)

  **Call shape [`zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L5216):**

  ```lm2
  seq\stc\zsview_cmp(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:144](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_313a8960ccc33efe).

- [`seq\zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L5891)

  **Call shape [`zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L5891):**

  ```lm2
  seq\stc\zsview_contains(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:56](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ddef91d1870be468).

- [`seq\zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L5178)

  **Call shape [`zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L5178):**

  ```lm2
  seq\stc\zsview_end(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:122](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_189a69e58ea3202f).

- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L5897)

  **Call shape [`zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L5897):**

  ```lm2
  seq\stc\zsview_ends_with(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:64](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a31a14c088f2437a).

- [`seq\zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L5199)

  **Call shape [`zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L5199):**

  ```lm2
  seq\stc\zsview_eq(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_de69d05c1d0a0a8b).

- [`seq\zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L5903)

  **Call shape [`zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L5903):**

  ```lm2
  seq\stc\zsview_equals(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:46](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1e8b8d2dc389e58d).

- [`seq\zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L5880)

  **Call shape [`zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L5880):**

  ```lm2
  seq\stc\zsview_find(input_zs input_search)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:51](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4c22d142ffd86b50).

- [`seq\zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5082)

  zsview is a zero-terminated string view.

  **Call shape [`zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5082):**

  ```lm2
  seq\stc\zsview_from(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:24](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L24) · [zsview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3cc4a3f619bb1c22).

- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L5807)

  **Call shape [`zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L5807):**

  ```lm2
  seq\stc\zsview_from_pos(input_zs input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0997938dae921cc8).

- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L5222)

  **Call shape [`zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L5222):**

  ```lm2
  seq\stc\zsview_icmp(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:150](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_7dd94195be578dd7).

- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L5909)

  **Call shape [`zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L5909):**

  ```lm2
  seq\stc\zsview_iends_with(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a18c1cc8219d39cc).

- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L5205)

  **Call shape [`zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L5205):**

  ```lm2
  seq\stc\zsview_ieq(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_42b2fbbd775bb905).

- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L5916)

  ---- case insensitive ----

  **Call shape [`zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L5916):**

  ```lm2
  seq\stc\zsview_iequals(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L156) · [zsview.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a1cafb48086e35fb).

- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5309)

  **Call shape [`zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5309):**

  ```lm2
  seq\stc\zsview_is_empty(input_zs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_185bf56015495ce5).

- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L5922)

  **Call shape [`zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L5922):**

  ```lm2
  seq\stc\zsview_istarts_with(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5e0d76d4cd08a870).

- [`seq\zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L6338)

  **Call shape [`zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L6338):**

  ```lm2
  seq\stc\zsview_next(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_655c188e57b823e5).

- [`seq\zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L5332)

  **Call shape [`zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L5332):**

  ```lm2
  seq\stc\zsview_size(input_zs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8db705bcad6c6b45).

- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L5928)

  **Call shape [`zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L5928):**

  ```lm2
  seq\stc\zsview_starts_with(input_zs input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:59](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_abef0db42d236df5).

- [`seq\zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L5855)

  **Call shape [`zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L5855):**

  ```lm2
  seq\stc\zsview_subview(input_zs input_pos input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:74](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a5fa3b3065e55844).

- [`seq\zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L5323)

  **Call shape [`zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L5323):**

  ```lm2
  seq\stc\zsview_sv(input_zs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f49e0e27f4ddd469).

- [`seq\zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L5796)

  **Call shape [`zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L5796):**

  ```lm2
  seq\stc\zsview_tail(input_zs input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:80](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0b8daca597e9fd9e).

- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L5841)

  **Call shape [`zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L5841):**

  ```lm2
  seq\stc\zsview_u8_at(input_zs input_u8pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d8b997bdefb1b10c).

- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L5830)

  utf8

  **Call shape [`zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L5830):**

  ```lm2
  seq\stc\zsview_u8_from_pos(input_zs input_u8pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:87](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L87) · [zsview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9a099be311f3148f).

- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5337)

  **Call shape [`zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5337):**

  ```lm2
  seq\stc\zsview_u8_size(input_zs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:110](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_bc5903e309f36dba).

- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L5868)

  **Call shape [`zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L5868):**

  ```lm2
  seq\stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:100](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c0b7cdca53591efd).

- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L5818)

  **Call shape [`zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L5818):**

  ```lm2
  seq\stc\zsview_u8_tail(input_zs input_u8len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8d2553e3a876bd47).

- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5314)

  **Call shape [`zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5314):**

  ```lm2
  seq\stc\zsview_u8_valid(input_zs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zsview.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_73054bf93fa29d78).

### Regular expressions

| Arguments | Meaning and use |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | A compiled regex, pattern/input, match array and replacement. Cflags/mflags/rflags separates compile, match and replacement options; transform processes a replacement fragment. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L5102)

  number of capture groups in a regex pattern, excluding the full match capture (0)

  **Call shape [`cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L5102):**

  ```lm2
  seq\stc\cregex_captures(input_re)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L108) · [cregex.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_db858b3d4647e394).

- [`seq\cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6153)

  **Call shape [`cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6153):**

  ```lm2
  seq\stc\cregex_compile(input_re input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3ec8f060c162d032).

- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6168)

  compile a regex from a pattern. return CREG_OK, or negative error code on failure.

  **Call shape [`cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6168):**

  ```lm2
  seq\stc\cregex_compile_pro(input_re input_pattern input_cflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex_prv.c:1271](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/priv/cregex_prv.c#L1271) · [cregex.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d90cde3232737fe3).

- [`seq\cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6302)

  destroy regex

  **Call shape [`cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6302):**

  ```lm2
  seq\stc\cregex_drop(input_re)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:162](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L162) · [cregex.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_2b33d15869e33f3d).

- [`seq\cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5063)

  **Call shape [`cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5063):**

  ```lm2
  seq\stc\cregex_from(input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:104](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fe2b003e6a69ce59).

- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L5741)

  **Call shape [`cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L5741):**

  ```lm2
  seq\stc\cregex_is_match(input_re input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a445887439b85bbc).

- [`seq\cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5634)

  construct and return a regex from a pattern. return CREG_OK, or negative error code on failure.

  **Call shape [`cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5634):**

  ```lm2
  seq\stc\cregex_make(input_pattern input_cflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:98](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L98) · [cregex.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3b5387cc6267165d).

- [`seq\cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L5705)

  **Call shape [`cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L5705):**

  ```lm2
  seq\stc\cregex_match(input_re input_input input_match)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:120](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_dd4c6120768043c4).

- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5621)

  match + compile RE pattern

  **Call shape [`cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5621):**

  ```lm2
  seq\stc\cregex_match_aio(input_pattern input_input input_match)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:138](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L138) · [cregex.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9a4e35cc19ed9451).

- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L5712)

  **Call shape [`cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L5712):**

  ```lm2
  seq\stc\cregex_match_next(input_re input_input input_match)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:134](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e29bd49cbf965bf6).

- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L5648)

  **Call shape [`cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L5648):**

  ```lm2
  seq\stc\cregex_match_next_sv(input_re input_input input_match)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c712bd4a776fdb20).

- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L5729)

  return CREG_OK, CREG_NOMATCH or CREG_MATCHERROR.

  **Call shape [`cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L5729):**

  ```lm2
  seq\stc\cregex_match_pro(input_re input_input input_match input_mflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:112](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L112) · [cregex.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_30b65a9b776c12cd).

- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L5655)

  **Call shape [`cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L5655):**

  ```lm2
  seq\stc\cregex_match_sv(input_re input_input input_match)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:115](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_6f699756a2a890e5).

- [`seq\cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L5691)

  replace const char* input with replace using regular expression pattern

  **Call shape [`cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L5691):**

  ```lm2
  seq\stc\cregex_replace(input_re input_input input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:146](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L146) · [cregex.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cfab0a381cc59115).

- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5054)

  **Call shape [`cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5054):**

  ```lm2
  seq\stc\cregex_replace_aio(input_pattern input_input input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_47e226c366e5bcec).

- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5563)

  replace + compile RE pattern, and extra arguments

  **Call shape [`cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5563):**

  ```lm2
  seq\stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L153) · [cregex.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8713da8435ae9b33).

- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L5676)

  replace csview input with replace using regular expression pattern

  **Call shape [`cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L5676):**

  ```lm2
  seq\stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cregex.h:142](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L142) · [cregex.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9bc40a34a2ded929).

<a id="example-capi_db858b3d4647e394"></a>
#### Call template: `seq\cregex_captures`

Count the explicit capturing groups in (a)(b).

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_base_stc_readonly_cregex_ffa9f507e9: re
        return: int
        run:
            return: seq\cregex_captures(re)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `re` | A cregex successfully compiled from the exact pattern (a)(b) with default flags. |

Conditions of this example:

- Check compilation success and retain the regex program through the query; release it with cregex_drop afterward.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/base_stc.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/base_stc.help.lm2#L59)

Test execution status: `NOT_RUN`.

### Mutable strings and joining

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `plist`, `props` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | A mutable string/source and length, join separator or format. Reading takes a stream/read function; offsets stores found positions. |

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L4520)

  Get a string property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a string property.

  **Call shape [`SDL_GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L4520):**

  ```lm2
  seq\sdl\GetStringProperty(input_props input_name input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_properties.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L407) · [SDL_properties.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3af3301dad4cf8e6).

- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L199)

  Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array. The string will be empty if all substrings are empty or null, or if there are no elements in the array. If sep is non-NUL, it will be inserted between elements as a separator.

  **Result:** A string containing all of the data in the array.

  **Call shape [`apr_array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L199):**

  ```lm2
  seq\apr\array_pstrcat(input_p input_arr input_sep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_tables.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L210) · [apr_tables.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f5b61bc87ddf3f13).

- [`seq\kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3427)

  **Call shape [`kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3427):**

  ```lm2
  seq\klib\kgetline(input_s input_fgets input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dbe88944f6deb6a0).

- [`seq\kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2815)

  **Call shape [`kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2815):**

  ```lm2
  seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0e467b574fbbaef6).

- [`seq\kputc`](../../docs/core_catalog/bindings/seq.lm2#L2988)

  **Call shape [`kputc`](../../docs/core_catalog/bindings/seq.lm2#L2988):**

  ```lm2
  seq\klib\kputc(input_c input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:154](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6de02f8cf9193cdb).

- [`seq\kputc_`](../../docs/core_catalog/bindings/seq.lm2#L2994)

  **Call shape [`kputc_`](../../docs/core_catalog/bindings/seq.lm2#L2994):**

  ```lm2
  seq\klib\kputc_(input_c input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_07c4cc335c91daa5).

- [`seq\kputl`](../../docs/core_catalog/bindings/seq.lm2#L2880)

  **Call shape [`kputl`](../../docs/core_catalog/bindings/seq.lm2#L2880):**

  ```lm2
  seq\klib\kputl(input_c input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:244](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f932c72937b07ab7).

- [`seq\kputs`](../../docs/core_catalog/bindings/seq.lm2#L2518)

  **Call shape [`kputs`](../../docs/core_catalog/bindings/seq.lm2#L2518):**

  ```lm2
  seq\klib\kputs(input_p input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:149](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1c72c7eb93234261).

- [`seq\kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2506)

  **Call shape [`kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2506):**

  ```lm2
  seq\klib\kputsn(input_p input_l input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:132](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e625cb1e50973be8).

- [`seq\kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2829)

  **Call shape [`kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2829):**

  ```lm2
  seq\klib\kputsn_(input_p input_l input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_974312389bc596d9).

- [`seq\kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3508)

  **Call shape [`kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3508):**

  ```lm2
  seq\klib\kputuw(input_c input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:223](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_efc48c116154e556).

- [`seq\kputw`](../../docs/core_catalog/bindings/seq.lm2#L3000)

  **Call shape [`kputw`](../../docs/core_catalog/bindings/seq.lm2#L3000):**

  ```lm2
  seq\klib\kputw(input_c input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:201](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_75c86f02252f7967).

- [`seq\ks_len`](../../docs/core_catalog/bindings/seq.lm2#L3793)

  **Call shape [`ks_len`](../../docs/core_catalog/bindings/seq.lm2#L3793):**

  ```lm2
  seq\klib\ks_len(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:115](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dc2863b7a3402dba).

- [`seq\ks_release`](../../docs/core_catalog/bindings/seq.lm2#L3779)

  Give ownership of the underlying buffer away to something else (making that something else responsible for freeing it), leaving the kstring_t empty and ready to be used again, or ready to go out of scope without needing free(str.s) to prevent a memory leak.

  **Call shape [`ks_release`](../../docs/core_catalog/bindings/seq.lm2#L3779):**

  ```lm2
  seq\klib\ks_release(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:120](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L120) · [kstring.h:124](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_36e1c3ab5cc97d26).

- [`seq\ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3439)

  **Call shape [`ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3439):**

  ```lm2
  seq\klib\ks_resize(input_s input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:96](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_98f45ffff194b0e9).

- [`seq\ks_str`](../../docs/core_catalog/bindings/seq.lm2#L3784)

  **Call shape [`ks_str`](../../docs/core_catalog/bindings/seq.lm2#L3784):**

  ```lm2
  seq\klib\ks_str(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:110](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_285eea2cfa0cb52b).

- [`seq\ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3413)

  Returns 's' split by delimiter, with *n being the number of components; NULL on failue.

  **Call shape [`ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3413):**

  ```lm2
  seq\klib\ksplit(input_s input_delimiter input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:266](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L266) · [kstring.h:270](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e23b2bd51ed296f3).

- [`seq\ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3496)

  s MUST BE a null terminated string; l = strlen(s)

  **Call shape [`ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3496):**

  ```lm2
  seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.c:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.c#L64) · [kstring.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4777eee2fcedbe54).

- [`seq\ksprintf`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e)

  **Call form `ksprintf`:** variadic arguments require a finite typed specialization

  Source: [kstring.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e).

- [`seq\kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2492)

  **Call shape [`kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2492):**

  ```lm2
  seq\klib\kstrnstr(input_str input_pat input_n input__prep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bbdca4b3de7d1f52).

- [`seq\kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2476)

  **Call shape [`kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2476):**

  ```lm2
  seq\klib\kstrstr(input_str input_pat input__prep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7bf61c60820554bc).

- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2462)

  kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL. For efficiency, it is actually recommended to set both to NULL in the subsequent calls if sep is not changed.

  **Call shape [`kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2462):**

  ```lm2
  seq\klib\kstrtok(input_str input_sep input_aux)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L79) · [kstring.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_9b363cdd80130acb).

- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3398)

  **Call shape [`kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3398):**

  ```lm2
  seq\klib\kvsprintf(input_s input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kstring.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d7ffd06d948c0176).

- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2186)

  LMX adapter, MIT. Private ISO C99 replacement for the POSIX strdup calls. Upstream source is included by the wrapper only after standard headers.

  **Call shape [`lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2186):**

  ```lm2
  seq\klib\lmx_klib_strdup(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [c99_strdup.h:1](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L1) · [c99_strdup.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L7)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a3a5a0cc000bbc49).

- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4209)

  use when value is simple string (char*)

  **Result:** >= 0 if succeed, < 0 if fail.

  **Call shape [`ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4209):**

  ```lm2
  seq\netcdf\ncproplistaddstring(input_plist input_key input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncproplist.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L192) · [ncproplist.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efb2ed75be6c2790).

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
