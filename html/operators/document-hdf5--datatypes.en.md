# Datatypes

Datatypes — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39436) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-datatypes"></a>
## Datatypes

An HDF5 datatype describes element size, byte order and structure: a number, string, array or compound. Build, compare and use it for data transfers, then close owned datatype handles.

### Datatype settings and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `size`, `prec`, `offset`, `spos`, `epos`, `esize`, `mpos`, `msize` | Datatype size, precision and field layout: sign/exponent/mantissa positions and sizes, byte order and string settings. Get reads a type setting; set changes it. |
| `lock_count`, `acquired`, `count`, `num_threads` | H5TS locking state: acquisition count, successful-acquisition flag and thread count. |

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L58769)

  HDF5 global library lock routines

  **Result:** Non-negative on success / Negative on failure

  --------------------------------------------------------------------------

  **Call shape [`H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L58769):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_acquire(input_lock_count input_acquired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5TS.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-89)

  Source: [H5TS.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L74) · [H5TSdevelop.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_50460e24e50df682).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59106)

  -------------------------------------------------------------------------- Function: H5TSmutex_get_attempt_count

  **Result:** Non-negative on success / Negative on failure

  Programmer:  Houjun Tang
  June 24, 2019

  --------------------------------------------------------------------------

  **Call shape [`H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59106):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_get_attempt_count(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5TS.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-116)

  Source: [H5TS.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L103) · [H5TSdevelop.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b56109f4d003fe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59118)

  -------------------------------------------------------------------------- Function: H5TSmutex_release

  **Result:** Non-negative on success / Negative on failure
  --------------------------------------------------------------------------

  **Call shape [`H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59118):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_release(input_lock_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5TS.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-144)

  Source: [H5TS.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L127) · [H5TSdevelop.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_47af2c3ad88d2863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59204)

  H5TSset_internal_threads() directs the HDF5 library to us num_threads threads to accelerate parallelizable operations.

  **Result:** \herr_t

  Non-negative on success / Negative on failure
  --------------------------------------------------------------------------

  **Call shape [`H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59204):**

  ```lm2
  document\hdf5\hdf5\H5TSset_internal_threads(input_num_threads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5TS.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-183)

  Source: [H5TS.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L159) · [H5TSpublic.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSpublic.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05b8e443f7e4c8ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L46633)

  H5Tset_cset() sets the character set to be used in a dataset with a string or character datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L46633):**

  ```lm2
  document\hdf5\hdf5\H5Tset_cset(input_type_id input_cset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcset.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=en#line-77)

  Source: [H5Tcset.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcset.c#L65) · [H5Tpublic.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2969)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_215755e41005b713).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L55433)

  H5Tset_ebias() sets the exponent bias of a floating-point type.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L55433):**

  ```lm2
  document\hdf5\hdf5\H5Tset_ebias(input_type_id input_ebias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-177)

  Source: [H5Tfloat.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L167) · [H5Tpublic.h:2914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2914)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cbb0994cd6fcac71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L55847)

  H5Tset_fields() sets the locations and sizes of the various floating-point bit fields. The field positions are bit positions in the significant region of the datatype. Bits are numbered with the least significant bit number zero.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L55847):**

  ```lm2
  document\hdf5\hdf5\H5Tset_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-91)

  Source: [H5Tfloat.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L75) · [H5Tpublic.h:2876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2876)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_28b3da9970e88326).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L46698)

  H5Tset_inpad() If any internal bits of a floating point-type are unused (that is, those significant bits which are not part of the sign, exponent, or mantissa), then H5Tset_inpad() will be filled according to the value of the padding value property inpad. Valid padding types are: this H5T_pad_t_snip

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L46698):**

  ```lm2
  document\hdf5\hdf5\H5Tset_inpad(input_type_id input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-323)

  Source: [H5Tfloat.c:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L310) · [H5Tpublic.h:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2948)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0faaa69725511b6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L46664)

  H5Tset_norm() sets the mantissa normalization of a floating-point datatype. Valid normalization types are: this H5T_norm_t_snip

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L46664):**

  ```lm2
  document\hdf5\hdf5\H5Tset_norm(input_type_id input_norm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-247)

  Source: [H5Tfloat.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L236) · [H5Tpublic.h:2930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2930)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ecade3369b613cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L55450)

  H5Tset_offset() sets the bit offset of the first significant bit. The significant bits of an atomic datum can be offset from the beginning of the memory for that datum by an amount of padding. The offset property specifies the number of bits of padding that appear “to the right of” the value. That is, if we have a 32-bit datum with 16-bits of precision having the value 0x1122, then it will be laid out in memory as (from small byte address toward larger byte addresses): If the offset is incremented then the total size is incremented also if necessary to prevent significant bits of the value from hanging over the edge of the datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Upstream example:**

  ```unparsed
           0:  [ pad]  [0x11]  [0x22]  [ pad]
           1:  [ pad]  [0x22]  [0x11]  [ pad]
           2:  [0x11]  [ pad]  [ pad]  [0x22]
           3:  [0x22]  [ pad]  [ pad]  [0x11]
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L55450):**

  ```lm2
  document\hdf5\hdf5\H5Tset_offset(input_type_id input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Toffset.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=en#line-153)

  Source: [H5Toffset.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Toffset.c#L120) · [H5Tpublic.h:2803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2803)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07109a604cd98d8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L46681)

  H5Tset_order() sets the byte order of a datatype.\n Byte order can currently be set to any of the following: this H5T_order_t_snip #H5T_ORDER_MIXED (3) is a valid value for order only when returned by the function H5Tget_order(); it cannot be set with H5Tset_order().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L46681):**

  ```lm2
  document\hdf5\hdf5\H5Tset_order(input_type_id input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Torder.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=en#line-177)

  Source: [H5Torder.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Torder.c#L159) · [H5Tpublic.h:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2731)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b424179bd754d289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L46715)

  H5Tset_pad() sets the least and most-significant bits padding types. Available values are: \padding_type

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L46715):**

  ```lm2
  document\hdf5\hdf5\H5Tset_pad(input_type_id input_lsb input_msb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tpad.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=en#line-72)

  Source: [H5Tpad.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpad.c#L62) · [H5Tpublic.h:2840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2840)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_492f7dc636809e9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L55465)

  H5Tset_precision() sets the precision of an atomic datatype. The precision is the number of significant bits which, unless padding is present, is 8 times larger than the value returned by H5Tget_size().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L55465):**

  ```lm2
  document\hdf5\hdf5\H5Tset_precision(input_type_id input_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tprecis.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=en#line-120)

  Source: [H5Tprecis.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tprecis.c#L97) · [H5Tpublic.h:2770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f6dbb04b9c86811c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L46730)

  H5Tset_sign() sets the sign property for an integer type: \sign_prop

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L46730):**

  ```lm2
  document\hdf5\hdf5\H5Tset_sign(input_type_id input_sign)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfixed.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=en#line-98)

  Source: [H5Tfixed.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfixed.c#L88) · [H5Tpublic.h:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2859)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7f98079849508380).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L55479)

  H5Tset_size() sets the total size, `size`, in bytes, for a datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L55479):**

  ```lm2
  document\hdf5\hdf5\H5Tset_size(input_type_id input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3092)

  Source: [H5T.c:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3070) · [H5Tpublic.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64f4825519d26d70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L46745)

  H5Tset_strpad() defines the type of padding used for a string datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L46745):**

  ```lm2
  document\hdf5\hdf5\H5Tset_strpad(input_type_id input_strpad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tstrpad.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=en#line-88)

  Source: [H5Tstrpad.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tstrpad.c#L65) · [H5Tpublic.h:3002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c768ec7712a6fbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L47554)

  H5Tset_tag() tags an opaque datatype `type` with a descriptive ASCII identifier, `tag.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L47554):**

  ```lm2
  document\hdf5\hdf5\H5Tset_tag(input_type input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Topaque.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=en#line-36)

  Source: [H5Topaque.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Topaque.c#L26) · [H5Tpublic.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2033)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_77cce7978304ee44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Creating, naming and converting types

| Arguments | Meaning and use |
| --- | --- |
| `loc_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id`, `base_id`, `member_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `lcpl_id`, `plist_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `func` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `size`, `offset` | Datatype size, precision and field layout: sign/exponent/mantissa positions and sizes, byte order and string settings. Get reads a type setting; set changes it. |
| `name`, `ndims`, `dim`, `member_id`, `parent_id`, `value` | Array-type dimensions, compound member index/name or enum name/value. Two type IDs identify types to compare. |
| `src_id`, `dst_id`, `pers`, `func`, `nelmts`, `buf`, `background`, `pcdata` | Source/destination conversion types, element count and mutable buffer. Background supplies auxiliary storage; func/pcdata identifies a registered converter and its state. |

- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52050)

  H5Tarray_create1() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.

  **Result:** \hid_t{array datatype}

  **Call shape [`H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52050):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create1(input_base_id input_ndims input_dim input_perm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tarray.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-309)

  Source: [H5Tpublic.h:3230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3230) · [H5Tpublic.h:3265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e6ce748c51d49c5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L56338)

  H5Tarray_create2() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.

  **Result:** \hid_t{array datatype}

  **Call shape [`H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L56338):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create2(input_base_id input_ndims input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tarray.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-81)

  Source: [H5Tpublic.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1944) · [H5Tpublic.h:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1968)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a77ce635069ed867).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L43129)

  ------------------------------------------------------------------------- Function: H5Tclose

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L43129):**

  ```lm2
  document\hdf5\hdf5\H5Tclose(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2671)

  Source: [H5T.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2661) · [H5Tpublic.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4001680d6069497).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45014)

  ------------------------------------------------------------------------- Function: H5Tclose_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45014):**

  ```lm2
  document\hdf5\hdf5\H5Tclose_async(input_app_file input_app_func input_app_line input_type_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2702)

  Source: [H5T.c:2692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2692) · [H5Tpublic.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_508b77be9f08a5ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L49390)

  H5Tcommit1() commits the transient datatype (not immutable) to a file, turning it into a named datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L49390):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit1(input_loc_id input_name input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tdeprec.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-92)

  Source: [H5Tdeprec.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L79) · [H5Tpublic.h:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_144b479d3b59a469).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L49676)

  H5Tcommit2() saves a transient datatype as an immutable committed datatype in a file. The datatype specified by `dtype_id` is committed to the file with the name name at the location specified by `loc_id` and with the datatype creation and access property lists `tcpl_id` and `tapl_id`, respectively.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L49676):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit2(input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-160)

  Source: [H5Tcommit.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L149) · [H5Tpublic.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b3bf0e8f7a02355b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L42305)

  H5Tcommit_anon() explicitly includes property lists, which provides for greater control of the creation process and of the properties of the new named datatype. H5Tcommit() always uses default properties. H5Tcommit_anon() neither provides the new named datatype's name nor links it into the HDF5 file structure; those actions must be performed separately through a call to H5Olink(), which offers greater control over linking.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L42305):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_anon(input_loc_id input_type_id input_tcpl_id input_tapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-309)

  Source: [H5Tcommit.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L292) · [H5Tpublic.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5662eefbfbafdf04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L44344)

  ------------------------------------------------------------------------- Function: H5Tcommit_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L44344):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-185)

  Source: [H5Tcommit.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L175) · [H5Tpublic.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1479)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_022f5538c7d4ba7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L43172)

  1.8.0 Fortran API was added

  **Result:** true/false/Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L43172):**

  ```lm2
  document\hdf5\hdf5\H5Tcommitted(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-568)

  Source: [H5Tcommit.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L558) · [H5Tpublic.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1606)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_484bdc346bc87c05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L51526)

  -------------------------------------------------------------------------- H5Tconvert() converts `nelmts` elements from a source datatype, specified by `src_id`, to a destination datatype, `dst_id.` The source elements are packed in `buf` and on return the destination elements will be packed in `buf.` That is, the conversion is performed in place.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L51526):**

  ```lm2
  document\hdf5\hdf5\H5Tconvert(input_src_id input_dst_id input_nelmts input_buf input_background input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3721)

  Source: [H5T.c:3700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3700) · [H5Tpublic.h:3035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3035)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5aab4e8865f5d8fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L43020)

  ------------------------------------------------------------------------- Function: H5Tcopy

  **Result:** Success:    The ID of a new datatype

  Failure:    H5I_INVALID_HID

  Note:        The returned type is always transient and unlocked. If the
  TYPE_ID argument is a dataset instead of a datatype then
  this function returns a transient, modifiable datatype
  which is a copy of the dataset's datatype.

  -------------------------------------------------------------------------

  **Call shape [`H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L43020):**

  ```lm2
  document\hdf5\hdf5\H5Tcopy(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2575)

  Source: [H5T.c:2556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2556) · [H5Tpublic.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1339)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_472001ced27346b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L43512)

  H5Tcreate() creates a new datatype of the specified class with the specified number of bytes. This function is used only with the following datatype classes: - #H5T_COMPOUND - #H5T_OPAQUE - #H5T_ENUM - #H5T_STRING

  **Result:** \hid_t{datatype}

  Success:    A new type identifier.

  Failure:    Negative

  Errors:
  ARGS      BADVALUE    Invalid size.
  DATATYPE  CANTINIT    Can't create type.
  DATATYPE  CANTREGISTER    Can't register datatype ID.

  -------------------------------------------------------------------------

  **Call shape [`H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L43512):**

  ```lm2
  document\hdf5\hdf5\H5Tcreate(input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2533)

  Source: [H5T.c:2515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2515) · [H5Tpublic.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e448afc3841faee2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L41611)

  H5Tenum_create() creates a new enumeration datatype based on the specified base datatype, dtype_id, which must be an integer datatype.

  **Result:** \hid_t{enumeration datatype}

  Success:	ID of new enumeration data type

  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L41611):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_create(input_base_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tenum.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-43)

  Source: [H5Tenum.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tenum.c#L30) · [H5Tpublic.h:1798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1798)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bc7c4fba3113347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L49231)

  H5Tenum_insert() inserts a new enumeration datatype member into an enumeration datatype.

  **Result:** \herr_t

  Success:	non-negative

  Failure:	negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L49231):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_insert(input_type input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tenum.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-120)

  Source: [H5Tenum.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tenum.c#L103) · [H5Tpublic.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1820)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2a28f77d5b4e27a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L51500)

  H5Tfind() finds a conversion function that can handle a conversion from type `src_id` to type `dst_id.` The `pcdata` argument is a pointer to a pointer to type conversion data which was created and initialized by the soft type conversion function of this path when the conversion function was installed on the path.

  **Result:** Returns a pointer to a suitable conversion function if successful.
  Otherwise returns NULL.

  **Call shape [`H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L51500):**

  ```lm2
  document\hdf5\hdf5\H5Tfind(input_src_id input_dst_id input_pcdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3636)

  Source: [H5Tdevelop.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L174) · [H5Tdevelop.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef2f61dd6a89bff7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L50577)

  H5Tinsert() adds another member to the compound datatype, specified type_id.

  **Result:** \herr_t

  Success:	Non-negative, the PARENT_ID compound data
  type is modified to include a copy of the
  member type MEMBER_ID.

  Failure:	Negative

  Errors:

  -------------------------------------------------------------------------

  **Call shape [`H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L50577):**

  ```lm2
  document\hdf5\hdf5\H5Tinsert(input_parent_id input_name input_offset input_member_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcompound.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-317)

  Source: [H5Tcompound.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L297) · [H5Tpublic.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1904eaf9327c1d2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L43145)

  ------------------------------------------------------------------------- Function: H5Tlock

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L43145):**

  ```lm2
  document\hdf5\hdf5\H5Tlock(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2799)

  Source: [H5T.c:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2783) · [H5Tpublic.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b24512258d1a5d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L47357)

  H5Topen1() opens a named datatype at the location specified by loc_id and returns an identifier for the datatype. `loc_id` can be either a file or group identifier. The identifier should eventually be closed by calling H5Tclose() to release resources.

  **Result:** \herr_t

  Success:	Object ID of the named datatype.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L47357):**

  ```lm2
  document\hdf5\hdf5\H5Topen1(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tdeprec.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-154)

  Source: [H5Tdeprec.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L140) · [H5Tpublic.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24e3dd1234dd282d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L49374)

  -------------------------------------------------------------------------- H5Topen2() opens a committed datatype at the location specified by `loc_id` and returns an identifier for the datatype. \p loc_id is either a file or group identifier. The identifier should eventually be closed by calling H5Tclose() to release resources.

  **Result:** \hid_t{datatype}

  Success:    Object ID of the named datatype

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L49374):**

  ```lm2
  document\hdf5\hdf5\H5Topen2(input_loc_id input_name input_tapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-680)

  Source: [H5Tcommit.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L667) · [H5Tpublic.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1495)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d15abcf0ce33dd57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L44572)

  ------------------------------------------------------------------------- Function: H5Topen_async

  **Result:** Success:    Object ID of the named datatype

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L44572):**

  ```lm2
  document\hdf5\hdf5\H5Topen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_tapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-706)

  Source: [H5Tcommit.c:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L694) · [H5Tpublic.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1519)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63cd2072268c256e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L43153)

  ------------------------------------------------------------------------- Function: H5Tpack

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L43153):**

  ```lm2
  document\hdf5\hdf5\H5Tpack(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcompound.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-357)

  Source: [H5Tcompound.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L346) · [H5Tpublic.h:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1780)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f0b4ffc4b1f51a1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L43537)

  H5Tregister() registers a hard or soft conversion function for a datatype conversion path. The parameter `pers` indicates whether a conversion function is hard (#H5T_PERS_HARD) or soft (#H5T_PERS_SOFT). User-defined functions employing compiler casting are designated as \Emph{hard}; other user-defined conversion functions registered with the HDF5 library (with H5Tregister() ) are designated as \Emph{soft}. The HDF5 library also has its own hard and soft conversion functions.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L43537):**

  ```lm2
  document\hdf5\hdf5\H5Tregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3459)

  Source: [H5T.c:3442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3442) · [H5Tdevelop.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b068f060dfbf4898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L43551)

  H5Tunregister() removes a conversion function matching criteria such as soft or hard conversion, source and destination types, and the conversion function.

  **Result:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L43551):**

  ```lm2
  document\hdf5\hdf5\H5Tunregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3600)

  Source: [H5T.c:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3586) · [H5Tdevelop.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f418269c2e6bc7cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L41619)

  ------------------------------------------------------------------------- Function: H5Tvlen_create

  **Result:** Success:    ID of new VL datatype
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L41619):**

  ```lm2
  document\hdf5\hdf5\H5Tvlen_create(input_base_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tvlen.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tvlen.c&lang=en#line-139)

  Source: [H5Tvlen.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tvlen.c#L127) · [H5Tpublic.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1463ac2e3791495a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Type size, structure and properties

| Arguments | Meaning and use |
| --- | --- |
| `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dims`, `space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `plist_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `size`, `spos`, `epos`, `esize`, `mpos`, `msize` | Datatype size, precision and field layout: sign/exponent/mantissa positions and sizes, byte order and string settings. Get reads a type setting; set changes it. |
| `membno`, `name`, `value`, `dims`, `type1_id`, `type2_id` | Array-type dimensions, compound member index/name or enum name/value. Two type IDs identify types to compare. |

- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L42868)

  ------------------------------------------------------------------------- Function: H5Tcompiler_conv

  **Result:** true:           hard conversion.
  false:          soft conversion.
  FAIL:           failed.

  -------------------------------------------------------------------------

  **Call shape [`H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L42868):**

  ```lm2
  document\hdf5\hdf5\H5Tcompiler_conv(input_src_id input_dst_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3680)

  Source: [H5T.c:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3665) · [H5Tdevelop.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f03f74fe27735cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L41632)

  ------------------------------------------------------------------------- Function: H5Tcomplex_create

  **Result:** Success:    ID of new complex number datatype
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L41632):**

  ```lm2
  document\hdf5\hdf5\H5Tcomplex_create(input_base_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcomplex.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcomplex.c&lang=en#line-76)

  Source: [H5Tcomplex.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcomplex.c#L64) · [H5Tpublic.h:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2006)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35547b0743645c3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L41482)

  H5Tdecode1() Given an object description of datatype in binary in a buffer, H5Tdecode() reconstructs the HDF5 datatype object and returns a new object handle for it. The binary description of the object is encoded by H5Tencode(). User is responsible for passing in the right buffer.

  **Result:** \hid_t{datatype}

  Success:    datatype ID(non-negative)

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L41482):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode1(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tdeprec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-208)

  Source: [H5Tdeprec.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L193) · [H5Tpublic.h:3130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e31ee69049adc3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L45795)

  H5Tdecode2() Given an object description of datatype in binary in a buffer, H5Tdecode2() reconstructs the HDF5 datatype object and returns a new object handle for it. The binary description of the object is encoded by H5Tencode(). User is responsible for passing in the right buffer.

  **Result:** \hid_t{datatype}

  Success:    datatype ID(non-negative)

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L45795):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode2(input_buf input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3846)

  Source: [H5T.c:3833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3833) · [H5Tpublic.h:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1663)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_48c6cf05e3aa95a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L46585)

  H5Tdetect_class() determines whether the datatype specified in type_id contains any datatypes of the datatype class specified in `dtype_class.`

  **Result:** \htri_t

  true (1) or false (0) on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L46585):**

  ```lm2
  document\hdf5\hdf5\H5Tdetect_class(input_type_id input_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2895)

  Source: [H5T.c:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2884) · [H5Tpublic.h:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c93efa6b341fa86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L53275)

  H5Tencode() Given datatype identifier, H5Tencode() converts a datatype description into binary form in a buffer. Using this binary form in the buffer, a datatype object can be reconstructed using H5Tdecode() to return a new object handle (`hid_t`) for this datatype.

  **Result:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L53275):**

  ```lm2
  document\hdf5\hdf5\H5Tencode(input_obj_id input_buf input_nalloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3812)

  Source: [H5T.c:3799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3799) · [H5Tpublic.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1629)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_358340569b5b59ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L50845)

  H5Tenum_nameof() finds the symbol name that corresponds to the specified `value` of the enumeration datatype `type.`

  **Result:** Returns a non-negative value if successful. Otherwise returns a
  negative value

  **Call shape [`H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L50845):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_nameof(input_type input_value input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tenum.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-284)

  Source: [H5Tpublic.h:1851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1851) · [H5Tpublic.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1876)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_092b29263296fde0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50077)

  H5Tenum_valueof() finds the value that corresponds to the specified name of the enumeration datatype `dtype_id.`

  **Result:** \herr_t

  **Call shape [`H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50077):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_valueof(input_type input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tenum.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-414)

  Source: [H5Tpublic.h:1877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1877) · [H5Tpublic.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1903)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a391dfc89a81932).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L43006)

  ------------------------------------------------------------------------- Function: H5Tequal

  **Result:** Success:    true if equal, false if unequal

  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L43006):**

  ```lm2
  document\hdf5\hdf5\H5Tequal(input_type1_id input_type2_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2763)

  Source: [H5T.c:2751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2751) · [H5Tpublic.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a13052c6caa1711).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L43137)

  type_id to be immediately flushed to disk without removing the data from the cache.

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L43137):**

  ```lm2
  document\hdf5\hdf5\H5Tflush(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-818)

  Source: [H5Tcommit.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L808) · [H5Tpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1689)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c20a3a088079b14d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L51877)

  H5Tget_array_dims1() returns the sizes of the dimensions and the dimension permutations of the specified array datatype object.

  **Result:** Returns the non-negative number of dimensions of the array type
  if successful; otherwise, returns a negative value.

  **Call shape [`H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L51877):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims1(input_type_id input_dims input_perm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tarray.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-357)

  Source: [H5Tpublic.h:3267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3267) · [H5Tpublic.h:3294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cb4dacd1105d9076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L51804)

  H5Tget_array_dims2() returns the sizes of the dimensions of the specified array datatype object in the array `dims.`

  **Result:** Returns the non-negative number of dimensions of the array type
  if successful; otherwise returns a negative value.

  **Call shape [`H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L51804):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims2(input_type_id input_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tarray.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-240)

  Source: [H5Tpublic.h:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1986) · [H5Tpublic.h:2003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2003)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c0ae1644858d651).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L43193)

  ------------------------------------------------------------------------- Function: H5Tget_array_ndims

  **Result:** Success:	Number of dimensions of the array datatype
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L43193):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_ndims(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tarray.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-186)

  Source: [H5Tarray.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tarray.c#L175) · [H5Tpublic.h:1969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1969)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc115e02a1c53842).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L43041)

  this H5T_class_t_snip

  **Result:** Success:    One of the non-negative datatype class constants.

  Failure:    H5T_NO_CLASS (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L43041):**

  ```lm2
  document\hdf5\hdf5\H5Tget_class(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2831)

  Source: [H5T.c:2819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2819) · [H5Tpublic.h:2102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b6feeda551dfd02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L43029)

  ------------------------------------------------------------------------- Function: H5Tget_create_plist

  **Result:** Success:    ID for a copy of the datatype creation
  property list.  The property list ID should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L43029):**

  ```lm2
  document\hdf5\hdf5\H5Tget_create_plist(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-758)

  Source: [H5Tcommit.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L741) · [H5Tpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edbce227a796797a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L43053)

  ------------------------------------------------------------------------- Function: H5Tget_cset

  **Result:** Success:	The character set of a string type.

  Failure:	H5T_CSET_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L43053):**

  ```lm2
  document\hdf5\hdf5\H5Tget_cset(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcset.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=en#line-39)

  Source: [H5Tcset.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcset.c#L25) · [H5Tpublic.h:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2551)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_10146c137cd71b0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L43220)

  ------------------------------------------------------------------------- Function: H5Tget_ebias

  **Result:** Success:	The bias

  Failure:	0

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L43220):**

  ```lm2
  document\hdf5\hdf5\H5Tget_ebias(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-145)

  Source: [H5Tfloat.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L133) · [H5Tpublic.h:2318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85efabddef1e9438).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L54838)

  H5Tget_fields() retrieves information about the locations of the various bit fields of a floating point datatype. The field positions are bit positions in the significant region of the datatype. Bits are numbered with the least significant bit number zero. Any (or even all) of the arguments can be null pointers.

  **Result:** \herr_t

  **Call shape [`H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L54838):**

  ```lm2
  document\hdf5\hdf5\H5Tget_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-43)

  Source: [H5Tpublic.h:2293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2293) · [H5Tpublic.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2316)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25a830f5de3c555a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L43093)

  this H5T_pad_t_snip

  **Result:** Success:	The internal padding type.

  Failure:	H5T_PAD_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L43093):**

  ```lm2
  document\hdf5\hdf5\H5Tget_inpad(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-288)

  Source: [H5Tfloat.c:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L273) · [H5Tpublic.h:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f61c220dbce8d78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56180)

  Given a compound datatype, `dtype_id`, H5Tget_member_class() returns the datatype class of the member specified by `member_no.`

  **Result:** Returns the datatype class, a non-negative value, if successful;
  otherwise returns a negative value.

  Success: Non-negative

  Failure: H5T_NO_CLASS

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56180):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_class(input_type_id input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcompound.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-143)

  Source: [H5Tcompound.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L131) · [H5Tpublic.h:2482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2482)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a04afbc51d55cdff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L47540)

  H5Tget_member_index() retrieves the index of a field of a compound datatype or an element of an enumeration datatype.

  **Result:** \herr_t

  Success:        index of the member if exists.
  Failure:        -1.

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L47540):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_index(input_type_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfields.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-199)

  Source: [H5Tfields.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L185) · [H5Tpublic.h:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2436)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bf51447be4ce741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56196)

  H5Tget_member_name() retrieves the name of a field of a compound datatype or an element of an enumeration datatype.

  **Result:** Returns a valid pointer to a string allocated with malloc() if
  successful; otherwise returns NULL.

  Success:	Ptr to a string allocated with malloc().  The
  caller is responsible for freeing the string.

  Failure:	NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56196):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_name(input_type_id input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfields.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-110)

  Source: [H5Tfields.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L94) · [H5Tpublic.h:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2409)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7935e1bc00c68861).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56212)

  H5Tget_member_offset() retrieves the byte offset of the beginning of a field within a compound datatype with respect to the beginning of the compound datatype datum.

  **Result:** Returns the byte offset of the field if successful; otherwise
  returns 0 (zero).

  Success:	Byte offset.

  Failure:	Zero. Zero is a valid offset, but this
  function will fail only if a call to
  H5Tget_member_dims() fails with the same
  arguments.

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56212):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_offset(input_type_id input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcompound.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-84)

  Source: [H5Tcompound.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L68) · [H5Tpublic.h:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2458)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bda2dd8fda275ad5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56164)

  H5Tget_member_type() returns the datatype of the specified member. The caller should invoke H5Tclose() to release resources associated with the type.

  **Result:** Returns the identifier of a copy of the datatype of the field if
  successful; otherwise returns a negative value.

  Success:	An OID of a copy of the member datatype;
  modifying the returned datatype does not
  modify the member type.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56164):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_type(input_type_id input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcompound.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-181)

  Source: [H5Tcompound.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L165) · [H5Tpublic.h:2503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b53131081b34ca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L56395)

  H5Tget_member_value() returns the value of the enumeration datatype member `member_no.`

  **Result:** \herr_t

  **Call shape [`H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L56395):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_value(input_type_id input_membno input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tenum.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-218)

  Source: [H5Tpublic.h:2524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2524) · [H5Tpublic.h:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2550)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9075d49807c4f6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L46648)

  H5Tget_native_type() returns the equivalent native datatype identifier for the datatype specified by `type_id.`

  **Result:** \hid_t{native datatype}

  Success:        Returns the native data type if successful.

  Failure:        negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L46648):**

  ```lm2
  document\hdf5\hdf5\H5Tget_native_type(input_type_id input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tnative.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tnative.c&lang=en#line-71)

  Source: [H5Tnative.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tnative.c#L38) · [H5Tpublic.h:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2592)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b01036661505c623).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L43201)

  ------------------------------------------------------------------------- Function: H5Tget_nmembers

  **Result:** Success:	Number of members defined in the datatype.

  Failure:	Negative

  Errors:

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L43201):**

  ```lm2
  document\hdf5\hdf5\H5Tget_nmembers(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfields.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-41)

  Source: [H5Tfields.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L26) · [H5Tpublic.h:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2392)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b1176765c8b6a925).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L43065)

  ------------------------------------------------------------------------- Function: H5Tget_norm

  **Result:** Success:	Normalization ID

  Failure:	H5T_NORM_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L43065):**

  ```lm2
  document\hdf5\hdf5\H5Tget_norm(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfloat.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-214)

  Source: [H5Tfloat.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L201) · [H5Tpublic.h:2351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5e85b3995bb4d8af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L43209)

  ------------------------------------------------------------------------- Function: H5Tget_offset

  **Result:** Success:	The offset (non-negative)
  Failure:	Negative

  -------------------------------------------------------------------------

  **Upstream example:**

  ```unparsed
           0:  [ pad]  [0x11]  [0x22]  [ pad]
           1:  [ pad]  [0x22]  [0x11]  [ pad]
           2:  [0x11]  [ pad]  [ pad]  [0x22]
           3:  [0x22]  [ pad]  [ pad]  [0x11]
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L43209):**

  ```lm2
  document\hdf5\hdf5\H5Tget_offset(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Toffset.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=en#line-55)

  Source: [H5Toffset.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Toffset.c#L28) · [H5Tpublic.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2228)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1440fa20857b55e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L43081)

  this H5T_order_t_snip Members of a compound datatype need not have the same byte order. If members of a compound datatype have more than one of little endian, big endian, or VAX byte order, H5Tget_order() will return #H5T_ORDER_MIXED for the compound datatype. A byte order of #H5T_ORDER_NONE will, however, be ignored; for example, if one or more members of a compound datatype have byte order #H5T_ORDER_NONE but all other members have byte order #H5T_ORDER_LE, H5Tget_order() will return #H5T_ORDER_LE for the compound datatype.

  **Result:** Success:	A byte order constant.  If the type is compound
  and its members have mixed orders, this function
  returns H5T_ORDER_MIXED.
  Failure:	H5T_ORDER_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L43081):**

  ```lm2
  document\hdf5\hdf5\H5Tget_order(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Torder.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=en#line-78)

  Source: [H5Torder.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Torder.c#L65) · [H5Tpublic.h:2182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_13854c1dd2f42d39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53205)

  H5Tget_pad() retrieves the padding type of the least and most-significant bit padding. Valid padding types are: this H5T_pad_t_snip

  **Result:** \herr_t

  **Call shape [`H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53205):**

  ```lm2
  document\hdf5\hdf5\H5Tget_pad(input_type_id input_lsb input_msb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tpad.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=en#line-37)

  Source: [H5Tpublic.h:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2257) · [H5Tpublic.h:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2275)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53a9abaa45f079b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L43228)

  ------------------------------------------------------------------------- Function: H5Tget_precision

  **Result:** Success:	Number of significant bits

  Failure:	0 (all atomic types have at least one
  significant bit)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L43228):**

  ```lm2
  document\hdf5\hdf5\H5Tget_precision(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tprecis.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=en#line-44)

  Source: [H5Tprecis.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tprecis.c#L28) · [H5Tpublic.h:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2208)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9f6b71d4198459e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L43105)

  this H5T_sign_t_snip

  **Result:** Success:    The sign type.
  Failure:    H5T_SGN_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L43105):**

  ```lm2
  document\hdf5\hdf5\H5Tget_sign(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tfixed.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=en#line-36)

  Source: [H5Tfixed.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfixed.c#L25) · [H5Tpublic.h:2276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f3f9ed39c2c1cdee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L43240)

  For atomic datatypes, array datatypes, compound datatypes, and other datatypes of a constant size, the returned value is the size of the actual datatype in bytes. For variable-length string datatypes the returned value is the size of the pointer to the actual string, or `sizeof`(\c char `*`). This function does not return the size of actual variable-length string data. For variable-length sequence datatypes (see H5Tvlen_create()), the returned value is the size of the `hvl_t` struct, or \c sizeof(`hvl_t`). The `hvl_t` struct contains a pointer to the actual data and a size value. This function does not return the size of actual variable-length sequence data.

  **Result:** Success:    Size of the datatype in bytes.     The size of
  datatype is the size of an instance of that
  datatype.

  Failure:    0 (valid datatypes are never zero size)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L43240):**

  ```lm2
  document\hdf5\hdf5\H5Tget_size(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3052)

  Source: [H5T.c:3038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3038) · [H5Tpublic.h:2153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_95c876bbc59e84bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L43117)

  ------------------------------------------------------------------------- Function: H5Tget_strpad

  **Result:** Success:	The character set of a string type.

  Failure:	H5T_STR_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L43117):**

  ```lm2
  document\hdf5\hdf5\H5Tget_strpad(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tstrpad.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=en#line-40)

  Source: [H5Tstrpad.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tstrpad.c#L25) · [H5Tpublic.h:2371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2371)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20bba8a22f95efda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L42992)

  type_id is derived. In the case of an enumeration type, the return value is an integer type.

  **Result:** Success:    Type ID for base datatype.

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L42992):**

  ```lm2
  document\hdf5\hdf5\H5Tget_super(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3136)

  Source: [H5T.c:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3123) · [H5Tpublic.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2081)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8acd4fee6ada67e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L43252)

  type.

  **Result:** A pointer to an allocated string. The caller should free
  the string. NULL is returned for errors.

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L43252):**

  ```lm2
  document\hdf5\hdf5\H5Tget_tag(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Topaque.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=en#line-76)

  Source: [H5Topaque.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Topaque.c#L65) · [H5Tpublic.h:2059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2059)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca27e6028bfa70e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L43181)

  a positive value if the specified datatype is a variable-length string 0 if the specified datatype is not a variable-length string a negative value when the function fails

  **Result:** true (1) or false (0) on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L43181):**

  ```lm2
  document\hdf5\hdf5\H5Tis_variable_str(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3002)

  Source: [H5T.c:2992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2992) · [H5Tpublic.h:2569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2569)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be2e41bb736999dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L51259)

  H5Treclaim() reclaims memory buffers created to store VL datatypes. It only frees the variable length data in the selection defined in the dataspace specified by `space_id.` The dataset transfer property list `plist_id` is required to find the correct allocation and/or free methods for the variable-length data in the buffer.

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L51259):**

  ```lm2
  document\hdf5\hdf5\H5Treclaim(input_type_id input_space_id input_plist_id input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5T.c:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3765)

  Source: [H5T.c:3752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3752) · [H5Tpublic.h:3079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3079)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3945f9c857017e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L43161)

  ------------------------------------------------------------------------- Function: H5Trefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L43161):**

  ```lm2
  document\hdf5\hdf5\H5Trefresh(input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Tcommit.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-861)

  Source: [H5Tcommit.c:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L851) · [H5Tpublic.h:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1728)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_540f73d2656ec759).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
