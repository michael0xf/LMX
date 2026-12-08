# Files and drivers

Files and drivers — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39436) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-files"></a>
## Files and drivers

Open or create a file, perform operations, then close it. A VFD implements physical data access; VOL connects the HDF5 object interface to a selected storage implementation.

### Open files and their properties

| Arguments | Meaning and use |
| --- | --- |
| `file_id`, `obj_id`, `loc_id`, `object_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `filename`, `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `fapl_id`, `fcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `flags`, `scope`, `file_info`, `config_ptr`, `intent`, `buf_ptr`, `buf_len` | Open/flush mode, file information and cache settings. A file-image buffer is accompanied by its length. |

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L41996)

  ------------------------------------------------------------------------- Function: H5Fclear_elink_file_cache

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L41996):**

  ```lm2
  document\hdf5\hdf5\H5Fclear_elink_file_cache(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2194)

  Source: [H5F.c:2182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2182) · [H5Fpublic.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b44b6325e8a2c0d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L42004)

  file_id) by flushing all data to storage.

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L42004):**

  ```lm2
  document\hdf5\hdf5\H5Fclose(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1027)

  Source: [H5F.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1012) · [H5Fpublic.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0179c80ef62e70c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L44859)

  ------------------------------------------------------------------------- Function: H5Fclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L44859):**

  ```lm2
  document\hdf5\hdf5\H5Fclose_async(input_app_file input_app_func input_app_line input_file_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1057)

  Source: [H5F.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1047) · [H5Fpublic.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L658)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5aa970d2990ba3d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L45686)

  H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.

  **Result:** \hid_t{file}

  Success:    A file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L45686):**

  ```lm2
  document\hdf5\hdf5\H5Fcreate(input_filename input_flags input_fcpl_id input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-638)

  Source: [H5F.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L612) · [H5Fpublic.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5e10402092aaacd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L43798)

  ------------------------------------------------------------------------- Function: H5Fcreate_async

  **Result:** Success:    A file ID
  Failure:    H5I_INVALID_HID
  -------------------------------------------------------------------------

  **Call shape [`H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L43798):**

  ```lm2
  document\hdf5\hdf5\H5Fcreate_async(input_app_file input_app_func input_app_line input_filename input_flags input_fcpl_id input_fapl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-673)

  Source: [H5F.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L661) · [H5Fpublic.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90c3074b6fc58128).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L46225)

  H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L46225):**

  ```lm2
  document\hdf5\hdf5\H5Fflush(input_object_id input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-957)

  Source: [H5F.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L945) · [H5Fpublic.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bf28aff92288c49d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L43824)

  ------------------------------------------------------------------------- Function: H5Fflush_async

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L43824):**

  ```lm2
  document\hdf5\hdf5\H5Fflush_async(input_app_file input_app_func input_app_line input_object_id input_scope input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-982)

  Source: [H5F.c:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L971) · [H5Fpublic.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_095c461150917489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41954)

  Internal API routines

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41954):**

  ```lm2
  document\hdf5\hdf5\H5Fformat_convert(input_fid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2447)

  Source: [H5F.c:2435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2435) · [H5Fpublic.h:1875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1875)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f21d069568a1b6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L41966)

  ------------------------------------------------------------------------- Function: H5Fget_access_plist

  **Result:** Success:    Object ID for a copy of the file access
  property list.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L41966):**

  ```lm2
  document\hdf5\hdf5\H5Fget_access_plist(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-152)

  Source: [H5F.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L133) · [H5Fpublic.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_54b1e1963ed19e3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41974)

  ------------------------------------------------------------------------- Function: H5Fget_create_plist

  **Result:** Success:    Object ID for a copy of the file creation
  property list.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41974):**

  ```lm2
  document\hdf5\hdf5\H5Fget_create_plist(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-106)

  Source: [H5F.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L91) · [H5Fpublic.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4ac45640f56b4e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54252)

  H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier \p file_id. This setting is used to inform the library to create minimized dataset object headers when `true.`

  **Result:** \herr_t

  **Call shape [`H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54252):**

  ```lm2
  document\hdf5\hdf5\H5Fget_dset_no_attrs_hint(input_file_id input_minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2683)

  Source: [H5Fpublic.h:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1728) · [H5Fpublic.h:1750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96dfa0f0d2d037a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L53857)

  H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.

  **Result:** \herr_t

  **Call shape [`H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L53857):**

  ```lm2
  document\hdf5\hdf5\H5Fget_eoa(input_file_id input_eoa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2606)

  Source: [H5Fpublic.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L999) · [H5Fpublic.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1015)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1ebf2a970d08f18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53368)

  H5Fget_file_image() retrieves a copy of the image of an existing, open file. This routine can be used with files opened using the SEC2 (or POSIX), STDIO, and Core (or Memory) virtual file drivers (VFDs).

  **Result:** ssize_t

  **Call shape [`H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53368):**

  ```lm2
  document\hdf5\hdf5\H5Fget_file_image(input_file_id input_buf_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1725)

  Source: [H5Fpublic.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1035) · [H5Fpublic.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1084)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb92882fddcbd555).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L55309)

  H5Fget_fileno() retrieves a file number for a file specified by the file identifier `file_id` and the pointer `fnumber` to the file number.

  **Result:** \herr_t

  **Call shape [`H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L55309):**

  ```lm2
  document\hdf5\hdf5\H5Fget_fileno(input_file_id input_fileno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1579)

  Source: [H5Fpublic.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L771) · [H5Fpublic.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L795)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b5991f02a95d264).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L53971)

  H5Fget_filesize() returns the size of the HDF5 file specified by file_id.

  **Result:** \herr_t

  **Call shape [`H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L53971):**

  ```lm2
  document\hdf5\hdf5\H5Fget_filesize(input_file_id input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1659)

  Source: [H5Fpublic.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L977) · [H5Fpublic.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L998)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1c158e948175af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L46209)

  H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id. If type is #H5FD_MEM_DEFAULT, this routine retrieves free-space section information for all the free-space managers in the file.

  **Result:** Returns the number of free-space sections for the specified
  free-space manager in the file; otherwise returns a negative value.

  **Call shape [`H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L46209):**

  ```lm2
  document\hdf5\hdf5\H5Fget_free_sections(input_file_id input_type input_nsects input_sect_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2147)

  Source: [H5Fpublic.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1416) · [H5Fpublic.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1463)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6d0414ea3de0a5f3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L42060)

  ------------------------------------------------------------------------- Function: H5Fget_freespace

  **Result:** Success:    Amount of free space for type
  Failure:    -1
  -------------------------------------------------------------------------

  **Call shape [`H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L42060):**

  ```lm2
  document\hdf5\hdf5\H5Fget_freespace(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1617)

  Source: [H5F.c:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1607) · [H5Fpublic.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L953)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7c1eedb96395364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L52963)

  H5Fget_info1() returns global information for the file associated with the object identifier `obj_id` in the H5F_info1_t `struct` named `file_info.`

  **Result:** \herr_t

  **Call shape [`H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L52963):**

  ```lm2
  document\hdf5\hdf5\H5Fget_info1(input_obj_id input_file_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Fdeprec.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-86)

  Source: [H5Fpublic.h:1926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1926) · [H5Fpublic.h:1967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_978780a7ee6f913d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L52979)

  H5Fget_info2() returns global information for the file associated with the object identifier `obj_id` in the H5F_info2_t `struct` named `file_info.`

  **Result:** \herr_t

  **Call shape [`H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L52979):**

  ```lm2
  document\hdf5\hdf5\H5Fget_info2(input_obj_id input_file_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2055)

  Source: [H5Fpublic.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1253) · [H5Fpublic.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f31808ec218a2b06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L54907)

  Given the identifier of an open file, `file_id`, H5Fget_intent() retrieves the intended access mode" flag passed with H5Fopen() when the file was opened.

  **Result:** \herr_t

  **Call shape [`H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L54907):**

  ```lm2
  document\hdf5\hdf5\H5Fget_intent(input_file_id input_intent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1540)

  Source: [H5Fpublic.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L744) · [H5Fpublic.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_293099838c7f0f79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52397)

  H5AC-cache-config-t "here". H5Fget_mdc_config() loads the current metadata cache configuration into the instance of H5AC_cache_config_t pointed to by the `config_ptr` parameter.\n The fields of the H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52397):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_config(input_file_id input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1772)

  Source: [H5Fpublic.h:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1085) · [H5Fpublic.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b17ea7bb213051c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L53825)

  hit_rate_ptr is undefined if the API call fails H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate {(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset. If the cache has not been accessed since the last time the hit rate stats were reset, the hit rate is defined to be 0.0.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L53825):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_hit_rate(input_file_id input_hit_rate_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1853)

  Source: [H5Fpublic.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1132) · [H5Fpublic.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1157)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0732832a0de3447a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L53873)

  H5Fget_mdc_image_info() returns information about a cache image if it exists.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L53873):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_image_info(input_file_id input_image_addr input_image_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2567)

  Source: [H5Fpublic.h:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1697) · [H5Fpublic.h:1727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1727)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a83e1f550ec89891).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L54443)

  The metadata cache is a central part of the HDF5 library through which all \Emph{file metadata} reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L54443):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_logging_status(input_file_id input_is_enabled input_is_currently_logging)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2364)

  Source: [H5Fpublic.h:1609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1609) · [H5Fpublic.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21a02e824fb35fe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L54814)

  H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters. If any pointer parameter is NULL, the associated data is not returned.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L54814):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_size(input_file_id input_max_size_ptr input_min_clean_size_ptr input_cur_size_ptr input_cur_num_entries_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1895)

  Source: [H5Fpublic.h:1158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1158) · [H5Fpublic.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1190)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5561c4998af8dfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L53012)

  \Bold{Failure Modes:} When the input identifier is not a file identifier. When the pointer to the output structure is NULL. When the memory allocation for `retries` failed.

  **Result:** \herr_t\n

  **Call shape [`H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L53012):**

  ```lm2
  document\hdf5\hdf5\H5Fget_metadata_read_retry_info(input_file_id input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2104)

  Source: [H5Fpublic.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1298) · [H5Fpublic.h:1382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1382)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_82c3c8e2c791a08d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L54236)

  1 -- MPI file access is set to atomic mode. 0 -- MPI file access is set to nonatomic mode. H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file `file_id.`

  **Result:** \herr_t

  **Call shape [`H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L54236):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mpi_atomicity(input_file_id input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Fmpi.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=en#line-320)

  Source: [H5Fpublic.h:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1849) · [H5Fpublic.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1871)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d73e42eaccf71cb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53538)

  H5Fget_name() retrieves the name of the file to which the object \p obj_id belongs. The object can be a file, group, dataset, attribute, or named datatype.

  **Result:** Returns the length of the file name if successful; otherwise returns
  a negative value.

  **Call shape [`H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53538):**

  ```lm2
  document\hdf5\hdf5\H5Fget_name(input_obj_id input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1999)

  Source: [H5Fpublic.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1222) · [H5Fpublic.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1252)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ef7a37741466731).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L55965)

  Given the identifier of an open file, file_id, and the desired object types, types, H5Fget_obj_count() returns the number of open object identifiers for the file.

  **Result:** Returns the number of open objects if successful; otherwise returns
  a negative value.

  Success:    The number of opened object IDs

  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L55965):**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_count(input_file_id input_types)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-216)

  Source: [H5F.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L203) · [H5Fpublic.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L796)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_548dcee9e495addc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L56562)

  ------------------------------------------------------------------------- obj_id_list Given the file identifier `file_id` and the type of objects to be identified, types, H5Fget_obj_ids() returns the list of identifiers for all open HDF5 objects fitting the specified criteria.

  **Result:** Returns number of objects placed into `obj_id_list` if successful;
  otherwise returns a negative value.

  **Call shape [`H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L56562):**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_ids(input_file_id input_types input_max_objs input_obj_id_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-333)

  Source: [H5Fpublic.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L834) · [H5Fpublic.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7be5834c5b4abfc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L56303)

  H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (`accesses`), hits (`hits`), misses (`misses`), evictions (`evictions`), and accesses that bypass the page buffer (`bypasses`).

  **Result:** \herr_t

  **Call shape [`H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L56303):**

  ```lm2
  document\hdf5\hdf5\H5Fget_page_buffering_stats(input_file_id input_accesses input_hits input_misses input_evictions input_bypasses)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2519)

  Source: [H5Fpublic.h:1668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1668) · [H5Fpublic.h:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1695)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24277aa8f56d16e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L51482)

  Given the file identifier `file_id` and the file access property list `fapl_id`, H5Fget_vfd_handle() returns a pointer to the file handle from the low-level file driver currently being used by the HDF5 library for file I/O.

  **Result:** \herr_t

  **Call shape [`H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L51482):**

  ```lm2
  document\hdf5\hdf5\H5Fget_vfd_handle(input_file_id input_fapl input_file_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-422)

  Source: [H5Fpublic.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L873) · [H5Fpublic.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_87c9fbbf74e7ac55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L51727)

  H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + `increment.` The EOA is the end-of-file address stored in the file's superblock while EOF is the file's actual end-of-file.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L51727):**

  ```lm2
  document\hdf5\hdf5\H5Fincrement_filesize(input_file_id input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2646)

  Source: [H5F.c:2636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2636) · [H5Fpublic.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1016)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0edb165397e99a80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L45514)

  H5Fis_accessible() checks if the file specified by \p container_name can be opened with the file access property list fapl_id.

  **Result:** \htri_t

  Success:    true/false
  Failure:    -1 (includes file does not exist)

  -------------------------------------------------------------------------

  **Call shape [`H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L45514):**

  ```lm2
  document\hdf5\hdf5\H5Fis_accessible(input_container_name input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-464)

  Source: [H5F.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L453) · [H5Fpublic.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a7da4f202853f2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L41350)

  H5Fis_hdf5() determines whether a file is in the HDF5 format.

  **Result:** \htri_t

  true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L41350):**

  ```lm2
  document\hdf5\hdf5\H5Fis_hdf5(input_file_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Fdeprec.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-144)

  Source: [H5Fdeprec.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fdeprec.c#L130) · [H5Fpublic.h:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1983)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b98dd3332971455f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L49558)

  H5Fmount() mounts the file specified by `child` onto the object specified by `loc` and `name` using the mount properties `plist` If the object specified by `loc` is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L49558):**

  ```lm2
  document\hdf5\hdf5\H5Fmount(input_loc_id input_name input_child input_plist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1183)

  Source: [H5F.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1172) · [H5Fpublic.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef3ff4d8979966b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L45645)

  {it is neither tested nor supported} for use in applications. \fapl_id H5Fopen() is the primary function for accessing existing HDF5 files. This function opens the named file in the specified access mode and with the specified access property list.

  **Result:** \hid_t{file}

  Success:    A file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L45645):**

  ```lm2
  document\hdf5\hdf5\H5Fopen(input_filename input_flags input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-812)

  Source: [H5F.c:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L792) · [H5Fpublic.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e666fdf2acb650f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L43768)

  ------------------------------------------------------------------------- Function: H5Fopen_async

  **Result:** Success:    A file ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L43768):**

  ```lm2
  document\hdf5\hdf5\H5Fopen_async(input_app_file input_app_func input_app_line input_filename input_flags input_access_plist input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-848)

  Source: [H5F.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L835) · [H5Fpublic.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2aab4eb3725b1b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L41984)

  H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by `file_id.` Both identifiers share caches and other information. The only difference between the identifiers is that the new identifier is not mounted anywhere and no files are mounted on it.

  **Result:** \hid_t{file}

  Success:    New file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L41984):**

  ```lm2
  document\hdf5\hdf5\H5Freopen(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1440)

  Source: [H5F.c:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1424) · [H5Fpublic.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8707c2b8d3af2ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L44882)

  ------------------------------------------------------------------------- Function: H5Freopen_async

  **Result:** Success:    A file ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L44882):**

  ```lm2
  document\hdf5\hdf5\H5Freopen_async(input_app_file input_app_func input_app_line input_file_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1477)

  Source: [H5F.c:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1464) · [H5Fpublic.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23c8460eff981adf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L42013)

  H5Freset_mdc_hit_rate_stats() resets the hit rate statistics counters in the metadata cache associated with the specified file.

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L42013):**

  ```lm2
  document\hdf5\hdf5\H5Freset_mdc_hit_rate_stats(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1947)

  Source: [H5F.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1930) · [H5Fpublic.h:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_32ea39a0d9208496).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L42022)

  ------------------------------------------------------------------------- Function: H5Freset_page_buffering_stats

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L42022):**

  ```lm2
  document\hdf5\hdf5\H5Freset_page_buffering_stats(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2485)

  Source: [H5F.c:2475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2475) · [H5Fpublic.h:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1652)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9041e9f960c041f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52200)

  H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier `file_id.` If the boolean flag `minimize` is set to `true`, then the library will create minimized dataset object headers in the file. {All} files that refer to the same file-on-disk will be affected by the most recent setting, regardless of the file identifier/handle (e.g., as returned by H5Fopen()). By setting the minimize flag to `true`, the library expects that no attributes will be added to the dataset - attributes can be added, but they are appended with a continuation message, which can reduce performance.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52200):**

  ```lm2
  document\hdf5\hdf5\H5Fset_dset_no_attrs_hint(input_file_id input_minimize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2722)

  Source: [H5F.c:2711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2711) · [H5Fpublic.h:1751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1751)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cda2da06944673d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L52182)

  ------------------------------------------------------------------------- Function: H5Fset_latest_format

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L52182):**

  ```lm2
  document\hdf5\hdf5\H5Fset_latest_format(input_file_id input_latest_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Fdeprec.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-206)

  Source: [H5Fdeprec.c:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fdeprec.c#L173) · [H5Fpublic.h:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1968)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1783cf5d672cd339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46169)

  H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with `file_id.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46169):**

  ```lm2
  document\hdf5\hdf5\H5Fset_libver_bounds(input_file_id input_low input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2404)

  Source: [H5F.c:2391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2391) · [H5Fpublic.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_656ec2b81e9be546).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53587)

  H5AC-cache-config-t "here". H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in `config_ptr.` H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53587):**

  ```lm2
  document\hdf5\hdf5\H5Fset_mdc_config(input_file_id input_config_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1814)

  Source: [H5F.c:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1802) · [H5Fpublic.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a41738113054e937).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L52168)

  `1` -- Sets MPI file access to atomic mode. `0` -- Sets MPI file access to nonatomic mode. Motivation H5Fset_mpi_atomicity() is applicable only in parallel environments using MPI I/O. The function is one of the tools used to ensure sequential consistency. This means that a set of operations will behave as though they were performed in a serial order consistent with the program order.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L52168):**

  ```lm2
  document\hdf5\hdf5\H5Fset_mpi_atomicity(input_file_id input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5Fmpi.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=en#line-250)

  Source: [H5Fmpi.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fmpi.c#L239) · [H5Fpublic.h:1784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1784)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6dcfc9f4334ee38d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42030)

  ------------------------------------------------------------------------- Function: H5Fstart_mdc_logging

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42030):**

  ```lm2
  document\hdf5\hdf5\H5Fstart_mdc_logging(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2292)

  Source: [H5F.c:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2281) · [H5Fpublic.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4391d80aec1cb003).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L42040)

  Check that the file is opened with write access (#H5F_ACC_RDWR). Check that the file is opened with the latest library format to ensure data structures with check-summed metadata are used. Check that the file is not already marked in SWMR writing mode. Enable reading retries for check-summed metadata to remedy possible checksum failures from reading inconsistent metadata on a system that is not atomic. Turn off usage of the library's accumulator to avoid possible ordering problem on a system that is not atomic. Perform a flush of the file's data buffers and metadata to set a consistent state for starting SWMR write operations.

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L42040):**

  ```lm2
  document\hdf5\hdf5\H5Fstart_swmr_write(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2253)

  Source: [H5F.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2218) · [H5Fpublic.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1383)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c70323210d5de4d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42048)

  ------------------------------------------------------------------------- Function: H5Fstop_mdc_logging

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42048):**

  ```lm2
  document\hdf5\hdf5\H5Fstop_mdc_logging(input_file_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2328)

  Source: [H5F.c:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L2316) · [H5Fpublic.h:1564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L1564)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8fb12453a6f20c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L47395)

  Given a mount point, H5Funmount() dissociates the mount point's file from the file mounted there. This function does not close either file.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L47395):**

  ```lm2
  document\hdf5\hdf5\H5Funmount(input_loc_id input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1301)

  Source: [H5F.c:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1284) · [H5Fpublic.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac96a1295b377f36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L58883)

  H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L58883):**

  ```lm2
  document\hdf5\hdf5\H5free_memory(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1236)

  Source: [H5.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1220) · [H5public.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_056ad555201a3663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### File drivers

| Arguments | Meaning and use |
| --- | --- |
| `file_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `filename` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | A file-driver object and physical I/O ranges. Vector variants take parallel address, size and buffer arrays with a shared count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L56841)

  ------------------------------------------------------------------------- Function: H5FDalloc

  **Result:** Success:    The format address of the new file memory.

  Failure:    The undefined address HADDR_UNDEF

  -------------------------------------------------------------------------

  **Call shape [`H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L56841):**

  ```lm2
  document\hdf5\hdf5\H5FDalloc(input_file input_type input_dxpl_id input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1277)

  Source: [H5FD.c:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1240) · [H5FDdevelop.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8d72f55d46fa088f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L58924)

  ------------------------------------------------------------------------- Function: H5FDclose

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L58924):**

  ```lm2
  document\hdf5\hdf5\H5FDclose(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1023)

  Source: [H5FD.c:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1009) · [H5FDdevelop.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89439e4e14e4e91a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L58977)

  ------------------------------------------------------------------------- Function: H5FDcmp

  **Result:** Success:    A value like strcmp()

  Failure:    Must never fail. If both file handles are
  invalid then they compare equal. If one file
  handle is invalid then it compares less than
  the other.  If both files belong to the same
  driver and the driver doesn't provide a
  comparison callback then the file pointers
  themselves are compared.

  -------------------------------------------------------------------------

  **Call shape [`H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L58977):**

  ```lm2
  document\hdf5\hdf5\H5FDcmp(input_f1 input_f2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1106)

  Source: [H5FD.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1086) · [H5FDdevelop.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_73579fbfae4b5cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L57106)

  ------------------------------------------------------------------------- Function: H5FDctl

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L57106):**

  ```lm2
  document\hdf5\hdf5\H5FDctl(input_file input_op_code input_flags input_input input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2722)

  Source: [H5FD.c:2703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2703) · [H5FDdevelop.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4480abfd5fdf4fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L45542)

  ------------------------------------------------------------------------- Function: H5FDdelete

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L45542):**

  ```lm2
  document\hdf5\hdf5\H5FDdelete(input_name input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-3022)

  Source: [H5FD.c:3012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L3012) · [H5FDdevelop.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_236b9e2e48942316).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L55295)

  Queries a virtual file driver (VFD) for feature flags. Takes a VFD hid_t so it can be used before the file is opened. For example, this could be used to check if a VFD supports SWMR.

  **Result:** \herr_t

  **Call shape [`H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L55295):**

  ```lm2
  document\hdf5\hdf5\H5FDdriver_query(input_driver_id input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2991)

  Source: [H5FDpublic.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDpublic.h#L424) · [H5FDpublic.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDpublic.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22058ec1ade45192).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L57002)

  ------------------------------------------------------------------------- Function: H5FDflush

  **Result:** Non-negative on success/Negative on failureL

  -------------------------------------------------------------------------

  **Call shape [`H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L57002):**

  ```lm2
  document\hdf5\hdf5\H5FDflush(input_file input_dxpl_id input_closing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2434)

  Source: [H5FD.c:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2423) · [H5FDdevelop.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_048870132a5527bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L56779)

  ------------------------------------------------------------------------- Function: H5FDfree

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L56779):**

  ```lm2
  document\hdf5\hdf5\H5FDfree(input_file input_type input_dxpl_id input_addr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1326)

  Source: [H5FD.c:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1311) · [H5FDdevelop.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f85278d81a2f60b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L56732)

  ------------------------------------------------------------------------- Function: H5FDget_eoa

  **Result:** Success:    First byte after allocated memory.
  Failure:    HADDR_UNDEF

  -------------------------------------------------------------------------

  **Call shape [`H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L56732):**

  ```lm2
  document\hdf5\hdf5\H5FDget_eoa(input_file input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1368)

  Source: [H5FD.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1356) · [H5FDdevelop.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced0e1a0ed05cfe4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L56741)

  ------------------------------------------------------------------------- Function: H5FDget_eof

  **Result:** Success:    The EOF address.

  Failure:    HADDR_UNDEF

  -------------------------------------------------------------------------

  **Call shape [`H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L56741):**

  ```lm2
  document\hdf5\hdf5\H5FDget_eof(input_file input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1462)

  Source: [H5FD.c:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1440) · [H5FDdevelop.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6edc12effab3793).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L57026)

  **Call shape [`H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L57026):**

  ```lm2
  document\hdf5\hdf5\H5FDget_vfd_handle(input_file input_fapl input_file_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2842)

  Source: [H5FDdevelop.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9ae5c7b7af512ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41339)

  ------------------------------------------------------------------------- Function: H5FDis_driver_registered_by_name

  **Result:** >0 if a VFD with that name has been registered
  0 if a VFD with that name has NOT been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41339):**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_name(input_driver_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-435)

  Source: [H5FD.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L422) · [H5FDdevelop.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8855a0a3fa85d7c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L39806)

  ------------------------------------------------------------------------- Function: H5FDis_driver_registered_by_value

  **Result:** >0 if a VFD with that value has been registered
  0 if a VFD with that value hasn't been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L39806):**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_value(input_driver_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-462)

  Source: [H5FD.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L449) · [H5FDdevelop.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43746ce6bc63729f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L57085)

  ------------------------------------------------------------------------- Function: H5FDlock

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L57085):**

  ```lm2
  document\hdf5\hdf5\H5FDlock(input_file input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2581)

  Source: [H5FD.c:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2571) · [H5FDdevelop.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2bba198e8043c43f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L45596)

  -------------------------------------------------------------------------- H5FDonion_get_revision_count() returns the number of revisions for an onion file. It takes the file name and file access property list that is set for the onion VFD driver.

  **Result:** \herr_t

  **Call shape [`H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L45596):**

  ```lm2
  document\hdf5\hdf5\H5FDonion_get_revision_count(input_filename input_fapl_id input_revision_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FDonion.c:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=en#line-1651)

  Source: [H5FDonion.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L163) · [H5FDonion.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c739aa2e1a64c96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L45664)

  ------------------------------------------------------------------------- Function: H5FDopen

  **Result:** Success:    Pointer to a new file driver struct.

  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L45664):**

  ```lm2
  document\hdf5\hdf5\H5FDopen(input_name input_flags input_fapl_id input_maxaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-848)

  Source: [H5FD.c:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L797) · [H5FDdevelop.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_46ea8d48865d8beb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L58466)

  **Call shape [`H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L58466):**

  ```lm2
  document\hdf5\hdf5\H5FDquery(input_f input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1179)

  Source: [H5FDdevelop.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_883daabd2fdc78ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L56822)

  **Call shape [`H5FDread`](../../docs/core_catalog/bindings/document.lm2#L56822):**

  ```lm2
  document\hdf5\hdf5\H5FDread(input_file input_type input_dxpl_id input_addr input_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1618)

  Source: [H5FDdevelop.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e78ecf989b7b253a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56947)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDread_selection() with the exception noted below.

  **Result:** Success:    SUCCEED
  All reads have completed successfully, and
  the results have been written into the supplied
  buffers.

  Failure:    FAIL
  The contents of supplied buffers are undefined.

  -------------------------------------------------------------------------

  **Call shape [`H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56947):**

  ```lm2
  document\hdf5\hdf5\H5FDread_from_selection(input_file input_type input_dxpl_id input_count input_mem_space_ids input_file_space_ids input_offsets input_element_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2273)

  Source: [H5FD.c:2232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2232) · [H5FDdevelop.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_592c8ef2157c1ea5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L56972)

  **Call shape [`H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L56972):**

  ```lm2
  document\hdf5\hdf5\H5FDread_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1884)

  Source: [H5FDdevelop.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9acd78d64188d345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L57048)

  **Call shape [`H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L57048):**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector(input_file input_dxpl_id input_count input_types input_addrs input_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1717)

  Source: [H5FDdevelop.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_910504f3e5520467).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56985)

  **Call shape [`H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56985):**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector_from_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2080)

  Source: [H5FDdevelop.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ab947ea5525b738).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L58960)

  ------------------------------------------------------------------------- Function: H5FDregister

  **Result:** Success:    A file driver ID which is good until the
  library is closed or the driver is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L58960):**

  ```lm2
  document\hdf5\hdf5\H5FDregister(input_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-334)

  Source: [H5FD.c:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L317) · [H5FDdevelop.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db2f14d7e345ba5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L56758)

  ------------------------------------------------------------------------- Function: H5FDset_eoa

  **Result:** Success:	Non-negative
  Failure:	Negative, no side effect

  -------------------------------------------------------------------------

  **Call shape [`H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L56758):**

  ```lm2
  document\hdf5\hdf5\H5FDset_eoa(input_file input_type input_eoa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1415)

  Source: [H5FD.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1393) · [H5FDdevelop.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b72f079d62fd78ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L54551)

  H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD). The subfiling VFD distributes file data across multiple subfiles to improve parallel I/O performance, particularly systems where metadata operations can become a bottleneck.

  **Result:** \herr_t

  **Upstream example:**

  ```c
  for (size_t i = 0; i < len; i++) {
      H5free_memory(filenames[i]);
  }
  H5free_memory(filenames);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L54551):**

  ```lm2
  document\hdf5\hdf5\H5FDsubfiling_get_file_mapping(input_file_id input_filenames input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FDsubfiling.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=en#line-568)

  Source: [H5FDsubfiling.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L420) · [H5FDsubfiling.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_326f1b882268d986).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L57012)

  ------------------------------------------------------------------------- Function: H5FDtruncate

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L57012):**

  ```lm2
  document\hdf5\hdf5\H5FDtruncate(input_file input_dxpl_id input_closing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2508)

  Source: [H5FD.c:2498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2498) · [H5FDdevelop.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_057798cd6caf3c27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L58932)

  ------------------------------------------------------------------------- Function: H5FDunlock

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L58932):**

  ```lm2
  document\hdf5\hdf5\H5FDunlock(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2647)

  Source: [H5FD.c:2637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2637) · [H5FDdevelop.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a21d64def91eb1fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L41726)

  ------------------------------------------------------------------------- Function: H5FDunregister

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L41726):**

  ```lm2
  document\hdf5\hdf5\H5FDunregister(input_driver_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-489)

  Source: [H5FD.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L476) · [H5FDdevelop.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e6173d185b0b6991).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L56802)

  ------------------------------------------------------------------------- Function: H5FDwrite

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L56802):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite(input_file input_type input_dxpl_id input_addr input_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1663)

  Source: [H5FD.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1650) · [H5FDdevelop.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7f520bd8a62d2c30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56871)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDwrite_selection() with the exception noted below.

  **Result:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56871):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_from_selection(input_file input_type input_dxpl_id input_count input_mem_space_ids input_file_space_ids input_offsets input_element_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2367)

  Source: [H5FD.c:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2328) · [H5FDdevelop.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08ef8ad352e33f12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L56899)

  ------------------------------------------------------------------------- Function: H5FDwrite_selection

  **Result:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L56899):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1979)

  Source: [H5FD.c:1942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L1942) · [H5FDdevelop.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7cad08330af53f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L57070)

  **Call shape [`H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L57070):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector(input_file input_dxpl_id input_count input_types input_addrs input_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:1792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1792)

  Source: [H5FDdevelop.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e999d714d25a40b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56916)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDwrite_selection() with the exception noted below.

  **Result:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56916):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector_from_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5FD.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2176)

  Source: [H5FD.c:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FD.c#L2136) · [H5FDdevelop.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdevelop.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e78c44f68bfae609).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L45528)

  H5Fdelete() deletes an HDF5 file `filename` with a file access property list `fapl_id.` The `fapl_id` should be configured with the same VOL connector or VFD that was used to open the file.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L45528):**

  ```lm2
  document\hdf5\hdf5\H5Fdelete(input_filename input_fapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5F.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1117)

  Source: [H5F.c:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5F.c#L1107) · [H5Fpublic.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Fpublic.h#L663)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7164615be6ca19e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Forwarding data operations to connectors

| Arguments | Meaning and use |
| --- | --- |
| `dset_id`, `attr_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `attr_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `type_id`, `dtype_id`, `mem_type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `space_id`, `mem_space_id`, `file_space_id` | A dataspace/selection: rank/dims describes shape, and start/stride/count/block defines a hyperslab. Mem_space_id and file_space_id map selected memory and file elements. |
| `dxpl_id`, `plist_id`, `dapl_id`, `lcpl_id`, `aapl_id`, `dcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `ctx` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `req`, `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `connector_id`, `req`, `obj`, `args`, `loc_params`, `dset`, `attr`, `dt` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L57564)

  **Call shape [`H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L57564):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_close(input_attr input_connector_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1894)

  Source: [H5VLconnector_passthru.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_16f2938b032b2e8c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L58114)

  Public wrappers for attribute callbacks

  **Call shape [`H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L58114):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_create(input_obj input_loc_params input_connector_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1113)

  Source: [H5VLconnector_passthru.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L151) · [H5VLconnector_passthru.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80a4f9ff660220dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L57642)

  **Call shape [`H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L57642):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_get(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1530)

  Source: [H5VLconnector_passthru.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2028bfb99efc3f68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L58164)

  **Call shape [`H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L58164):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_open(input_obj input_loc_params input_connector_id input_name input_aapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1221)

  Source: [H5VLconnector_passthru.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d26d1dac746dfac).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L57831)

  **Call shape [`H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L57831):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1745)

  Source: [H5VLconnector_passthru.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_008c4943c8cc8156).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45244)

  ------------------------------------------------------------------------- Function: H5VLattr_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45244):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional_op(input_app_file input_app_func input_app_line input_attr_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1779)

  Source: [H5VLcallback.c:1768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L1768) · [H5VLconnector.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_988e3a5f46a37257).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L57548)

  **Call shape [`H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L57548):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_read(input_attr input_connector_id input_dtype_id input_buf input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1324)

  Source: [H5VLconnector_passthru.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8b5250a9003afb85).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L58268)

  **Call shape [`H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L58268):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1639)

  Source: [H5VLconnector_passthru.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c89752ae5eb321d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L57528)

  **Call shape [`H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L57528):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_write(input_attr input_connector_id input_dtype_id input_buf input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1427)

  Source: [H5VLconnector_passthru.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5151426a08b28962).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L57444)

  **Call shape [`H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L57444):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_get(input_obj input_connector_id input_blob_id input_buf input_size input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7570)

  Source: [H5VLconnector_passthru.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a80559f02fda19df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L57944)

  ------------------------------------------------------------------------- Function: H5VLblob_optional

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L57944):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_optional(input_obj input_connector_id input_blob_id input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7768)

  Source: [H5VLcallback.c:7758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7758) · [H5VLconnector_passthru.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dda2e41447b4a1c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L57466)

  Public wrappers for blob callbacks

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L57466):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_put(input_obj input_connector_id input_buf input_size input_blob_id input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7470)

  Source: [H5VLcallback.c:7460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7460) · [H5VLconnector_passthru.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_703478808f3ca8eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L57926)

  ------------------------------------------------------------------------- Function: H5VLblob_specific

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L57926):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_specific(input_obj input_connector_id input_blob_id input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7669)

  Source: [H5VLcallback.c:7659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7659) · [H5VLconnector_passthru.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6beabd0d4531427a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L57579)

  **Call shape [`H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L57579):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_close(input_dset input_connector_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2842)

  Source: [H5VLconnector_passthru.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c11a254bdf6cddf9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L58058)

  Public wrappers for dataset callbacks

  **Call shape [`H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L58058):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_create(input_obj input_loc_params input_connector_id input_name input_lcpl_id input_type_id input_space_id input_dcpl_id input_dapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2003)

  Source: [H5VLconnector_passthru.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L169) · [H5VLconnector_passthru.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d049685aa3d907a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L57660)

  **Call shape [`H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L57660):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_get(input_dset input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2478)

  Source: [H5VLconnector_passthru.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b312ac7a2a8152ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L58185)

  **Call shape [`H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L58185):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_open(input_obj input_loc_params input_connector_id input_name input_dapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2111)

  Source: [H5VLconnector_passthru.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4aadce73a8a414b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L57840)

  **Call shape [`H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L57840):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2687)

  Source: [H5VLconnector_passthru.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ac77dfd80656afa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45268)

  ------------------------------------------------------------------------- Function: H5VLdataset_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45268):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional_op(input_app_file input_app_func input_app_line input_dset_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2720)

  Source: [H5VLcallback.c:2709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L2709) · [H5VLconnector.h:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6aa9e9744c9e12f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L58720)

  **Call shape [`H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L58720):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_read(input_count input_dset input_connector_id input_mem_type_id input_mem_space_id input_file_space_id input_plist_id input_buf input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2230)

  Source: [H5VLconnector_passthru.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20fc279d7082dd23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L57678)

  **Call shape [`H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L57678):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2583)

  Source: [H5VLconnector_passthru.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8d1e72dc69b3c77e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L58694)

  **Call shape [`H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L58694):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_write(input_count input_dset input_connector_id input_mem_type_id input_mem_space_id input_file_space_id input_plist_id input_buf input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2361)

  Source: [H5VLconnector_passthru.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d8871261f657a035).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L57594)

  **Call shape [`H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L57594):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_close(input_dt input_connector_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3564)

  Source: [H5VLconnector_passthru.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56a9532cd2c2d501).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L58142)

  Public wrappers for named datatype callbacks

  **Call shape [`H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L58142):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_commit(input_obj input_loc_params input_connector_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:2949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2949)

  Source: [H5VLconnector_passthru.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L189) · [H5VLconnector_passthru.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e90b8f7f0868318a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L57696)

  **Call shape [`H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L57696):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_get(input_dt input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3162)

  Source: [H5VLconnector_passthru.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7634c69313d77f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L58227)

  **Call shape [`H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L58227):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_open(input_obj input_loc_params input_connector_id input_name input_tapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3057)

  Source: [H5VLconnector_passthru.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_45c8981a7d2d22b3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L57849)

  **Call shape [`H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L57849):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3415)

  Source: [H5VLconnector_passthru.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ad45cb88129047a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45340)

  ------------------------------------------------------------------------- Function: H5VLdatatype_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45340):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional_op(input_app_file input_app_func input_app_line input_type_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3448)

  Source: [H5VLcallback.c:3437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L3437) · [H5VLconnector.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a225dce1d247a98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L57714)

  **Call shape [`H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L57714):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3267)

  Source: [H5VLconnector_passthru.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0ab1d67f260ea923).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Forwarding file and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `src_name`, `dst_name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `req`, `es_id` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L57609)

  **Call shape [`H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L57609):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_close(input_file input_connector_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4382)

  Source: [H5VLconnector_passthru.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6b444feb6cd4609).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L45707)

  Public wrappers for file callbacks

  **Call shape [`H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L45707):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_create(input_name input_flags input_fcpl_id input_fapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3664)

  Source: [H5VLconnector_passthru.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L203) · [H5VLconnector_passthru.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bd0e7cc1d19e085e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L57732)

  **Call shape [`H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L57732):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_get(input_file input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3994)

  Source: [H5VLconnector_passthru.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6e30359949e3d5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L45725)

  **Call shape [`H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L45725):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_open(input_name input_flags input_fapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:3890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3890)

  Source: [H5VLconnector_passthru.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5c8f0516319148f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L57858)

  **Call shape [`H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L57858):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4233)

  Source: [H5VLconnector_passthru.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5a8633e8522b655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45292)

  ------------------------------------------------------------------------- Function: H5VLfile_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45292):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional_op(input_app_file input_app_func input_app_line input_file_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4266)

  Source: [H5VLcallback.c:4255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L4255) · [H5VLconnector.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c75d0431f650dcd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L57750)

  **Call shape [`H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L57750):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4132)

  Source: [H5VLconnector_passthru.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f6106258e6a5d91c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L57624)

  **Call shape [`H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L57624):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_close(input_grp input_connector_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5057)

  Source: [H5VLconnector_passthru.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d0d8a50fba89d752).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L58085)

  Public wrappers for group callbacks

  **Call shape [`H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L58085):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_create(input_obj input_loc_params input_connector_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4488)

  Source: [H5VLconnector_passthru.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L215) · [H5VLconnector_passthru.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00b8c9d9b071fa72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L57768)

  **Call shape [`H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L57768):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_get(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4698)

  Source: [H5VLconnector_passthru.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33d8c79328ad73b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L58206)

  **Call shape [`H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L58206):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_open(input_obj input_loc_params input_connector_id input_name input_gapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4595)

  Source: [H5VLconnector_passthru.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04acf8f6a76e2a3b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L57867)

  **Call shape [`H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L57867):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4907)

  Source: [H5VLconnector_passthru.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55bd20f41a78305f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45316)

  ------------------------------------------------------------------------- Function: H5VLgroup_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45316):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional_op(input_app_file input_app_func input_app_line input_group_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4941)

  Source: [H5VLcallback.c:4930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L4930) · [H5VLconnector.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_321107113d5f9211).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L57786)

  **Call shape [`H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L57786):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:4801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4801)

  Source: [H5VLconnector_passthru.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da6239835f488c0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L58404)

  **Call shape [`H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L58404):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_copy(input_src_obj input_loc_params1 input_dst_obj input_loc_params2 input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5287)

  Source: [H5VLconnector_passthru.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d53a895324236cd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L57218)

  Public wrappers for link callbacks

  **Call shape [`H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L57218):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_create(input_args input_obj input_loc_params input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5176)

  Source: [H5VLconnector_passthru.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L229) · [H5VLconnector_passthru.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d871fff29ab39b01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L58288)

  **Call shape [`H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L58288):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_get(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5509)

  Source: [H5VLconnector_passthru.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53f909a00e432d00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L58417)

  **Call shape [`H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L58417):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_move(input_src_obj input_loc_params1 input_dst_obj input_loc_params2 input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5404)

  Source: [H5VLconnector_passthru.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cf6529924ec851a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L58368)

  **Call shape [`H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L58368):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5723)

  Source: [H5VLconnector_passthru.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_380c397aaaf9f143).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44262)

  ------------------------------------------------------------------------- Function: H5VLlink_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44262):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional_op(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5756)

  Source: [H5VLcallback.c:5745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L5745) · [H5VLconnector.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e186570c77d33711).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L58308)

  **Call shape [`H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L58308):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5617)

  Source: [H5VLconnector_passthru.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_950952943543010c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L42389)

  --------------------------------------------------------------------------- Function: H5VLobject

  **Result:** Success:    Object pointer
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L42389):**

  ```lm2
  document\hdf5\hdf5\H5VLobject(input_obj_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-619)

  Source: [H5VL.c:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L604) · [H5VLconnector.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d60bf58590b56047).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L58027)

  **Call shape [`H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L58027):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_copy(input_src_obj input_loc_params1 input_src_name input_dst_obj input_loc_params2 input_dst_name input_connector_id input_ocpypl_id input_lcpl_id input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6002)

  Source: [H5VLconnector_passthru.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f4c1536116a69d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L58328)

  **Call shape [`H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L58328):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_get(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6109)

  Source: [H5VLconnector_passthru.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d2189270d026e88d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L54266)

  --------------------------------------------------------------------------- Function: H5VLobject_is_native

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  ---------------------------------------------------------------------------

  **Call shape [`H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L54266):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_is_native(input_obj_id input_is_native)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-644)

  Source: [H5VL.c:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L633) · [H5VLpublic.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4463cb4502488f4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L58248)

  Public wrappers for object callbacks

  **Call shape [`H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L58248):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_open(input_obj input_loc_params input_connector_id input_opened_type input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5888)

  Source: [H5VLconnector_passthru.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L245) · [H5VLconnector_passthru.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a433bfdf96f90b9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L58378)

  **Call shape [`H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L58378):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6323)

  Source: [H5VLconnector_passthru.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_150506db8a612b6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44278)

  ------------------------------------------------------------------------- Function: H5VLobject_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44278):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional_op(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_args input_dxpl_id input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6356)

  Source: [H5VLcallback.c:6345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L6345) · [H5VLconnector.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e85cccf1939f8b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L58348)

  **Call shape [`H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L58348):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6217)

  Source: [H5VLconnector_passthru.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e492225cb80248a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Connector registration, state and requests

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `obj_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dtype_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `dxpl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `ctx` | An iteration/conversion callback and its user state. The callback receives current-object information according to its contract. |
| `req`, `status`, `timeout` | An event set or asynchronous request; wait/cancel reports state and counts of pending/not-cancelled operations. Timeout bounds the wait as specified by HDF5. |
| `connector_id`, `obj`, `req`, `args` | A VOL connector, its object and operation arguments. Loc_params selects an object by the connector’s addressing mode; req receives an asynchronous request where one is created. |
| `subcls`, `token`, `info`, `state`, `wrap_ctx`, `op_name`, `context`, `token_str` | Connector information/state, wrapping context and an object token. Cap_flags describes capabilities; op_name/op_val registers or locates an optional operation. |

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L41670)

  H5VLclose() closes a VOL connector identifier. This does not affect the file access property lists which have been defined to use this VOL connector or files which are already opened under this connector.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L41670):**

  ```lm2
  document\hdf5\hdf5\H5VLclose(input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-439)

  Source: [H5VL.c:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L425) · [H5VLpublic.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_340b47b3322d3a91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L58871)

  Closes the internal state of the HDF5 library, undoing the effects of H5VLopen_lib_context(). This function must be called as a \em pair with H5VLopen_lib_context(). It can be invoked before, after, or independently of H5VLfree_lib_state().

  **Result:** \herr_t

  **Call shape [`H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L58871):**

  ```lm2
  document\hdf5\hdf5\H5VLclose_lib_context(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-825)

  Source: [H5VLconnector_passthru.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L109) · [H5VLconnector_passthru.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_170a8f1cca9eec08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L58565)

  Helper routines for VOL connector authors

  **Result:** Success:    Non-negative, *cmp set to a value like strcmp

  Failure:    Negative, *cmp unset

  ---------------------------------------------------------------------------

  **Call shape [`H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L58565):**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_cls(input_cmp input_connector_id1 input_connector_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-516)

  Source: [H5VL.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L501) · [H5VLconnector_passthru.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a89a5e23fff8f692).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L58548)

  --------------------------------------------------------------------------- Function: H5VLcmp_connector_info

  **Result:** Success:    Non-negative, with *cmp set to positive if
  info1 is greater than info2, negative if info2
  is greater than info1 and zero if info1 and info2
  are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L58548):**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_info(input_cmp input_connector_id input_info1 input_info2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-551)

  Source: [H5VLcallback.c:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L535) · [H5VLconnector_passthru.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc3c08e8e3b7af88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L45764)

  --------------------------------------------------------------------------- Function: H5VLconnector_info_to_str

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L45764):**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_info_to_str(input_info input_connector_id input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-653)

  Source: [H5VLcallback.c:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L642) · [H5VLconnector_passthru.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_971a3283d2fb0df8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L45578)

  **Call shape [`H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L45578):**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_str_to_info(input_str input_connector_id input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-739)

  Source: [H5VLconnector_passthru.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b9094ce595d98a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L54491)

  Public wrappers for info fields and callbacks

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L54491):**

  ```lm2
  document\hdf5\hdf5\H5VLcopy_connector_info(input_connector_id input_dst_vol_info input_src_vol_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-454)

  Source: [H5VLcallback.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L443) · [H5VLconnector_passthru.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dd7e744ab216a22a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43599)

  **Call shape [`H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43599):**

  ```lm2
  document\hdf5\hdf5\H5VLfind_opt_operation(input_subcls input_op_name input_op_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-981)

  Source: [H5VLconnector.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05458e8fe6b81755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52363)

  --------------------------------------------------------------------------- Function: H5VLfree_connector_info

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52363):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_connector_info(input_connector_id input_vol_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-623)

  Source: [H5VLcallback.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L612) · [H5VLconnector_passthru.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ffb249cc68fd3b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L58895)

  --------------------------------------------------------------------------- Function: H5VLfree_lib_state

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L58895):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_lib_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-861)

  Source: [H5VL.c:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L844) · [H5VLconnector_passthru.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b19e082e7a2df48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57347)

  --------------------------------------------------------------------------- Function: H5VLfree_wrap_ctx

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57347):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_wrap_ctx(input_wrap_ctx input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1000)

  Source: [H5VLcallback.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L989) · [H5VLconnector_passthru.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee2331546198ffc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55114)

  **Call shape [`H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55114):**

  ```lm2
  document\hdf5\hdf5\H5VLget_cap_flags(input_connector_id input_cap_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-300)

  Source: [H5VLconnector_passthru.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c53b4b517fe62a1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L42364)

  ------------------------------------------------------------------------- Function: H5VLget_connector_id

  **Result:** A valid VOL connector ID. This ID will need to be closed
  using H5VLclose().

  H5I_INVALID_HID on error.

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L42364):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id(input_obj_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-290)

  Source: [H5VL.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L277) · [H5VLpublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8519af9c2a2e174).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L41364)

  H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name `name.` The identifier must be closed with H5VLclose() when no longer in use.

  **Result:** \hid_t{VOL connector}

  A valid VOL connector ID if a connector by that name has
  been registered. This ID will need to be closed using
  H5VLclose().

  H5I_INVALID_HID on error or if a VOL connector of that
  name has not been registered.

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L41364):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_name(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-324)

  Source: [H5VL.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L309) · [H5VLpublic.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_623068519831a2b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L40857)

  H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value `connector_value.` The identifier will need to be closed by H5VLclose().

  **Result:** \hid_t{VOL connector}

  A valid VOL connector ID if a connector with that value has
  been registered. This ID will need to be closed using
  H5VLclose().

  H5I_INVALID_HID on error or if a VOL connector with that
  value has not been registered.

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L40857):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_value(input_connector_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-364)

  Source: [H5VL.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L349) · [H5VLpublic.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_904bcaf1d3e946f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53502)

  H5VLget_connector_name() retrieves up to `size` elements of the VOL name `name` associated with the object or file identifier \p id.

  **Result:** Returns the length of the connector name on success, and a negative value on failure.

  **Call shape [`H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53502):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_name(input_id input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-407)

  Source: [H5VLpublic.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L370) · [H5VLpublic.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21116e635348ebd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L57483)

  ------------------------------------------------------------------------- Function: H5VLget_file_type

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L57483):**

  ```lm2
  document\hdf5\hdf5\H5VLget_file_type(input_file_obj input_connector_id input_dtype_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-676)

  Source: [H5VL.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L665) · [H5VLconnector.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_26c57f408071e417).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L57310)

  Pass-through callbacks

  **Result:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L57310):**

  ```lm2
  document\hdf5\hdf5\H5VLget_object(input_obj input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-769)

  Source: [H5VLcallback.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L758) · [H5VLconnector_passthru.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1429d40b95d78bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L53217)

  **Call shape [`H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L53217):**

  ```lm2
  document\hdf5\hdf5\H5VLget_value(input_connector_id input_conn_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-330)

  Source: [H5VLconnector_passthru.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_038e0a8074554e1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57980)

  **Call shape [`H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57980):**

  ```lm2
  document\hdf5\hdf5\H5VLget_wrap_ctx(input_obj input_connector_id input_wrap_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-812)

  Source: [H5VLconnector_passthru.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c53aaa4b64fc292).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L41702)

  Public wrappers for generic callbacks

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L41702):**

  ```lm2
  document\hdf5\hdf5\H5VLinitialize(input_connector_id input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-224)

  Source: [H5VLcallback.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L213) · [H5VLconnector_passthru.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a4b9713f5b5f5a2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L45778)

  **Call shape [`H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L45778):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_cap_flags(input_info input_connector_id input_cap_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6575)

  Source: [H5VLconnector_passthru.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f8b20924e4a56ba8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L57364)

  Public wrappers for connector/container introspection callbacks

  **Call shape [`H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L57364):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_conn_cls(input_obj input_connector_id input_lvl input_conn_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6497)

  Source: [H5VLconnector_passthru.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L258) · [H5VLconnector_passthru.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1aaf9802687b600a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L57401)

  **Call shape [`H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L57401):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_opt_query(input_obj input_connector_id input_subcls input_opt_type input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6683)

  Source: [H5VLconnector_passthru.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_039ba775c3e05f39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41377)

  H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.

  **Result:** \htri_t

  >0 if a VOL connector with that name has been registered
  0 if a VOL connector with that name has NOT been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41377):**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_name(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-236)

  Source: [H5VL.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L223) · [H5VLpublic.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5de20a957a495a65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L40870)

  H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value \p connector_value.

  **Result:** \htri_t

  >0 if a VOL connector with that value has been registered
  0 if a VOL connector with that value hasn't been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L40870):**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_value(input_connector_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-263)

  Source: [H5VL.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L250) · [H5VLpublic.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_458f19376f78f04a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L50901)

  This API call maps pre-VOL haddr_t native file format addresses to the more generic H5O_token_t tokens used by the VOL.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L50901):**

  ```lm2
  document\hdf5\hdf5\H5VLnative_addr_to_token(input_loc_id input_addr input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLnative.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=en#line-374)

  Source: [H5VLnative.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.c#L364) · [H5VLnative.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b55270eda753ab14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L46367)

  This API call maps generic H5O_token_t tokens used by the VOL to pre-VOL haddr_t native file format addresses.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L46367):**

  ```lm2
  document\hdf5\hdf5\H5VLnative_token_to_addr(input_loc_id input_token input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLnative.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=en#line-467)

  Source: [H5VLnative.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.c#L457) · [H5VLnative.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLnative.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbab92bf890a4b57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L59063)

  Opens a new internal context for the HDF5 library. The context returned (via the OUT parameter) must be passed to H5VLclose_lib_context() to conclude the library's context and release resources.

  **Result:** Returns a non-negative value if `*context` is set; otherwise returns
  negative value if `*context` is unset.

  **Call shape [`H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L59063):**

  ```lm2
  document\hdf5\hdf5\H5VLopen_lib_context(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-772)

  Source: [H5VLconnector_passthru.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L87) · [H5VLconnector_passthru.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a16f740cf733839).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L57877)

  Public wrappers for generic 'optional' callback

  **Call shape [`H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L57877):**

  ```lm2
  document\hdf5\hdf5\H5VLoptional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8223)

  Source: [H5VLconnector_passthru.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L291) · [H5VLconnector_passthru.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_adff6db7a7872294).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L46762)

  **Result:** \herr_t

  **Call shape [`H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L46762):**

  ```lm2
  document\hdf5\hdf5\H5VLquery_optional(input_obj_id input_subcls input_opt_type input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-892)

  Source: [H5VLpublic.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L423) · [H5VLpublic.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd3d3a959690a51a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L58528)

  H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Result:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L58528):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector(input_cls input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-82)

  Source: [H5VL.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L64) · [H5VLconnector.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d0f7d179939ac33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L45499)

  H5VLregister_connector_by_name() registers a new VOL connector with the name `connector_name` as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Result:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L45499):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_name(input_connector_name input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-131)

  Source: [H5VL.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L113) · [H5VLpublic.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29659db6af07c781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L43569)

  H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Result:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L43569):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_value(input_connector_value input_vipl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-187)

  Source: [H5VL.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L169) · [H5VLpublic.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7c2a4585359b4d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43607)

  User-defined optional operations

  **Call shape [`H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43607):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_opt_operation(input_subcls input_op_name input_op_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-943)

  Source: [H5VLconnector.h:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1109) · [H5VLconnector.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b727a36656908094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L57908)

  **Call shape [`H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L57908):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_cancel(input_req input_connector_id input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7009)

  Source: [H5VLconnector_passthru.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_970628f2909d23b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L57333)

  ------------------------------------------------------------------------- Function: H5VLrequest_free

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L57333):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_free(input_req input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7372)

  Source: [H5VLcallback.c:7361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7361) · [H5VLconnector_passthru.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b322478f7c98fd4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L57383)

  ------------------------------------------------------------------------- Function: H5VLrequest_notify

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L57383):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_notify(input_req input_connector_id input_cb input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6902)

  Source: [H5VLcallback.c:6890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L6890) · [H5VLconnector_passthru.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3679b139f6876464).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L57803)

  ------------------------------------------------------------------------- Function: H5VLrequest_optional

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L57803):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional(input_req input_connector_id input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7228)

  Source: [H5VLcallback.c:7217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7217) · [H5VLconnector_passthru.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec990e05324bf7b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L57813)

  ------------------------------------------------------------------------- Function: H5VLrequest_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L57813):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional_op(input_req input_connector_id input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7259)

  Source: [H5VLcallback.c:7248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7248) · [H5VLconnector.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e4d2b70f5f53ae22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L57894)

  ------------------------------------------------------------------------- Function: H5VLrequest_specific

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L57894):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_specific(input_req input_connector_id input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7118)

  Source: [H5VLcallback.c:7107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7107) · [H5VLconnector_passthru.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08e962ef855897f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L57997)

  Public wrappers for asynchronous request callbacks

  **Call shape [`H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L57997):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_wait(input_req input_connector_id input_timeout input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6792)

  Source: [H5VLconnector_passthru.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L265) · [H5VLconnector_passthru.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c54658e396da73e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L41506)

  --------------------------------------------------------------------------- Function: H5VLrestore_lib_state

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L41506):**

  ```lm2
  document\hdf5\hdf5\H5VLrestore_lib_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-805)

  Source: [H5VL.c:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L791) · [H5VLconnector_passthru.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9bdbe075cb01e88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L59073)

  Library context and state routines

  **Call shape [`H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L59073):**

  ```lm2
  document\hdf5\hdf5\H5VLretrieve_lib_state(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-752)

  Source: [H5VLconnector_passthru.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L85) · [H5VLconnector_passthru.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4044df973c9eacfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L41678)

  ------------------------------------------------------------------------- Function: H5VLterminate

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L41678):**

  ```lm2
  document\hdf5\hdf5\H5VLterminate(input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-262)

  Source: [H5VLcallback.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L251) · [H5VLconnector_passthru.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f6ee55e9c7bb960).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L57966)

  Public wrappers for token callbacks

  **Result:** Success:    Non-negative, with *cmp_value set to positive if
  token1 is greater than token2, negative if token2
  is greater than token1 and zero if token1 and
  token2 are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L57966):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_cmp(input_obj input_connector_id input_token1 input_token2 input_cmp_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7894)

  Source: [H5VLcallback.c:7878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7878) · [H5VLconnector_passthru.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_31ec4095d362f7c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L57255)

  --------------------------------------------------------------------------- Function: H5VLtoken_from_str

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L57255):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_from_str(input_obj input_obj_type input_connector_id input_token_str input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8116)

  Source: [H5VLcallback.c:8105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L8105) · [H5VLconnector_passthru.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a8364e4429c2c005).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L57295)

  --------------------------------------------------------------------------- Function: H5VLtoken_to_str

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L57295):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_to_str(input_obj input_obj_type input_connector_id input_token input_token_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:8004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8004)

  Source: [H5VLcallback.c:7993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L7993) · [H5VLconnector_passthru.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c63fa14770b6340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L41688)

  H5VLunregister_connector() removes a VOL connector identifier from the library. This does not affect the file access property lists which have been defined to use the VOL connector or any files which are already opened with this connector.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L41688):**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_connector(input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-474)

  Source: [H5VL.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L457) · [H5VLpublic.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLpublic.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f096d714f712483).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43585)

  --------------------------------------------------------------------------- Function: H5VLunregister_opt_operation

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43585):**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_opt_operation(input_subcls input_op_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-1018)

  Source: [H5VL.c:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L1007) · [H5VLconnector.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector.h#L1112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1638030b9a4816a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57319)

  --------------------------------------------------------------------------- Function: H5VLunwrap_object

  **Result:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57319):**

  ```lm2
  document\hdf5\hdf5\H5VLunwrap_object(input_obj input_connector_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-968)

  Source: [H5VLcallback.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L957) · [H5VLconnector_passthru.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e1919e81e65ac535).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57274)

  --------------------------------------------------------------------------- Function: H5VLwrap_object

  **Result:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57274):**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_object(input_obj input_obj_type input_connector_id input_wrap_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VLcallback.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-896)

  Source: [H5VLcallback.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLcallback.c#L885) · [H5VLconnector_passthru.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b82158e12984eabd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L57234)

  --------------------------------------------------------------------------- Function: H5VLwrap_register

  **Result:** \hid_t{VOL connector}

  Success:    Non-negative hid_t for the object.
  Failure:    Negative (H5I_INVALID_HID)

  ---------------------------------------------------------------------------

  **Call shape [`H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L57234):**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_register(input_obj input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [H5VL.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-556)

  Source: [H5VL.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VL.c#L537) · [H5VLconnector_passthru.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5VLconnector_passthru.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a6492812041f346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
