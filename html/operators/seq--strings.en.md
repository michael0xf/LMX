# String sequences

String sequences — the Apache APR, klib, netCDF, SDL 3 and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_klib.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2488) | Containers, hash tables, strings, sorting and numerical utilities. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stc.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5724) | Typed containers, strings, views and regular expressions. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L12) | Arrays, tables and hash tables associated with APR memory pools. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5003) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4817) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-strings"></a>
## String sequences

A string view describes a range without copying, while a mutable string owns its buffer. Search and splitting preserve that distinction; cregex separately compiles and applies a pattern.

### String views without copying

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | String views, a searched string/substring and separator. A view refers to source bytes, which must remain valid while it is used. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Slice position/length. U8pos/u8len counts UTF-8 code points, while ordinary view positions select byte ranges; p1/p2 supplies boundaries. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6407)

  csview is a non-zero-terminated string view.

  **Call shape [`csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6407):**

  ```lm2
  seq\stc\csview_advance(input_it input_u8pos)
  ```

  **Implementation in header:** [csview.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-183) · [LMX adapter: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399)

  Source: [csview.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-23) · [LMX adapter: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399) · [csview.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-36) · [LMX adapter: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d73ba06d5a316230).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:36 (stc: csview_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-36) · [LMX adapter: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399)

- [`seq\csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7031)

  utf8 iterator

  **Call shape [`csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7031):**

  ```lm2
  seq\stc\csview_begin(input_self)
  ```

  **Implementation in header:** [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

  Source: [csview.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-108) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025) · [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3d136fae3eabdd3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:109 (stc: csview_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

- [`seq\csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7191)

  **Call shape [`csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7191):**

  ```lm2
  seq\stc\csview_clear(input_self)
  ```

  **Implementation in header:** [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7187)

  Source: [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_01bb36a15bdac590).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:48 (stc: csview_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7187)

- [`seq\csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7057)

  ---- Container helper functions ----

  **Call shape [`csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7057):**

  ```lm2
  seq\stc\csview_cmp(input_x input_y)
  ```

  **Implementation in header:** [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

  Source: [csview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049) · [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4b3d9d7666f1931d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:143 (stc: csview_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

- [`seq\csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6257)

  **Call shape [`csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6257):**

  ```lm2
  seq\stc\csview_contains(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d3f2372a5a2fcf13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:69 (stc: csview_contains)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_end`](../../docs/core_catalog/bindings/seq.lm2#L7036)

  **Call shape [`csview_end`](../../docs/core_catalog/bindings/seq.lm2#L7036):**

  ```lm2
  seq\stc\csview_end(input_self)
  ```

  **Implementation in header:** [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

  Source: [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5d64417bf3d54354).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:114 (stc: csview_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6263)

  **Call shape [`csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6263):**

  ```lm2
  seq\stc\csview_ends_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ff9bba2b0e0578f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:77 (stc: csview_ends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7074)

  **Call shape [`csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7074):**

  ```lm2
  seq\stc\csview_eq(input_x input_y)
  ```

  **Implementation in header:** [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

  Source: [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_15ed5985ac226be1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:149 (stc: csview_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

- [`seq\csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6269)

  **Call shape [`csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6269):**

  ```lm2
  seq\stc\csview_equals(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_04ddced93b6bd8e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:55 (stc: csview_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5964)

  **Call shape [`csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5964):**

  ```lm2
  seq\stc\csview_equals_sv(input_sv1 input_sv2)
  ```

  **Implementation in header:** [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

  Source: [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_24e075150bf3ea2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:52 (stc: csview_equals_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

- [`seq\csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6246)

  **Call shape [`csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6246):**

  ```lm2
  seq\stc\csview_find(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6239)

  Source: [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_20db4cab7d6d259c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:66 (stc: csview_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6239)

- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5982)

  **Call shape [`csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5982):**

  ```lm2
  seq\stc\csview_find_sv(input_sv input_search)
  ```

  **Implementation in header:** [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5975)

  Source: [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1e7e1084a18d279c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:61 (stc: csview_find_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5975)

- [`seq\csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5794)

  **Call shape [`csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5794):**

  ```lm2
  seq\stc\csview_from(input_str)
  ```

  **Implementation in header:** [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5789)

  Source: [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5d176f98dd5ad980).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:43 (stc: csview_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5789)

- [`seq\csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7063)

  **Call shape [`csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7063):**

  ```lm2
  seq\stc\csview_icmp(input_x input_y)
  ```

  **Implementation in header:** [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

  Source: [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fa601d4c0760af48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:163 (stc: csview_icmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6275)

  **Call shape [`csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6275):**

  ```lm2
  seq\stc\csview_iends_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cc02524c840fca3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:171 (stc: csview_iends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7080)

  **Call shape [`csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7080):**

  ```lm2
  seq\stc\csview_ieq(input_x input_y)
  ```

  **Implementation in header:** [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

  Source: [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d9b68960329e4183).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:160 (stc: csview_ieq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

- [`seq\csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6281)

  **Call shape [`csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6281):**

  ```lm2
  seq\stc\csview_iequals(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0c8577a3577edfec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:157 (stc: csview_iequals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5971)

  ---- case insensitive ----

  **Call shape [`csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5971):**

  ```lm2
  seq\stc\csview_iequals_sv(input_sv1 input_sv2)
  ```

  **Implementation in header:** [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

  Source: [csview.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-152) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957) · [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3f771b71a4b7c883).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:154 (stc: csview_iequals_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L6005)

  **Call shape [`csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L6005):**

  ```lm2
  seq\stc\csview_is_empty(input_sv)
  ```

  **Implementation in header:** [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

  Source: [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b4c9b43d9ca46063).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:50 (stc: csview_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6287)

  **Call shape [`csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6287):**

  ```lm2
  seq\stc\csview_istarts_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_657acf5241be31c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:166 (stc: csview_istarts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_next`](../../docs/core_catalog/bindings/seq.lm2#L7200)

  **Call shape [`csview_next`](../../docs/core_catalog/bindings/seq.lm2#L7200):**

  ```lm2
  seq\stc\csview_next(input_it)
  ```

  **Implementation in header:** [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:7196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7196)

  Source: [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:7196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b872d8deb60c3d3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:117 (stc: csview_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:7196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7196)

- [`seq\csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5991)

  **Call shape [`csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5991):**

  ```lm2
  seq\stc\csview_size(input_sv)
  ```

  <a id="worked-capi_b94c8d68fe07fb64"></a>
  **LMX example · `csview_size`**

  Collect the inputs of `csview_size` in one method description.

  ```lm2
  ReadCsviewSize:
      seq\stc\csview: sv
      return: seq\stc\isize
      run:
          return: seq\stc\csview_size(sv)
  ```

  Calling `run` yields a `isize` value that another method of the same input type can receive.

  **Implementation in header:** [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

  Source: [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b94c8d68fe07fb64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:49 (stc: csview_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

- [`seq\csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6355)

  **Call shape [`csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6355):**

  ```lm2
  seq\stc\csview_slice(input_sv input_p1 input_p2)
  ```

  **Implementation in header:** [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6346)

  Source: [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6346)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_387e1b17e88b626b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:89 (stc: csview_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6346)

- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6293)

  **Call shape [`csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6293):**

  ```lm2
  seq\stc\csview_starts_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  Source: [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_275877dc7eb8208f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:72 (stc: csview_starts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

- [`seq\csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6368)

  **Call shape [`csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6368):**

  ```lm2
  seq\stc\csview_subview(input_sv input_pos input_len)
  ```

  **Implementation in header:** [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6359)

  Source: [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_752c9c7fd337df97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:82 (stc: csview_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6359)

- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6381)

  **Call shape [`csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6381):**

  ```lm2
  seq\stc\csview_subview_pro(input_sv input_pos input_n)
  ```

  **Implementation in header:** [csview.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-193) · [LMX adapter: seq.lm2:6372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6372)

  Source: [csview.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-37) · [LMX adapter: seq.lm2:6372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6372)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_583fb1001eb866f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:37 (stc: csview_subview_pro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-37) · [LMX adapter: seq.lm2:6372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6372)

- [`seq\csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6319)

  **Call shape [`csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6319):**

  ```lm2
  seq\stc\csview_tail(input_sv input_len)
  ```

  **Implementation in header:** [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6312)

  Source: [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6312)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aa7872e77a77c67f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:105 (stc: csview_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6312)

- [`seq\csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6307)

  **Call shape [`csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6307):**

  ```lm2
  seq\stc\csview_token(input_sv input_sep input_pos)
  ```

  **Implementation in header:** [csview.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-204) · [LMX adapter: seq.lm2:6298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6298)

  Source: [csview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:6298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5fce2c51790b68de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:38 (stc: csview_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:6298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6298)

- [`seq\csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5943)

  **Call shape [`csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5943):**

  ```lm2
  seq\stc\csview_trim(input_sv)
  ```

  **Implementation in header:** [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  Source: [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aec28bc82f1ddabd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:102 (stc: csview_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  <a id="scenario-more_data_stc_string_view"></a>
  **Extract a value through a string view**

  A csview stores a text address and length without copying. Trim surrounding spaces and select the value after the equals sign.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  StcStringView:
      return: int
      run:
          []char: input := "  color=blue  \0"
          seq\stc\csview: text := seq\csview_trim(seq\csview_from(@input[0]))
          seq\stc\isize: split := seq\csview_find(text, "=")
          Standard\assert(split = 5)
          seq\stc\csview: value := seq\csview_subview(text, split + 1, text\size - split - 1)
          Standard\assert(value\size = 4 && seq\csview_equals(value, "blue"))
          Standard\assert(Standard\strcmp(@input[0], "  color=blue  ") = 0)
          Standard\puts("color: blue")
          return: 0
  ```

  The original text is unchanged; the value view equals blue and spans four bytes. Each view remains valid while its source text is alive.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.lm3&lang=en&ref=main#line-1)

- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5948)

  **Call shape [`csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5948):**

  ```lm2
  seq\stc\csview_trim_end(input_sv)
  ```

  **Implementation in header:** [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  Source: [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_213874c493ba56e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:99 (stc: csview_trim_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5953)

  **Call shape [`csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5953):**

  ```lm2
  seq\stc\csview_trim_start(input_sv)
  ```

  **Implementation in header:** [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  Source: [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c326b2858b44109e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:96 (stc: csview_trim_start)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6341)

  **Call shape [`csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6341):**

  ```lm2
  seq\stc\csview_u8_at(input_sv input_u8pos)
  ```

  **Implementation in header:** [csview.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-231) · [LMX adapter: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6334)

  Source: [csview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0e643c6b67ea4204).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:41 (stc: csview_u8_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6334)

- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L6191)

  utf8

  **Call shape [`csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L6191):**

  ```lm2
  seq\stc\csview_u8_from(input_str input_u8pos input_u8len)
  ```

  **Implementation in header:** [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181)

  Source: [csview.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-123) · [LMX adapter: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181) · [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_745660c36cb4cebd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:124 (stc: csview_u8_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181)

- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5996)

  **Call shape [`csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5996):**

  ```lm2
  seq\stc\csview_u8_size(input_sv)
  ```

  **Implementation in header:** [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

  Source: [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4a7b1db97cc467fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:127 (stc: csview_u8_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6394)

  **Call shape [`csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6394):**

  ```lm2
  seq\stc\csview_u8_subview(input_sv input_u8pos input_u8len)
  ```

  **Implementation in header:** [csview.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-213) · [LMX adapter: seq.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6385)

  Source: [csview.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-39) · [LMX adapter: seq.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6385)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_653e4eea2dc7f258).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:39 (stc: csview_u8_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-39) · [LMX adapter: seq.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6385)

- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6330)

  **Call shape [`csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6330):**

  ```lm2
  seq\stc\csview_u8_tail(input_sv input_u8len)
  ```

  **Implementation in header:** [csview.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-223) · [LMX adapter: seq.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6323)

  Source: [csview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6323)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0b3dbbcd329b9350).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:40 (stc: csview_u8_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6323)

- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L6010)

  **Call shape [`csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L6010):**

  ```lm2
  seq\stc\csview_u8_valid(input_sv)
  ```

  **Implementation in header:** [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

  Source: [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1cafc644f0651393).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:130 (stc: csview_u8_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

- [`seq\csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L6160)

  **Call shape [`csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L6160):**

  ```lm2
  seq\stc\csview_with_n(input_str input_n)
  ```

  **Implementation in header:** [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6153)

  Source: [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3e2d0ff770cd8847).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:45 (stc: csview_with_n)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6153)

- [`seq\zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6905)

  **Call shape [`zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6905):**

  ```lm2
  seq\stc\zsview_advance(input_it input_u8pos)
  ```

  **Implementation in header:** [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6898)

  Source: [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aa707f0518b2dce5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:132 (stc: zsview_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6898)

- [`seq\zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7101)

  utf8 iterator

  **Call shape [`zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7101):**

  ```lm2
  seq\stc\zsview_begin(input_self)
  ```

  **Implementation in header:** [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

  Source: [zsview.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-116) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095) · [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4bc26f6ed19700b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:118 (stc: zsview_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

- [`seq\zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7229)

  **Call shape [`zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7229):**

  ```lm2
  seq\stc\zsview_clear(input_self)
  ```

  **Implementation in header:** [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:7225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7225)

  Source: [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:7225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ae80b219be7f75b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:40 (stc: zsview_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:7225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7225)

- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7117)

  **Call shape [`zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7117):**

  ```lm2
  seq\stc\zsview_cmp(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

  Source: [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_313a8960ccc33efe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:144 (stc: zsview_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

- [`seq\zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6772)

  **Call shape [`zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6772):**

  ```lm2
  seq\stc\zsview_contains(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ddef91d1870be468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:56 (stc: zsview_contains)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L7106)

  **Call shape [`zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L7106):**

  ```lm2
  seq\stc\zsview_end(input_self)
  ```

  **Implementation in header:** [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

  Source: [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_189a69e58ea3202f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:122 (stc: zsview_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6778)

  **Call shape [`zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6778):**

  ```lm2
  seq\stc\zsview_ends_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a31a14c088f2437a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:64 (stc: zsview_ends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7134)

  **Call shape [`zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7134):**

  ```lm2
  seq\stc\zsview_eq(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

  Source: [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_de69d05c1d0a0a8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:147 (stc: zsview_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

- [`seq\zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6784)

  **Call shape [`zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6784):**

  ```lm2
  seq\stc\zsview_equals(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1e8b8d2dc389e58d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:46 (stc: zsview_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6761)

  **Call shape [`zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6761):**

  ```lm2
  seq\stc\zsview_find(input_zs input_search)
  ```

  **Implementation in header:** [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6754)

  Source: [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4c22d142ffd86b50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:51 (stc: zsview_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6754)

- [`seq\zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5813)

  zsview is a zero-terminated string view.

  **Call shape [`zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5813):**

  ```lm2
  seq\stc\zsview_from(input_str)
  ```

  **Implementation in header:** [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807)

  Source: [zsview.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-24) · [LMX adapter: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807) · [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3cc4a3f619bb1c22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:38 (stc: zsview_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807)

- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6832)

  **Call shape [`zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6832):**

  ```lm2
  seq\stc\zsview_from_pos(input_zs input_pos)
  ```

  **Implementation in header:** [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6825)

  Source: [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0997938dae921cc8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:69 (stc: zsview_from_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6825)

- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7123)

  **Call shape [`zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7123):**

  ```lm2
  seq\stc\zsview_icmp(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

  Source: [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_7dd94195be578dd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:150 (stc: zsview_icmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6790)

  **Call shape [`zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6790):**

  ```lm2
  seq\stc\zsview_iends_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a18c1cc8219d39cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:164 (stc: zsview_iends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7140)

  **Call shape [`zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7140):**

  ```lm2
  seq\stc\zsview_ieq(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

  Source: [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_42b2fbbd775bb905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:153 (stc: zsview_ieq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6797)

  ---- case insensitive ----

  **Call shape [`zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6797):**

  ```lm2
  seq\stc\zsview_iequals(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-156) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765) · [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a1cafb48086e35fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:158 (stc: zsview_iequals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7358)

  **Call shape [`zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7358):**

  ```lm2
  seq\stc\zsview_is_empty(input_zs)
  ```

  **Implementation in header:** [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

  Source: [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_185bf56015495ce5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:44 (stc: zsview_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6803)

  **Call shape [`zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6803):**

  ```lm2
  seq\stc\zsview_istarts_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5e0d76d4cd08a870).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:161 (stc: zsview_istarts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7238)

  **Call shape [`zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7238):**

  ```lm2
  seq\stc\zsview_next(input_it)
  ```

  **Implementation in header:** [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7234)

  Source: [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_655c188e57b823e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:126 (stc: zsview_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7234)

- [`seq\zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7344)

  **Call shape [`zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7344):**

  ```lm2
  seq\stc\zsview_size(input_zs)
  ```

  **Implementation in header:** [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

  Source: [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8db705bcad6c6b45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:43 (stc: zsview_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6809)

  **Call shape [`zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6809):**

  ```lm2
  seq\stc\zsview_starts_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  Source: [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_abef0db42d236df5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:59 (stc: zsview_starts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

- [`seq\zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6880)

  **Call shape [`zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6880):**

  ```lm2
  seq\stc\zsview_subview(input_zs input_pos input_len)
  ```

  **Implementation in header:** [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6871)

  Source: [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6871)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a5fa3b3065e55844).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:74 (stc: zsview_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6871)

- [`seq\zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7335)

  **Call shape [`zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7335):**

  ```lm2
  seq\stc\zsview_sv(input_zs)
  ```

  **Implementation in header:** [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7330)

  Source: [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f49e0e27f4ddd469).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:41 (stc: zsview_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7330)

- [`seq\zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6821)

  **Call shape [`zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6821):**

  ```lm2
  seq\stc\zsview_tail(input_zs input_len)
  ```

  **Implementation in header:** [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6814)

  Source: [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6814)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0b8daca597e9fd9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:80 (stc: zsview_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6814)

- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6866)

  **Call shape [`zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6866):**

  ```lm2
  seq\stc\zsview_u8_at(input_zs input_u8pos)
  ```

  **Implementation in header:** [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

  Source: [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d8b997bdefb1b10c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:103 (stc: zsview_u8_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6855)

  utf8

  **Call shape [`zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6855):**

  ```lm2
  seq\stc\zsview_u8_from_pos(input_zs input_u8pos)
  ```

  **Implementation in header:** [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847)

  Source: [zsview.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-87) · [LMX adapter: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847) · [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9a099be311f3148f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:89 (stc: zsview_u8_from_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847)

- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7349)

  **Call shape [`zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7349):**

  ```lm2
  seq\stc\zsview_u8_size(input_zs)
  ```

  **Implementation in header:** [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

  Source: [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_bc5903e309f36dba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:110 (stc: zsview_u8_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6893)

  **Call shape [`zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6893):**

  ```lm2
  seq\stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
  ```

  **Implementation in header:** [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6884)

  Source: [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6884)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c0b7cdca53591efd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:100 (stc: zsview_u8_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6884)

- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6843)

  **Call shape [`zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6843):**

  ```lm2
  seq\stc\zsview_u8_tail(input_zs input_u8len)
  ```

  **Implementation in header:** [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6836)

  Source: [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6836)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8d2553e3a876bd47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:92 (stc: zsview_u8_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6836)

- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7363)

  **Call shape [`zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7363):**

  ```lm2
  seq\stc\zsview_u8_valid(input_zs)
  ```

  **Implementation in header:** [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

  Source: [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_73054bf93fa29d78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:113 (stc: zsview_u8_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

### Regular expressions

| Arguments | Meaning and use |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | A compiled regex, pattern/input, match array and replacement. Cflags/mflags/rflags separates compile, match and replacement options; transform processes a replacement fragment. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L7020)

  number of capture groups in a regex pattern, excluding the full match capture (0)

  **Call shape [`cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L7020):**

  ```lm2
  seq\stc\cregex_captures(input_re)
  ```

  **C implementation:** [cregex_prv.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1283)

  Source: [cregex.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-108) · [LMX adapter: seq.lm2:7014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7014) · [cregex.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-109) · [LMX adapter: seq.lm2:7014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7014)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_db858b3d4647e394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6734)

  **Call shape [`cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6734):**

  ```lm2
  seq\stc\cregex_compile(input_re input_pattern)
  ```

  **Implementation in header:** [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95) · [LMX adapter: seq.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6727)

  Source: [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95) · [LMX adapter: seq.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3ec8f060c162d032).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6749)

  compile a regex from a pattern. return CREG_OK, or negative error code on failure.

  **Call shape [`cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6749):**

  ```lm2
  seq\stc\cregex_compile_pro(input_re input_pattern input_cflags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------
  API functions

  </details>

  **C implementation:** [cregex_prv.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1276)

  Source: [cregex_prv.c:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1271) · [cregex.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-92) · [LMX adapter: seq.lm2:6739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6739)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d90cde3232737fe3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L7182)

  destroy regex

  **Call shape [`cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L7182):**

  ```lm2
  seq\stc\cregex_drop(input_re)
  ```

  **C implementation:** [cregex_prv.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1340)

  Source: [cregex.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-162) · [LMX adapter: seq.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7177) · [cregex.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-163) · [LMX adapter: seq.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7177)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_2b33d15869e33f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5785)

  **Call shape [`cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5785):**

  ```lm2
  seq\stc\cregex_from(input_pattern)
  ```

  **Implementation in header:** [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104) · [LMX adapter: seq.lm2:5780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5780)

  Source: [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104) · [LMX adapter: seq.lm2:5780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fe2b003e6a69ce59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6490)

  **Call shape [`cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6490):**

  ```lm2
  seq\stc\cregex_is_match(input_re input_input)
  ```

  <a id="worked-capi_a445887439b85bbc"></a>
  **LMX example · `cregex_is_match`**

  Record the answer from `cregex_is_match` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := seq\stc\cregex_is_match(re input)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123) · [LMX adapter: seq.lm2:6483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6483)

  Source: [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123) · [LMX adapter: seq.lm2:6483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a445887439b85bbc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L6148)

  construct and return a regex from a pattern. return CREG_OK, or negative error code on failure.

  **Call shape [`cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L6148):**

  ```lm2
  seq\stc\cregex_make(input_pattern input_cflags)
  ```

  **Implementation in header:** [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99) · [LMX adapter: seq.lm2:6140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6140)

  Source: [cregex.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-98) · [LMX adapter: seq.lm2:6140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6140) · [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99) · [LMX adapter: seq.lm2:6140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3b5387cc6267165d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6519)

  **Call shape [`cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6519):**

  ```lm2
  seq\stc\cregex_match(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120) · [LMX adapter: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

  Source: [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120) · [LMX adapter: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_dd4c6120768043c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L6113)

  match + compile RE pattern

  **Call shape [`cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L6113):**

  ```lm2
  seq\stc\cregex_match_aio(input_pattern input_input input_match)
  ```

  **C implementation:** [cregex_prv.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1298)

  Source: [cregex.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-138) · [LMX adapter: seq.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6103) · [cregex.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-139) · [LMX adapter: seq.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9a4e35cc19ed9451).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6527)

  **Call shape [`cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6527):**

  ```lm2
  seq\stc\cregex_match_next(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134) · [LMX adapter: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

  Source: [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134) · [LMX adapter: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e29bd49cbf965bf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6581)

  **Call shape [`cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6581):**

  ```lm2
  seq\stc\cregex_match_next_sv(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126) · [LMX adapter: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

  Source: [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126) · [LMX adapter: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c712bd4a776fdb20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6544)

  return CREG_OK, CREG_NOMATCH or CREG_MATCHERROR.

  **Call shape [`cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6544):**

  ```lm2
  seq\stc\cregex_match_pro(input_re input_input input_match input_mflags)
  ```

  **C implementation:** [cregex_prv.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1288)

  Source: [cregex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-112) · [LMX adapter: seq.lm2:6532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6532) · [cregex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-113) · [LMX adapter: seq.lm2:6532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_30b65a9b776c12cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6588)

  **Call shape [`cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6588):**

  ```lm2
  seq\stc\cregex_match_sv(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115) · [LMX adapter: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

  Source: [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115) · [LMX adapter: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_6f699756a2a890e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6505)

  replace const char* input with replace using regular expression pattern

  **Call shape [`cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6505):**

  ```lm2
  seq\stc\cregex_replace(input_re input_input input_replace)
  ```

  **Implementation in header:** [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495)

  Source: [cregex.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-146) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495) · [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cfab0a381cc59115).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5776)

  **Call shape [`cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5776):**

  ```lm2
  seq\stc\cregex_replace_aio(input_pattern input_input input_replace)
  ```

  **Implementation in header:** [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157) · [LMX adapter: seq.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5767)

  Source: [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157) · [LMX adapter: seq.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5767)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_47e226c366e5bcec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L6135)

  replace + compile RE pattern, and extra arguments

  **Call shape [`cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L6135):**

  ```lm2
  seq\stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
  ```

  **C implementation:** [cregex_prv.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1329)

  Source: [cregex.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-153) · [LMX adapter: seq.lm2:6118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6118) · [cregex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-154) · [LMX adapter: seq.lm2:6118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8713da8435ae9b33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6566)

  replace csview input with replace using regular expression pattern

  **Call shape [`cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6566):**

  ```lm2
  seq\stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
  ```

  **C implementation:** [cregex_prv.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1307)

  Source: [cregex.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-142) · [LMX adapter: seq.lm2:6549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6549) · [cregex.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-143) · [LMX adapter: seq.lm2:6549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6549)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9bc40a34a2ded929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

<a id="example-capi_db858b3d4647e394"></a>
#### LMX example · `cregex_captures`

Compile the regular expression `(a)(b)`. Each group captures a part of the match. Reserve a slot for the entire match as well.

```lm2
MatchSlots:
    const: @seq\stc\cregex: expression
    return: int
    run:
        int: captures := seq\stc\cregex_captures(expression)
        return: captures + 1
```

Two groups plus the entire match require three slots.

[`cregex_captures`](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_db858b3d4647e394) · [Reference inputs](../../docs/core_catalog/bindings/base_stc.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/base_stc.help.lm2#L60)

**Practical examples**

- [Extract a value through a string view](../../docs/core_catalog/bindings/help/base_stc.md#scenario-more_data_stc_string_view)

### Mutable strings and joining

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `plist`, `props` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | A mutable string/source and length, join separator or format. Reading takes a stream/read function; offsets stores found positions. |

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5209)

  Get a string property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a string property.

  **Call shape [`SDL_GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5209):**

  ```lm2
  seq\sdl\GetStringProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, although
  the data returned is not protected and could potentially be
  freed if you call SDL_SetStringProperty() or
  SDL_ClearProperty() on these properties from another thread.
  If you need to avoid this, use SDL_LockProperties() and
  SDL_UnlockProperties().

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPropertyType
  sa: SDL_HasProperty
  sa: SDL_SetStringProperty

  </details>

  **C implementation:** [SDL_properties.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=en#line-542)

  Source: [SDL_properties.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-407) · [LMX adapter: seq.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5198) · [SDL_properties.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-429) · [LMX adapter: seq.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3af3301dad4cf8e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStringProperty](https://wiki.libsdl.org/SDL3/SDL_GetStringProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L306)

  Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array. The string will be empty if all substrings are empty or null, or if there are no elements in the array. If sep is non-NUL, it will be inserted between elements as a separator.

  **Result:** A string containing all of the data in the array.

  **Call shape [`apr_array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L306):**

  ```lm2
  seq\apr\array_pstrcat(input_p input_arr input_sep)
  ```

  **C implementation:** [apr_tables.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-229)

  Source: [apr_tables.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-210) · [LMX adapter: seq.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-293) · [apr_tables.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-221) · [LMX adapter: seq.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-293)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f5b61bc87ddf3f13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\kgetline`](../../docs/core_catalog/bindings/seq.lm2#L4024)

  **Call shape [`kgetline`](../../docs/core_catalog/bindings/seq.lm2#L4024):**

  ```lm2
  seq\klib\kgetline(input_s input_fgets input_fp)
  ```

  **C implementation:** [kstring.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-109)

  Source: [kstring.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-90) · [LMX adapter: seq.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dbe88944f6deb6a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:90 (klib: kgetline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-90) · [LMX adapter: seq.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4015)

- [`seq\kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L3174)

  **Call shape [`kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L3174):**

  ```lm2
  seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
  ```

  **C implementation:** [kstring.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-176)

  Source: [kstring.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-77) · [LMX adapter: seq.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0e467b574fbbaef6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:77 (klib: kmemmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-77) · [LMX adapter: seq.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3161)

- [`seq\kputc`](../../docs/core_catalog/bindings/seq.lm2#L3360)

  **Call shape [`kputc`](../../docs/core_catalog/bindings/seq.lm2#L3360):**

  ```lm2
  seq\klib\kputc(input_c input_s)
  ```

  **C implementation:** [knhx.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-110)

  **Implementation in header:** [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

  Source: [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6de02f8cf9193cdb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:154 (klib: kputc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

- [`seq\kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3366)

  **Call shape [`kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3366):**

  ```lm2
  seq\klib\kputc_(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

  Source: [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_07c4cc335c91daa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:170 (klib: kputc_)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

- [`seq\kputl`](../../docs/core_catalog/bindings/seq.lm2#L3427)

  **Call shape [`kputl`](../../docs/core_catalog/bindings/seq.lm2#L3427):**

  ```lm2
  seq\klib\kputl(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3420)

  Source: [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f932c72937b07ab7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:244 (klib: kputl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3420)

- [`seq\kputs`](../../docs/core_catalog/bindings/seq.lm2#L3112)

  **Call shape [`kputs`](../../docs/core_catalog/bindings/seq.lm2#L3112):**

  ```lm2
  seq\klib\kputs(input_p input_s)
  ```

  **Implementation in header:** [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3105)

  Source: [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1c72c7eb93234261).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:149 (klib: kputs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3105)

  <a id="scenario-more_data_klib_string"></a>
  **Build a string with a number and transfer its buffer**

  A kstring grows its buffer as text is appended. Build a sensor name and number, then detach the finished buffer from the string structure.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  KlibString:
      return: int
      run:
          seq\klib\kstring_t: text
          text\l := 0
          text\m := 0
          text\s := 0
          Standard\assert(seq\kputs("sensor-", @text) >= 0)
          Standard\assert(seq\kputw(42, @text) >= 0)
          Standard\assert(seq\ks_len(@text) = 9 && Standard\strcmp(seq\ks_str(@text), "sensor-42") = 0)
          @char: owned := seq\ks_release(@text)
          Standard\assert(owned != 0 && text\s = 0 && text\l = 0)
          Standard\puts(owned)
          Standard\free(owned)
          return: 0
  ```

  Verify sensor-42 and length 9. After ks_release the structure is empty and the caller releases the detached buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.lm3&lang=en&ref=main#line-1)

- [`seq\kputsn`](../../docs/core_catalog/bindings/seq.lm2#L3062)

  **Call shape [`kputsn`](../../docs/core_catalog/bindings/seq.lm2#L3062):**

  ```lm2
  seq\klib\kputsn(input_p input_l input_s)
  ```

  **C implementation — source variants:** [knhx.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-98) · [kurl.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-469)

  **Implementation in header:** [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:3053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3053)

  Source: [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:3053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e625cb1e50973be8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:132 (klib: kputsn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:3053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3053)

- [`seq\kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L3188)

  **Call shape [`kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L3188):**

  ```lm2
  seq\klib\kputsn_(input_p input_l input_s)
  ```

  **Implementation in header:** [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3179)

  Source: [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_974312389bc596d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:185 (klib: kputsn_)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3179)

- [`seq\kputuw`](../../docs/core_catalog/bindings/seq.lm2#L4128)

  **Call shape [`kputuw`](../../docs/core_catalog/bindings/seq.lm2#L4128):**

  ```lm2
  seq\klib\kputuw(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4121)

  Source: [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_efc48c116154e556).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:223 (klib: kputuw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4121)

- [`seq\kputw`](../../docs/core_catalog/bindings/seq.lm2#L3372)

  **Call shape [`kputw`](../../docs/core_catalog/bindings/seq.lm2#L3372):**

  ```lm2
  seq\klib\kputw(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

  Source: [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_75c86f02252f7967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:201 (klib: kputw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

- [`seq\ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4488)

  **Call shape [`ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4488):**

  ```lm2
  seq\klib\ks_len(input_s)
  ```

  **Implementation in header:** [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4483)

  Source: [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dc2863b7a3402dba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:115 (klib: ks_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4483)

- [`seq\ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4474)

  Give ownership of the underlying buffer away to something else (making that something else responsible for freeing it), leaving the kstring_t empty and ready to be used again, or ready to go out of scope without needing free(str.s) to prevent a memory leak.

  **Call shape [`ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4474):**

  ```lm2
  seq\klib\ks_release(input_s)
  ```

  **Implementation in header:** [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

  Source: [kstring.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-120) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466) · [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_36e1c3ab5cc97d26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:124 (klib: ks_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

- [`seq\ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L4036)

  **Call shape [`ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L4036):**

  ```lm2
  seq\klib\ks_resize(input_s input_size)
  ```

  <a id="worked-capi_98f45ffff194b0e9"></a>
  **LMX example · `ks_resize`**

  Compare the result of `ks_resize` with a reference value `expected` of the same type.

  ```lm2
  int: observed := seq\klib\ks_resize(s size)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:4029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4029)

  Source: [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:4029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4029)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_98f45ffff194b0e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:96 (klib: ks_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:4029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4029)

- [`seq\ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4479)

  **Call shape [`ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4479):**

  ```lm2
  seq\klib\ks_str(input_s)
  ```

  **Implementation in header:** [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

  Source: [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_285eea2cfa0cb52b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:110 (klib: ks_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

- [`seq\ksplit`](../../docs/core_catalog/bindings/seq.lm2#L4010)

  Returns 's' split by delimiter, with *n being the number of components; NULL on failue.

  **Call shape [`ksplit`](../../docs/core_catalog/bindings/seq.lm2#L4010):**

  ```lm2
  seq\klib\ksplit(input_s input_delimiter input_n)
  ```

  **Implementation in header:** [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000)

  Source: [kstring.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-266) · [LMX adapter: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000) · [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e23b2bd51ed296f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:270 (klib: ksplit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000)

- [`seq\ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3629)

  s MUST BE a null terminated string; l = strlen(s)

  **Call shape [`ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3629):**

  ```lm2
  seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
  ```

  **C implementation:** [kstring.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-65)

  Source: [kstring.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-64) · [kstring.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-74) · [LMX adapter: seq.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4777eee2fcedbe54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:74 (klib: ksplit_core)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-74) · [LMX adapter: seq.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3617)

- [`seq\ksprintf`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e)

  **Call form `ksprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [kstring.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-27)

  Source: [kstring.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-73) · [LMX description: base_klib.lmx:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:73 (klib: ksprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-73) · [LMX description: base_klib.lmx:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-487)

- [`seq\kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L3018)

  **Call shape [`kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L3018):**

  ```lm2
  seq\klib\kstrnstr(input_str input_pat input_n input__prep)
  ```

  **C implementation:** [kstring.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-202)

  Source: [kstring.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-76) · [LMX adapter: seq.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bbdca4b3de7d1f52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:76 (klib: kstrnstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-76) · [LMX adapter: seq.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3007)

- [`seq\kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L3048)

  **Call shape [`kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L3048):**

  ```lm2
  seq\klib\kstrstr(input_str input_pat input__prep)
  ```

  **C implementation:** [kstring.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-197)

  Source: [kstring.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-75) · [LMX adapter: seq.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3039)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7bf61c60820554bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:75 (klib: kstrstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-75) · [LMX adapter: seq.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3039)

- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L3034)

  kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL. For efficiency, it is actually recommended to set both to NULL in the subsequent calls if sep is not changed.

  **Call shape [`kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L3034):**

  ```lm2
  seq\klib\kstrtok(input_str input_sep input_aux)
  ```

  **C implementation:** [kstring.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-37)

  Source: [kstring.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-79) · [LMX adapter: seq.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3023) · [kstring.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-83) · [LMX adapter: seq.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_9b363cdd80130acb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:83 (klib: kstrtok)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-83) · [LMX adapter: seq.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3023)

- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3995)

  **Call shape [`kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3995):**

  ```lm2
  seq\klib\kvsprintf(input_s input_fmt input_ap)
  ```

  **C implementation:** [kstring.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-8)

  Source: [kstring.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-72) · [LMX adapter: seq.lm2:3986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d7ffd06d948c0176).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:72 (klib: kvsprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-72) · [LMX adapter: seq.lm2:3986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3986)

- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2562)

  LMX adapter, MIT. Private ISO C99 replacement for the POSIX strdup calls. Upstream source is included by the wrapper only after standard headers.

  **Call shape [`lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2562):**

  ```lm2
  seq\klib\lmx_klib_strdup(input_s)
  ```

  **Implementation in header:** [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7) · [LMX adapter: seq.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2555)

  Source: [c99_strdup.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-1) · [LMX adapter: seq.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2555) · [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7) · [LMX adapter: seq.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a3a5a0cc000bbc49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4851)

  use when value is simple string (char*)

  **Result:** >= 0 if succeed, < 0 if fail.

  **Call shape [`ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4851):**

  ```lm2
  seq\netcdf\ncproplistaddstring(input_plist input_key input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add a  nul terminated string to the property list.
  Wraps ncproplistaddbytes.
  The proplist takes control of the value => do not free.

  </details>

  **C implementation:** [ncproplist.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-203)

  Source: [ncproplist.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-192) · [ncproplist.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-105) · [LMX adapter: seq.lm2:4840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4840)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efb2ed75be6c2790).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
