# String sequences

String sequences — the Apache APR, klib, netCDF, SDL 3 and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_klib.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2470) | Containers, hash tables, strings, sorting and numerical utilities. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stc.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5665) | Typed containers, strings, views and regular expressions. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L11) | Arrays, tables and hash tables associated with APR memory pools. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4955) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4771) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-strings"></a>
## String sequences

A string view describes a range without copying, while a mutable string owns its buffer. Search and splitting preserve that distinction; cregex separately compiles and applies a pattern.

### String views without copying

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | String views, a searched string/substring and separator. A view refers to source bytes, which must remain valid while it is used. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Slice position/length. U8pos/u8len counts UTF-8 code points, while ordinary view positions select byte ranges; p1/p2 supplies boundaries. |

- [`seq.csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6176)

  csview is a non-zero-terminated string view.

  **Call shape [`csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6176):**

  ```lm2
  seq.stc\csview_advance(input_it input_u8pos)
  ```

  **Implementation in header:** [csview.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-183) · [LMX adapter: seq.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6168)

  Source: [csview.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-23) · [LMX adapter: seq.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6168) · [csview.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-36) · [LMX adapter: seq.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d73ba06d5a316230).

  <a id="reading-method-capi_d73ba06d5a316230"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6797)

  utf8 iterator

  **Call shape [`csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6797):**

  ```lm2
  seq.stc\csview_begin(input_self)
  ```

  **Implementation in header:** [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6791)

  Source: [csview.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-108) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6791) · [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6791)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3d136fae3eabdd3e).

  <a id="reading-method-capi_3d136fae3eabdd3e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6953)

  **Call shape [`csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6953):**

  ```lm2
  seq.stc\csview_clear(input_self)
  ```

  **Implementation in header:** [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:6949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6949)

  Source: [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:6949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6949)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_01bb36a15bdac590).

  <a id="reading-method-capi_01bb36a15bdac590"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6822)

  ---- Container helper functions ----

  **Call shape [`csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6822):**

  ```lm2
  seq.stc\csview_cmp(input_x input_y)
  ```

  **Implementation in header:** [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6815)

  Source: [csview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6815) · [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4b3d9d7666f1931d).

  <a id="reading-method-capi_4b3d9d7666f1931d"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6030)

  **Call shape [`csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6030):**

  ```lm2
  seq.stc\csview_contains(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d3f2372a5a2fcf13).

  <a id="reading-method-capi_d3f2372a5a2fcf13"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_end`](../../docs/core_catalog/bindings/seq.lm2#L6802)

  **Call shape [`csview_end`](../../docs/core_catalog/bindings/seq.lm2#L6802):**

  ```lm2
  seq.stc\csview_end(input_self)
  ```

  **Implementation in header:** [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6791)

  Source: [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6791)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5d64417bf3d54354).

  <a id="reading-method-capi_5d64417bf3d54354"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6036)

  **Call shape [`csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6036):**

  ```lm2
  seq.stc\csview_ends_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ff9bba2b0e0578f8).

  <a id="reading-method-capi_ff9bba2b0e0578f8"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6838)

  **Call shape [`csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6838):**

  ```lm2
  seq.stc\csview_eq(input_x input_y)
  ```

  **Implementation in header:** [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6832)

  Source: [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6832)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_15ed5985ac226be1).

  <a id="reading-method-capi_15ed5985ac226be1"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6042)

  **Call shape [`csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6042):**

  ```lm2
  seq.stc\csview_equals(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_04ddced93b6bd8e3).

  <a id="reading-method-capi_04ddced93b6bd8e3"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5763)

  **Call shape [`csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5763):**

  ```lm2
  seq.stc\csview_equals_sv(input_sv1 input_sv2)
  ```

  **Implementation in header:** [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5757)

  Source: [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_24e075150bf3ea2e).

  <a id="reading-method-capi_24e075150bf3ea2e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6019)

  **Call shape [`csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6019):**

  ```lm2
  seq.stc\csview_find(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6012)

  Source: [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6012)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_20db4cab7d6d259c).

  <a id="reading-method-capi_20db4cab7d6d259c"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5780)

  **Call shape [`csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5780):**

  ```lm2
  seq.stc\csview_find_sv(input_sv input_search)
  ```

  **Implementation in header:** [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5774)

  Source: [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5774)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1e7e1084a18d279c).

  <a id="reading-method-capi_1e7e1084a18d279c"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5714)

  **Call shape [`csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5714):**

  ```lm2
  seq.stc\csview_from(input_str)
  ```

  **Implementation in header:** [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5709)

  Source: [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5709)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5d176f98dd5ad980).

  <a id="reading-method-capi_5d176f98dd5ad980"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6828)

  **Call shape [`csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6828):**

  ```lm2
  seq.stc\csview_icmp(input_x input_y)
  ```

  **Implementation in header:** [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6815)

  Source: [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fa601d4c0760af48).

  <a id="reading-method-capi_fa601d4c0760af48"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6048)

  **Call shape [`csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6048):**

  ```lm2
  seq.stc\csview_iends_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cc02524c840fca3a).

  <a id="reading-method-capi_cc02524c840fca3a"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6844)

  **Call shape [`csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6844):**

  ```lm2
  seq.stc\csview_ieq(input_x input_y)
  ```

  **Implementation in header:** [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6832)

  Source: [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6832)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d9b68960329e4183).

  <a id="reading-method-capi_d9b68960329e4183"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6054)

  **Call shape [`csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6054):**

  ```lm2
  seq.stc\csview_iequals(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0c8577a3577edfec).

  <a id="reading-method-capi_0c8577a3577edfec"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5770)

  ---- case insensitive ----

  **Call shape [`csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5770):**

  ```lm2
  seq.stc\csview_iequals_sv(input_sv1 input_sv2)
  ```

  **Implementation in header:** [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5757)

  Source: [csview.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-152) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5757) · [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3f771b71a4b7c883).

  <a id="reading-method-capi_3f771b71a4b7c883"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5803)

  **Call shape [`csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5803):**

  ```lm2
  seq.stc\csview_is_empty(input_sv)
  ```

  **Implementation in header:** [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

  Source: [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b4c9b43d9ca46063).

  <a id="reading-method-capi_b4c9b43d9ca46063"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6060)

  **Call shape [`csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6060):**

  ```lm2
  seq.stc\csview_istarts_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_657acf5241be31c7).

  <a id="reading-method-capi_657acf5241be31c7"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6962)

  **Call shape [`csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6962):**

  ```lm2
  seq.stc\csview_next(input_it)
  ```

  **Implementation in header:** [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:6958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6958)

  Source: [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:6958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6958)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b872d8deb60c3d3c).

  <a id="reading-method-capi_b872d8deb60c3d3c"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5789)

  **Call shape [`csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5789):**

  ```lm2
  seq.stc\csview_size(input_sv)
  ```

  <a id="worked-capi_b94c8d68fe07fb64"></a>
  **LMX example · `csview_size`**

  Collect the inputs of `csview_size` in one method description.

  ```lm2
  ReadCsviewSize:
      sv :seq.stc\csview
      return: seq.stc\isize
      run:
          return: seq.stc\csview_size(sv)
  ```

  Calling `run` yields a `isize` value that another method of the same input type can receive.

  **Implementation in header:** [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5784)

  Source: [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b94c8d68fe07fb64).

  <a id="reading-method-capi_b94c8d68fe07fb64"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6127)

  **Call shape [`csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6127):**

  ```lm2
  seq.stc\csview_slice(input_sv input_p1 input_p2)
  ```

  **Implementation in header:** [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6119)

  Source: [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_387e1b17e88b626b).

  <a id="reading-method-capi_387e1b17e88b626b"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6066)

  **Call shape [`csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6066):**

  ```lm2
  seq.stc\csview_starts_with(input_sv input_str)
  ```

  **Implementation in header:** [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  Source: [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_275877dc7eb8208f).

  <a id="reading-method-capi_275877dc7eb8208f"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6139)

  **Call shape [`csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6139):**

  ```lm2
  seq.stc\csview_subview(input_sv input_pos input_len)
  ```

  **Implementation in header:** [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6131)

  Source: [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_752c9c7fd337df97).

  <a id="reading-method-capi_752c9c7fd337df97"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6151)

  **Call shape [`csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6151):**

  ```lm2
  seq.stc\csview_subview_pro(input_sv input_pos input_n)
  ```

  **Implementation in header:** [csview.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-193) · [LMX adapter: seq.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6143)

  Source: [csview.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-37) · [LMX adapter: seq.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_583fb1001eb866f5).

  <a id="reading-method-capi_583fb1001eb866f5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6092)

  **Call shape [`csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6092):**

  ```lm2
  seq.stc\csview_tail(input_sv input_len)
  ```

  **Implementation in header:** [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6085)

  Source: [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aa7872e77a77c67f).

  <a id="reading-method-capi_aa7872e77a77c67f"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6080)

  **Call shape [`csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6080):**

  ```lm2
  seq.stc\csview_token(input_sv input_sep input_pos)
  ```

  **Implementation in header:** [csview.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-204) · [LMX adapter: seq.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6071)

  Source: [csview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5fce2c51790b68de).

  <a id="reading-method-capi_5fce2c51790b68de"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5743)

  **Call shape [`csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5743):**

  ```lm2
  seq.stc\csview_trim(input_sv)
  ```

  **Implementation in header:** [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5738)

  Source: [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5738)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aec28bc82f1ddabd).

  <a id="reading-method-capi_aec28bc82f1ddabd"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

  <a id="scenario-more_data_stc_string_view"></a>
  **Extract a value through a string view**

  A csview stores a text address and length without copying. Trim surrounding spaces and select the value after the equals sign.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  StcStringView:
      return: int
      run:
          input :[]char "  color=blue  \0"
          text :seq.stc\csview seq.csview_trim(seq.csview_from(@input[0]))
          split :seq.stc\isize seq.csview_find(text, "=")
          standard.assert(split = 5)
          value :seq.stc\csview seq.csview_subview(text, split + 1, text\size - split - 1)
          standard.assert(value\size = 4 && seq.csview_equals(value, "blue"))
          standard.assert(standard.strcmp(@input[0], "  color=blue  ") = 0)
          standard.puts("color: blue")
          return: 0
  ```

  The original text is unchanged; the value view equals blue and spans four bytes. Each view remains valid while its source text is alive.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.lm3&lang=en&ref=main#line-1)

- [`seq.csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5748)

  **Call shape [`csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5748):**

  ```lm2
  seq.stc\csview_trim_end(input_sv)
  ```

  **Implementation in header:** [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5738)

  Source: [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5738)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_213874c493ba56e7).

  <a id="reading-method-capi_213874c493ba56e7"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5753)

  **Call shape [`csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5753):**

  ```lm2
  seq.stc\csview_trim_start(input_sv)
  ```

  **Implementation in header:** [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5738)

  Source: [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5738)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c326b2858b44109e).

  <a id="reading-method-capi_c326b2858b44109e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6114)

  **Call shape [`csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6114):**

  ```lm2
  seq.stc\csview_u8_at(input_sv input_u8pos)
  ```

  **Implementation in header:** [csview.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-231) · [LMX adapter: seq.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6107)

  Source: [csview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0e643c6b67ea4204).

  <a id="reading-method-capi_0e643c6b67ea4204"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5964)

  utf8

  **Call shape [`csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5964):**

  ```lm2
  seq.stc\csview_u8_from(input_str input_u8pos input_u8len)
  ```

  **Implementation in header:** [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5955)

  Source: [csview.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-123) · [LMX adapter: seq.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5955) · [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_745660c36cb4cebd).

  <a id="reading-method-capi_745660c36cb4cebd"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5794)

  **Call shape [`csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5794):**

  ```lm2
  seq.stc\csview_u8_size(input_sv)
  ```

  **Implementation in header:** [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5784)

  Source: [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4a7b1db97cc467fa).

  <a id="reading-method-capi_4a7b1db97cc467fa"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6163)

  **Call shape [`csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6163):**

  ```lm2
  seq.stc\csview_u8_subview(input_sv input_u8pos input_u8len)
  ```

  **Implementation in header:** [csview.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-213) · [LMX adapter: seq.lm2:6155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6155)

  Source: [csview.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-39) · [LMX adapter: seq.lm2:6155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6155)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_653e4eea2dc7f258).

  <a id="reading-method-capi_653e4eea2dc7f258"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6103)

  **Call shape [`csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6103):**

  ```lm2
  seq.stc\csview_u8_tail(input_sv input_u8len)
  ```

  **Implementation in header:** [csview.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-223) · [LMX adapter: seq.lm2:6096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6096)

  Source: [csview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6096)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0b3dbbcd329b9350).

  <a id="reading-method-capi_0b3dbbcd329b9350"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5808)

  **Call shape [`csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5808):**

  ```lm2
  seq.stc\csview_u8_valid(input_sv)
  ```

  **Implementation in header:** [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

  Source: [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1cafc644f0651393).

  <a id="reading-method-capi_1cafc644f0651393"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5934)

  **Call shape [`csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5934):**

  ```lm2
  seq.stc\csview_with_n(input_str input_n)
  ```

  **Implementation in header:** [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:5927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5927)

  Source: [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:5927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5927)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3e2d0ff770cd8847).

  <a id="reading-method-capi_3e2d0ff770cd8847"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6671)

  **Call shape [`zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6671):**

  ```lm2
  seq.stc\zsview_advance(input_it input_u8pos)
  ```

  **Implementation in header:** [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

  Source: [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_aa707f0518b2dce5).

  <a id="reading-method-capi_aa707f0518b2dce5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6865)

  utf8 iterator

  **Call shape [`zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6865):**

  ```lm2
  seq.stc\zsview_begin(input_self)
  ```

  **Implementation in header:** [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

  Source: [zsview.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-116) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859) · [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4bc26f6ed19700b1).

  <a id="reading-method-capi_4bc26f6ed19700b1"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6991)

  **Call shape [`zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6991):**

  ```lm2
  seq.stc\zsview_clear(input_self)
  ```

  **Implementation in header:** [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6987)

  Source: [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ae80b219be7f75b2).

  <a id="reading-method-capi_ae80b219be7f75b2"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6880)

  **Call shape [`zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6880):**

  ```lm2
  seq.stc\zsview_cmp(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6874)

  Source: [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_313a8960ccc33efe).

  <a id="reading-method-capi_313a8960ccc33efe"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6540)

  **Call shape [`zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6540):**

  ```lm2
  seq.stc\zsview_contains(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ddef91d1870be468).

  <a id="reading-method-capi_ddef91d1870be468"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L6870)

  **Call shape [`zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L6870):**

  ```lm2
  seq.stc\zsview_end(input_self)
  ```

  **Implementation in header:** [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

  Source: [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_189a69e58ea3202f).

  <a id="reading-method-capi_189a69e58ea3202f"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6546)

  **Call shape [`zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6546):**

  ```lm2
  seq.stc\zsview_ends_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a31a14c088f2437a).

  <a id="reading-method-capi_a31a14c088f2437a"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6896)

  **Call shape [`zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6896):**

  ```lm2
  seq.stc\zsview_eq(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6890)

  Source: [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_de69d05c1d0a0a8b).

  <a id="reading-method-capi_de69d05c1d0a0a8b"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6552)

  **Call shape [`zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6552):**

  ```lm2
  seq.stc\zsview_equals(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1e8b8d2dc389e58d).

  <a id="reading-method-capi_1e8b8d2dc389e58d"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6529)

  **Call shape [`zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6529):**

  ```lm2
  seq.stc\zsview_find(input_zs input_search)
  ```

  **Implementation in header:** [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6522)

  Source: [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6522)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_4c22d142ffd86b50).

  <a id="reading-method-capi_4c22d142ffd86b50"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5733)

  zsview is a zero-terminated string view.

  **Call shape [`zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5733):**

  ```lm2
  seq.stc\zsview_from(input_str)
  ```

  **Implementation in header:** [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5727)

  Source: [zsview.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-24) · [LMX adapter: seq.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5727) · [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3cc4a3f619bb1c22).

  <a id="reading-method-capi_3cc4a3f619bb1c22"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6600)

  **Call shape [`zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6600):**

  ```lm2
  seq.stc\zsview_from_pos(input_zs input_pos)
  ```

  **Implementation in header:** [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593)

  Source: [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0997938dae921cc8).

  <a id="reading-method-capi_0997938dae921cc8"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6886)

  **Call shape [`zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6886):**

  ```lm2
  seq.stc\zsview_icmp(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6874)

  Source: [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_7dd94195be578dd7).

  <a id="reading-method-capi_7dd94195be578dd7"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6558)

  **Call shape [`zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6558):**

  ```lm2
  seq.stc\zsview_iends_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a18c1cc8219d39cc).

  <a id="reading-method-capi_a18c1cc8219d39cc"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6902)

  **Call shape [`zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6902):**

  ```lm2
  seq.stc\zsview_ieq(input_x input_y)
  ```

  **Implementation in header:** [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6890)

  Source: [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_42b2fbbd775bb905).

  <a id="reading-method-capi_42b2fbbd775bb905"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6565)

  ---- case insensitive ----

  **Call shape [`zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6565):**

  ```lm2
  seq.stc\zsview_iequals(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-156) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533) · [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a1cafb48086e35fb).

  <a id="reading-method-capi_a1cafb48086e35fb"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7090)

  **Call shape [`zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7090):**

  ```lm2
  seq.stc\zsview_is_empty(input_zs)
  ```

  **Implementation in header:** [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

  Source: [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_185bf56015495ce5).

  <a id="reading-method-capi_185bf56015495ce5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6571)

  **Call shape [`zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6571):**

  ```lm2
  seq.stc\zsview_istarts_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5e0d76d4cd08a870).

  <a id="reading-method-capi_5e0d76d4cd08a870"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7000)

  **Call shape [`zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7000):**

  ```lm2
  seq.stc\zsview_next(input_it)
  ```

  **Implementation in header:** [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:6996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6996)

  Source: [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:6996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_655c188e57b823e5).

  <a id="reading-method-capi_655c188e57b823e5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7076)

  **Call shape [`zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7076):**

  ```lm2
  seq.stc\zsview_size(input_zs)
  ```

  **Implementation in header:** [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7071)

  Source: [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8db705bcad6c6b45).

  <a id="reading-method-capi_8db705bcad6c6b45"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6577)

  **Call shape [`zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6577):**

  ```lm2
  seq.stc\zsview_starts_with(input_zs input_str)
  ```

  **Implementation in header:** [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  Source: [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_abef0db42d236df5).

  <a id="reading-method-capi_abef0db42d236df5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6647)

  **Call shape [`zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6647):**

  ```lm2
  seq.stc\zsview_subview(input_zs input_pos input_len)
  ```

  **Implementation in header:** [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6639)

  Source: [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6639)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a5fa3b3065e55844).

  <a id="reading-method-capi_a5fa3b3065e55844"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7067)

  **Call shape [`zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7067):**

  ```lm2
  seq.stc\zsview_sv(input_zs)
  ```

  **Implementation in header:** [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7062)

  Source: [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7062)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f49e0e27f4ddd469).

  <a id="reading-method-capi_f49e0e27f4ddd469"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6589)

  **Call shape [`zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6589):**

  ```lm2
  seq.stc\zsview_tail(input_zs input_len)
  ```

  **Implementation in header:** [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6582)

  Source: [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0b8daca597e9fd9e).

  <a id="reading-method-capi_0b8daca597e9fd9e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6634)

  **Call shape [`zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6634):**

  ```lm2
  seq.stc\zsview_u8_at(input_zs input_u8pos)
  ```

  **Implementation in header:** [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6627)

  Source: [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6627)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d8b997bdefb1b10c).

  <a id="reading-method-capi_d8b997bdefb1b10c"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6623)

  utf8

  **Call shape [`zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6623):**

  ```lm2
  seq.stc\zsview_u8_from_pos(input_zs input_u8pos)
  ```

  **Implementation in header:** [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

  Source: [zsview.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-87) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615) · [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9a099be311f3148f).

  <a id="reading-method-capi_9a099be311f3148f"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7081)

  **Call shape [`zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7081):**

  ```lm2
  seq.stc\zsview_u8_size(input_zs)
  ```

  **Implementation in header:** [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7071)

  Source: [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_bc5903e309f36dba).

  <a id="reading-method-capi_bc5903e309f36dba"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6659)

  **Call shape [`zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6659):**

  ```lm2
  seq.stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
  ```

  **Implementation in header:** [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6651)

  Source: [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c0b7cdca53591efd).

  <a id="reading-method-capi_c0b7cdca53591efd"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6611)

  **Call shape [`zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6611):**

  ```lm2
  seq.stc\zsview_u8_tail(input_zs input_u8len)
  ```

  **Implementation in header:** [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6604)

  Source: [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6604)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8d2553e3a876bd47).

  <a id="reading-method-capi_8d2553e3a876bd47"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7095)

  **Call shape [`zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7095):**

  ```lm2
  seq.stc\zsview_u8_valid(input_zs)
  ```

  **Implementation in header:** [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

  Source: [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_73054bf93fa29d78).

  <a id="reading-method-capi_73054bf93fa29d78"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

### Regular expressions

| Arguments | Meaning and use |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | A compiled regex, pattern/input, match array and replacement. Cflags/mflags/rflags separates compile, match and replacement options; transform processes a replacement fragment. |

- [`seq.cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L6786)

  number of capture groups in a regex pattern, excluding the full match capture (0)

  **Call shape [`cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L6786):**

  ```lm2
  seq.stc\cregex_captures(input_re)
  ```

  **C implementation:** [cregex_prv.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1283)

  Source: [cregex.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-108) · [LMX adapter: seq.lm2:6780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6780) · [cregex.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-109) · [LMX adapter: seq.lm2:6780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_db858b3d4647e394).

  <a id="reading-method-capi_db858b3d4647e394"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6502)

  **Call shape [`cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6502):**

  ```lm2
  seq.stc\cregex_compile(input_re input_pattern)
  ```

  **Implementation in header:** [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495)

  Source: [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3ec8f060c162d032).

  <a id="reading-method-capi_3ec8f060c162d032"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6517)

  compile a regex from a pattern. return CREG_OK, or negative error code on failure.

  **Call shape [`cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6517):**

  ```lm2
  seq.stc\cregex_compile_pro(input_re input_pattern input_cflags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------
  API functions

  </details>

  **C implementation:** [cregex_prv.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1276)

  Source: [cregex_prv.c:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1271) · [cregex.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-92) · [LMX adapter: seq.lm2:6507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6507)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_d90cde3232737fe3).

  <a id="reading-method-capi_d90cde3232737fe3"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6944)

  destroy regex

  **Call shape [`cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6944):**

  ```lm2
  seq.stc\cregex_drop(input_re)
  ```

  **C implementation:** [cregex_prv.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1340)

  Source: [cregex.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-162) · [LMX adapter: seq.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6939) · [cregex.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-163) · [LMX adapter: seq.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_2b33d15869e33f3d).

  <a id="reading-method-capi_2b33d15869e33f3d"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5705)

  **Call shape [`cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5705):**

  ```lm2
  seq.stc\cregex_from(input_pattern)
  ```

  **Implementation in header:** [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104) · [LMX adapter: seq.lm2:5700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5700)

  Source: [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104) · [LMX adapter: seq.lm2:5700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5700)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fe2b003e6a69ce59).

  <a id="reading-method-capi_fe2b003e6a69ce59"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6259)

  **Call shape [`cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6259):**

  ```lm2
  seq.stc\cregex_is_match(input_re input_input)
  ```

  <a id="worked-capi_a445887439b85bbc"></a>
  **LMX example · `cregex_is_match`**

  Record the answer from `cregex_is_match` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool seq.stc\cregex_is_match(re input)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123) · [LMX adapter: seq.lm2:6252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6252)

  Source: [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123) · [LMX adapter: seq.lm2:6252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a445887439b85bbc).

  <a id="reading-method-capi_a445887439b85bbc"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5922)

  construct and return a regex from a pattern. return CREG_OK, or negative error code on failure.

  **Call shape [`cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5922):**

  ```lm2
  seq.stc\cregex_make(input_pattern input_cflags)
  ```

  **Implementation in header:** [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99) · [LMX adapter: seq.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5914)

  Source: [cregex.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-98) · [LMX adapter: seq.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5914) · [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99) · [LMX adapter: seq.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5914)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_3b5387cc6267165d).

  <a id="reading-method-capi_3b5387cc6267165d"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6287)

  **Call shape [`cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6287):**

  ```lm2
  seq.stc\cregex_match(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6278)

  Source: [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_dd4c6120768043c4).

  <a id="reading-method-capi_dd4c6120768043c4"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5887)

  match + compile RE pattern

  **Call shape [`cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5887):**

  ```lm2
  seq.stc\cregex_match_aio(input_pattern input_input input_match)
  ```

  **C implementation:** [cregex_prv.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1298)

  Source: [cregex.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-138) · [LMX adapter: seq.lm2:5878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5878) · [cregex.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-139) · [LMX adapter: seq.lm2:5878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5878)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9a4e35cc19ed9451).

  <a id="reading-method-capi_9a4e35cc19ed9451"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6295)

  **Call shape [`cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6295):**

  ```lm2
  seq.stc\cregex_match_next(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6278)

  Source: [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e29bd49cbf965bf6).

  <a id="reading-method-capi_e29bd49cbf965bf6"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6349)

  **Call shape [`cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6349):**

  ```lm2
  seq.stc\cregex_match_next_sv(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6339)

  Source: [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c712bd4a776fdb20).

  <a id="reading-method-capi_c712bd4a776fdb20"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6312)

  return CREG_OK, CREG_NOMATCH or CREG_MATCHERROR.

  **Call shape [`cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6312):**

  ```lm2
  seq.stc\cregex_match_pro(input_re input_input input_match input_mflags)
  ```

  **C implementation:** [cregex_prv.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1288)

  Source: [cregex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-112) · [LMX adapter: seq.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6300) · [cregex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-113) · [LMX adapter: seq.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_30b65a9b776c12cd).

  <a id="reading-method-capi_30b65a9b776c12cd"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6356)

  **Call shape [`cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6356):**

  ```lm2
  seq.stc\cregex_match_sv(input_re input_input input_match)
  ```

  **Implementation in header:** [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6339)

  Source: [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_6f699756a2a890e5).

  <a id="reading-method-capi_6f699756a2a890e5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6273)

  replace const char* input with replace using regular expression pattern

  **Call shape [`cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6273):**

  ```lm2
  seq.stc\cregex_replace(input_re input_input input_replace)
  ```

  **Implementation in header:** [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147) · [LMX adapter: seq.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6264)

  Source: [cregex.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-146) · [LMX adapter: seq.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6264) · [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147) · [LMX adapter: seq.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cfab0a381cc59115).

  <a id="reading-method-capi_cfab0a381cc59115"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5696)

  **Call shape [`cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5696):**

  ```lm2
  seq.stc\cregex_replace_aio(input_pattern input_input input_replace)
  ```

  **Implementation in header:** [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157) · [LMX adapter: seq.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5689)

  Source: [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157) · [LMX adapter: seq.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5689)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_47e226c366e5bcec).

  <a id="reading-method-capi_47e226c366e5bcec"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5909)

  replace + compile RE pattern, and extra arguments

  **Call shape [`cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5909):**

  ```lm2
  seq.stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
  ```

  **C implementation:** [cregex_prv.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1329)

  Source: [cregex.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-153) · [LMX adapter: seq.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5892) · [cregex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-154) · [LMX adapter: seq.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5892)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_8713da8435ae9b33).

  <a id="reading-method-capi_8713da8435ae9b33"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6334)

  replace csview input with replace using regular expression pattern

  **Call shape [`cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6334):**

  ```lm2
  seq.stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
  ```

  **C implementation:** [cregex_prv.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1307)

  Source: [cregex.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-142) · [LMX adapter: seq.lm2:6317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6317) · [cregex.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-143) · [LMX adapter: seq.lm2:6317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9bc40a34a2ded929).

  <a id="reading-method-capi_9bc40a34a2ded929"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

<a id="example-capi_db858b3d4647e394"></a>
#### LMX example · `cregex_captures`

Compile the regular expression `(a)(b)`. Each group captures a part of the match. Reserve a slot for the entire match as well.

```lm2
MatchSlots:
    const: expression :@seq.stc\cregex
    return: int
    run:
        captures :int seq.stc\cregex_captures(expression)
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

- [`seq.GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5160)

  Get a string property from a group of properties.

  **Result:** the value of the property, or `default_value` if it is not set or
  not a string property.

  **Call shape [`SDL_GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5160):**

  ```lm2
  seq.sdl\GetStringProperty(input_props input_name input_default_value)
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

  Source: [SDL_properties.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-407) · [LMX adapter: seq.lm2:5150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5150) · [SDL_properties.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=en#line-429) · [LMX adapter: seq.lm2:5150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3af3301dad4cf8e6).

  <a id="reading-method-capi_3af3301dad4cf8e6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`seq.array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L305)

  Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array. The string will be empty if all substrings are empty or null, or if there are no elements in the array. If sep is non-NUL, it will be inserted between elements as a separator.

  **Result:** A string containing all of the data in the array.

  **Call shape [`apr_array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L305):**

  ```lm2
  seq.apr\array_pstrcat(input_p input_arr input_sep)
  ```

  **C implementation:** [apr_tables.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=en#line-229)

  Source: [apr_tables.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-210) · [LMX adapter: seq.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-292) · [apr_tables.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=en#line-221) · [LMX adapter: seq.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f5b61bc87ddf3f13).

  <a id="reading-method-capi_f5b61bc87ddf3f13"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`seq.kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3701)

  **Call shape [`kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3701):**

  ```lm2
  seq.klib\kgetline(input_s input_fgets input_fp)
  ```

  **C implementation:** [kstring.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-109)

  Source: [kstring.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-90) · [LMX adapter: seq.lm2:3692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dbe88944f6deb6a0).

  <a id="reading-method-capi_dbe88944f6deb6a0"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2863)

  **Call shape [`kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2863):**

  ```lm2
  seq.klib\kmemmem(input__str input_n input__pat input_m input__prep)
  ```

  **C implementation:** [kstring.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-176)

  Source: [kstring.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-77) · [LMX adapter: seq.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0e467b574fbbaef6).

  <a id="reading-method-capi_0e467b574fbbaef6"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputc`](../../docs/core_catalog/bindings/seq.lm2#L3044)

  **Call shape [`kputc`](../../docs/core_catalog/bindings/seq.lm2#L3044):**

  ```lm2
  seq.klib\kputc(input_c input_s)
  ```

  **C implementation:** [knhx.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-110)

  **Implementation in header:** [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3037)

  Source: [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6de02f8cf9193cdb).

  <a id="reading-method-capi_6de02f8cf9193cdb"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3050)

  **Call shape [`kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3050):**

  ```lm2
  seq.klib\kputc_(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3037)

  Source: [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_07c4cc335c91daa5).

  <a id="reading-method-capi_07c4cc335c91daa5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputl`](../../docs/core_catalog/bindings/seq.lm2#L3109)

  **Call shape [`kputl`](../../docs/core_catalog/bindings/seq.lm2#L3109):**

  ```lm2
  seq.klib\kputl(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3102)

  Source: [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f932c72937b07ab7).

  <a id="reading-method-capi_f932c72937b07ab7"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputs`](../../docs/core_catalog/bindings/seq.lm2#L2802)

  **Call shape [`kputs`](../../docs/core_catalog/bindings/seq.lm2#L2802):**

  ```lm2
  seq.klib\kputs(input_p input_s)
  ```

  **Implementation in header:** [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2795)

  Source: [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2795)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1c72c7eb93234261).

  <a id="reading-method-capi_1c72c7eb93234261"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

  <a id="scenario-more_data_klib_string"></a>
  **Build a string with a number and transfer its buffer**

  A kstring grows its buffer as text is appended. Build a sensor name and number, then detach the finished buffer from the string structure.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  KlibString:
      return: int
      run:
          text :seq.klib\kstring_t
          text\l := 0
          text\m := 0
          text\s := 0
          standard.assert(seq.kputs("sensor-", @text) >= 0)
          standard.assert(seq.kputw(42, @text) >= 0)
          standard.assert(seq.ks_len(@text) = 9 && standard.strcmp(seq.ks_str(@text), "sensor-42") = 0)
          owned :@char seq.ks_release(@text)
          standard.assert(owned != 0 && text\s = 0 && text\l = 0)
          standard.puts(owned)
          standard.free(owned)
          return: 0
  ```

  Verify sensor-42 and length 9. After ks_release the structure is empty and the caller releases the detached buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.lm3&lang=en&ref=main#line-1)

- [`seq.kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2753)

  **Call shape [`kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2753):**

  ```lm2
  seq.klib\kputsn(input_p input_l input_s)
  ```

  **C implementation — source variants:** [knhx.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-98) · [kurl.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-469)

  **Implementation in header:** [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2744)

  Source: [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e625cb1e50973be8).

  <a id="reading-method-capi_e625cb1e50973be8"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2877)

  **Call shape [`kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2877):**

  ```lm2
  seq.klib\kputsn_(input_p input_l input_s)
  ```

  **Implementation in header:** [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2868)

  Source: [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_974312389bc596d9).

  <a id="reading-method-capi_974312389bc596d9"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3804)

  **Call shape [`kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3804):**

  ```lm2
  seq.klib\kputuw(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:3797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3797)

  Source: [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:3797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_efc48c116154e556).

  <a id="reading-method-capi_efc48c116154e556"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kputw`](../../docs/core_catalog/bindings/seq.lm2#L3056)

  **Call shape [`kputw`](../../docs/core_catalog/bindings/seq.lm2#L3056):**

  ```lm2
  seq.klib\kputw(input_c input_s)
  ```

  **Implementation in header:** [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3037)

  Source: [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_75c86f02252f7967).

  <a id="reading-method-capi_75c86f02252f7967"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4162)

  **Call shape [`ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4162):**

  ```lm2
  seq.klib\ks_len(input_s)
  ```

  **Implementation in header:** [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4157)

  Source: [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dc2863b7a3402dba).

  <a id="reading-method-capi_dc2863b7a3402dba"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4148)

  Give ownership of the underlying buffer away to something else (making that something else responsible for freeing it), leaving the kstring_t empty and ready to be used again, or ready to go out of scope without needing free(str.s) to prevent a memory leak.

  **Call shape [`ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4148):**

  ```lm2
  seq.klib\ks_release(input_s)
  ```

  **Implementation in header:** [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140)

  Source: [kstring.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-120) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140) · [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_36e1c3ab5cc97d26).

  <a id="reading-method-capi_36e1c3ab5cc97d26"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3713)

  **Call shape [`ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3713):**

  ```lm2
  seq.klib\ks_resize(input_s input_size)
  ```

  <a id="worked-capi_98f45ffff194b0e9"></a>
  **LMX example · `ks_resize`**

  Compare the result of `ks_resize` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := seq.klib\ks_resize(s size), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3706)

  Source: [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3706)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_98f45ffff194b0e9).

  <a id="reading-method-capi_98f45ffff194b0e9"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4153)

  **Call shape [`ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4153):**

  ```lm2
  seq.klib\ks_str(input_s)
  ```

  **Implementation in header:** [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140)

  Source: [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_285eea2cfa0cb52b).

  <a id="reading-method-capi_285eea2cfa0cb52b"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3687)

  Returns 's' split by delimiter, with *n being the number of components; NULL on failue.

  **Call shape [`ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3687):**

  ```lm2
  seq.klib\ksplit(input_s input_delimiter input_n)
  ```

  **Implementation in header:** [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3677)

  Source: [kstring.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-266) · [LMX adapter: seq.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3677) · [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3677)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e23b2bd51ed296f3).

  <a id="reading-method-capi_e23b2bd51ed296f3"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3307)

  s MUST BE a null terminated string; l = strlen(s)

  **Call shape [`ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3307):**

  ```lm2
  seq.klib\ksplit_core(input_s input_delimiter input__max input__offsets)
  ```

  **C implementation:** [kstring.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-65)

  Source: [kstring.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-64) · [kstring.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-74) · [LMX adapter: seq.lm2:3295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4777eee2fcedbe54).

  <a id="reading-method-capi_4777eee2fcedbe54"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ksprintf`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e)

  **Call form `ksprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [kstring.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-27)

  Source: [kstring.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-73) · [LMX description: base_klib.lmx:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e).

  <a id="reading-method-capi_592a35fedc146d3e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2711)

  **Call shape [`kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2711):**

  ```lm2
  seq.klib\kstrnstr(input_str input_pat input_n input__prep)
  ```

  **C implementation:** [kstring.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-202)

  Source: [kstring.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-76) · [LMX adapter: seq.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bbdca4b3de7d1f52).

  <a id="reading-method-capi_bbdca4b3de7d1f52"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2739)

  **Call shape [`kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2739):**

  ```lm2
  seq.klib\kstrstr(input_str input_pat input__prep)
  ```

  **C implementation:** [kstring.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-197)

  Source: [kstring.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-75) · [LMX adapter: seq.lm2:2731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2731)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7bf61c60820554bc).

  <a id="reading-method-capi_7bf61c60820554bc"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2726)

  kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL. For efficiency, it is actually recommended to set both to NULL in the subsequent calls if sep is not changed.

  **Call shape [`kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2726):**

  ```lm2
  seq.klib\kstrtok(input_str input_sep input_aux)
  ```

  **C implementation:** [kstring.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-37)

  Source: [kstring.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-79) · [LMX adapter: seq.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2716) · [kstring.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-83) · [LMX adapter: seq.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_9b363cdd80130acb).

  <a id="reading-method-capi_9b363cdd80130acb"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3672)

  **Call shape [`kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3672):**

  ```lm2
  seq.klib\kvsprintf(input_s input_fmt input_ap)
  ```

  **C implementation:** [kstring.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-8)

  Source: [kstring.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-72) · [LMX adapter: seq.lm2:3663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3663)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d7ffd06d948c0176).

  <a id="reading-method-capi_d7ffd06d948c0176"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2543)

  LMX adapter, MIT. Private ISO C99 replacement for the POSIX strdup calls. Upstream source is included by the wrapper only after standard headers.

  **Call shape [`lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2543):**

  ```lm2
  seq.klib\lmx_klib_strdup(input_s)
  ```

  **Implementation in header:** [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7) · [LMX adapter: seq.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2536)

  Source: [c99_strdup.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-1) · [LMX adapter: seq.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2536) · [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7) · [LMX adapter: seq.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2536)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a3a5a0cc000bbc49).

  <a id="reading-method-capi_a3a5a0cc000bbc49"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`seq.ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4805)

  use when value is simple string (char*)

  **Result:** >= 0 if succeed, < 0 if fail.

  **Call shape [`ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4805):**

  ```lm2
  seq.netcdf\ncproplistaddstring(input_plist input_key input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add a  nul terminated string to the property list.
  Wraps ncproplistaddbytes.
  The proplist takes control of the value => do not free.

  </details>

  **C implementation:** [ncproplist.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-203)

  Source: [ncproplist.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=en#line-192) · [ncproplist.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=en#line-105) · [LMX adapter: seq.lm2:4795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4795)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efb2ed75be6c2790).

  <a id="reading-method-capi_efb2ed75be6c2790"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
