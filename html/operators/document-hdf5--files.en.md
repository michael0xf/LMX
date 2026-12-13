# Files and drivers

Files and drivers — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L39623) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L42033)

  ------------------------------------------------------------------------- Function: H5Fclear_elink_file_cache

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L42033):**

  ```lm2
  document\hdf5\hdf5\H5Fclear_elink_file_cache(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Releases the external file cache associated with the
  provided file, potentially closing any cached files
  unless they are held open from somewhere else.

  </details>

  **C implementation:** [H5F.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2194)

  Source: [H5F.c:2182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2182) · [H5Fpublic.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1465) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b44b6325e8a2c0d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L42041)

  file_id) by flushing all data to storage.

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L42041):**

  ```lm2
  document\hdf5\hdf5\H5Fclose(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this is the last file identifier open for the file and no other
  access identifier is open (e.g., a dataset identifier, group
  identifier, or shared datatype identifier), the file will be fully
  closed and access will end.

  Example
  H5F_examples.c minimal

  data_sample is open when H5Fclose() is called for the file
  containing it, `data_sample` will remain open and accessible
  (including writable) until it is explicitly closed. The file will be
  automatically closed once all objects in the file have been closed.\n
  Be warned, however, that there are circumstances where it is not
  possible to delay closing a file. For example, an MPI-IO file close is
  a collective call; all of the processes that open the file must
  close it collectively.

  The file cannot be closed at some time in the
  future by each process in an independent fashion. Another example is
  that an application using an AFS token-based file access privilege may
  destroy its AFS token after H5Fclose() has returned successfully. This
  would make any future access to the file, or any object within it,
  illegal.\n
  In such situations, applications must close all open objects in a file
  before calling H5Fclose.

  It is generally recommended to do so in all
  cases.

  -------------------------------------------------------------------------
  Function:    H5Fclose

  Purpose:     This function closes the file specified by FILE_ID by
  flushing all data to storage, and terminating access to the
  file through FILE_ID.  If objects (e.g., datasets, groups,
  etc.) are open in the file then the underlying storage is not
  closed until those objects are closed; however, all data for
  the file and the open objects is flushed.

  note: \Bold{Delayed close:} Note the following deviation from the
  above-described behavior. If H5Fclose() is called for a file, but one
  or more objects within the file remain open, those objects will remain
  accessible until they are individually closed. Thus, if the dataset
  since: 1.0.0

  see: H5Fopen()

  </details>

  **C implementation:** [H5F.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1027)

  Source: [H5F.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1012) · [H5Fpublic.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-603) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0179c80ef62e70c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L44878)

  ------------------------------------------------------------------------- Function: H5Fclose_async

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L44878):**

  ```lm2
  document\hdf5\hdf5\H5Fclose_async(input_app_file input_app_func input_app_line input_file_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Fclose

  </details>

  **C implementation:** [H5F.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1057)

  Source: [H5F.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1047) · [H5Fpublic.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-658) · [LMX adapter: document.lm2:44860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44860)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5aa970d2990ba3d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L45724)

  H5Fcreate() is the primary function for creating HDF5 files; it creates a new HDF5 file with the specified name and property lists.

  **Result:** \hid_t{file}

  Success:    A file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L45724):**

  ```lm2
  document\hdf5\hdf5\H5Fcreate(input_filename input_flags input_fcpl_id input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `filename` parameter specifies the name of the new file.

  The `flags` parameter specifies whether an existing file is to be
  overwritten. It should be set to either #H5F_ACC_TRUNC to overwrite
  an existing file or #H5F_ACC_EXCL, instructing the function to fail
  if the file already exists.

  New files are always created in read-write mode, so the read-write
  and read-only flags, #H5F_ACC_RDWR and #H5F_ACC_RDONLY,
  respectively, are not relevant in this function. Further note that
  a specification of #H5F_ACC_RDONLY will be ignored; the file will
  be created in read-write mode, regardless.

  More complex behaviors of file creation and access are controlled
  through the file creation and file access property lists,
  fcpl_id and `fapl_id`, respectively. The value of #H5P_DEFAULT
  for any property list value indicates that the library should use
  the default values for that appropriate property list.

  The return value is a file identifier for the newly-created file;
  this file identifier should be closed by calling H5Fclose() when
  it is no longer needed.

  Example
  H5F_examples.c minimal

  {it is neither tested nor supported for use in applications}.

  \unicode_filename_note

  -------------------------------------------------------------------------
  Function:    H5Fcreate

  Purpose:     This is the primary function for creating HDF5 files . The
  flags parameter determines whether an existing file will be
  overwritten or not.  All newly created files are opened for
  both reading and writing.  All flags may be combined with the
  bit-wise OR operator (`|') to change the behavior of the file
  create call.

  The more complex behaviors of a file's creation and access
  are controlled through the file-creation and file-access
  property lists.  The value of H5P_DEFAULT for a template
  value indicates that the library should use the default
  values for the appropriate template.

  See also:    H5Fpublic.h for the list of supported flags. H5Ppublic.h for
  the list of file creation and file access properties.

  note: #H5F_ACC_TRUNC and #H5F_ACC_EXCL are mutually exclusive; use
  exactly one.
  note: An additional flag, #H5F_ACC_DEBUG, prints debug information. This
  flag can be combined with one of the above values using the bit-wise
  OR operator (\c |), but it is used only by HDF5 library developers;
  attention: \Bold{Special case — File creation in the case of an already-open file:}
  If a file being created is already opened, by either a previous
  H5Fopen() or H5Fcreate() call, the HDF5 library may or may not
  detect that the open file and the new file are the same physical
  file. (See H5Fopen() regarding the limitations in detecting the
  re-opening of an already-open file.)\n
  If the library detects that the file is already opened,
  H5Fcreate() will return a failure, regardless of the use of
  #H5F_ACC_TRUNC.\n
  If the library does not detect that the file is already opened
  and #H5F_ACC_TRUNC is not used, H5Fcreate() will return a failure
  because the file already exists. Note that this is correct
  behavior.\n
  But if the library does not detect that the file is already
  opened and #H5F_ACC_TRUNC is used, H5Fcreate() will truncate the
  existing file and return a valid file identifier. Such a
  truncation of a currently-opened file will almost certainly
  result in errors. While unlikely, the HDF5 library may not be
  able to detect, and thus report, such errors.\n
  Applications should avoid calling H5Fcreate() with an already
  opened file.

  since: 1.0.0

  see: H5Fopen(), H5Fclose()

  </details>

  **C implementation:** [H5F.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-638)

  Source: [H5F.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-612) · [H5Fpublic.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-295) · [LMX adapter: document.lm2:45707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45707)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f5e10402092aaacd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L43815)

  ------------------------------------------------------------------------- Function: H5Fcreate_async

  **Result:** Success:    A file ID
  Failure:    H5I_INVALID_HID
  -------------------------------------------------------------------------

  **Call shape [`H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L43815):**

  ```lm2
  document\hdf5\hdf5\H5Fcreate_async(input_app_file input_app_func input_app_line input_filename input_flags input_fcpl_id input_fapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Fcreate

  See Also:    H5Fpublic.h for a list of possible values for FLAGS.

  </details>

  **C implementation:** [H5F.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-673)

  Source: [H5F.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-661) · [H5Fpublic.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-391) · [LMX adapter: document.lm2:43790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43790)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_90c3074b6fc58128).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L46263)

  H5Fflush() causes all buffers associated with a file to be immediately flushed to storage without removing the data from the cache.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L46263):**

  ```lm2
  document\hdf5\hdf5\H5Fflush(input_object_id input_scope)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  object_id can be any object associated with the file, including
  the file itself, a dataset, a group, an attribute, or a named
  datatype.

  scope specifies whether the scope of the flush action is
  global or local. Valid values are as follows:

  Example
  H5F_examples.c flush

  -------------------------------------------------------------------------
  Function:    H5Fflush

  Purpose:     Flushes all outstanding buffers of a file to disk but does
  not remove them from the cache.  The OBJECT_ID can be a file,
  dataset, group, attribute, or named data type.

  attention: HDF5 does not possess full control over buffering. H5Fflush()
  flushes the internal HDF5 buffers and then asks the operating system
  (the OS) to flush the system buffers for the open files. After
  that, the OS is responsible for ensuring that the data is
  actually flushed to disk.

  since: 1.0.0

  </details>

  **C implementation:** [H5F.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-957)

  Source: [H5F.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-945) · [H5Fpublic.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-554) · [LMX adapter: document.lm2:46252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46252)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bf28aff92288c49d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L43841)

  ------------------------------------------------------------------------- Function: H5Fflush_async

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L43841):**

  ```lm2
  document\hdf5\hdf5\H5Fflush_async(input_app_file input_app_func input_app_line input_object_id input_scope input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Fflush

  </details>

  **C implementation:** [H5F.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-982)

  Source: [H5F.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-971) · [H5Fpublic.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-598) · [LMX adapter: document.lm2:43820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43820)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_095c461150917489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41991)

  Internal API routines

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41991):**

  ```lm2
  document\hdf5\hdf5\H5Fformat_convert(input_fid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Fformat_convert (Internal)

  Purpose:     Downgrade the superblock version to v2 and
  downgrade persistent file space to non-persistent
  for 1.8 library.

  </details>

  **C implementation:** [H5F.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2447)

  Source: [H5F.c:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2435) · [H5Fpublic.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1875) · [LMX adapter: document.lm2:41983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41983)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f21d069568a1b6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42003)

  ------------------------------------------------------------------------- Function: H5Fget_access_plist

  **Result:** Success:    Object ID for a copy of the file access
  property list.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42003):**

  ```lm2
  document\hdf5\hdf5\H5Fget_access_plist(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the file access property list of the
  specified file.

  NOTE: Make sure that, if you are going to overwrite
  information in the copied property list that was
  previously opened and assigned to the property list, then
  you must close it before overwriting the values.

  </details>

  **C implementation:** [H5F.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-152)

  Source: [H5F.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-133) · [H5Fpublic.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-726) · [LMX adapter: document.lm2:41995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_54b1e1963ed19e3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42011)

  ------------------------------------------------------------------------- Function: H5Fget_create_plist

  **Result:** Success:    Object ID for a copy of the file creation
  property list.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42011):**

  ```lm2
  document\hdf5\hdf5\H5Fget_create_plist(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Get an ID for a copy of the file-creation property list for
  this file. This function returns an ID with a copy of the
  properties used to create a file.

  </details>

  **C implementation:** [H5F.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-106)

  Source: [H5F.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-91) · [H5Fpublic.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-706) · [LMX adapter: document.lm2:41995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4ac45640f56b4e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54290)

  H5Fget_dset_no_attrs_hint() retrieves the no dataset attributes hint setting for the file specified by the file identifier \p file_id. This setting is used to inform the library to create minimized dataset object headers when `true.`

  **Result:** \herr_t

  **Call shape [`H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54290):**

  ```lm2
  document\hdf5\hdf5\H5Fget_dset_no_attrs_hint(input_file_id input_minimize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The setting's value is returned in the boolean pointer minimized.

  since: 1.10.5

  </details>

  **C implementation:** [H5F.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2683)

  Source: [H5Fpublic.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1728) · [LMX adapter: document.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54278) · [H5Fpublic.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1750) · [LMX adapter: document.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54278)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_96dfa0f0d2d037a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L53895)

  H5Fget_eoa() retrieves the file's EOA and returns it in the parameter eoa.

  **Result:** \herr_t

  **Call shape [`H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L53895):**

  ```lm2
  document\hdf5\hdf5\H5Fget_eoa(input_file_id input_eoa)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.2

  </details>

  **C implementation:** [H5F.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2606)

  Source: [H5Fpublic.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-999) · [LMX adapter: document.lm2:53886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53886) · [H5Fpublic.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1015) · [LMX adapter: document.lm2:53886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53886)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1ebf2a970d08f18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53406)

  H5Fget_file_image() retrieves a copy of the image of an existing, open file. This routine can be used with files opened using the SEC2 (or POSIX), STDIO, and Core (or Memory) virtual file drivers (VFDs).

  **Result:** ssize_t

  **Call shape [`H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53406):**

  ```lm2
  document\hdf5\hdf5\H5Fget_file_image(input_file_id input_buf_ptr input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the return value of H5Fget_file_image() is a positive value, it
  will be the length in bytes of the buffer required to store the
  file image. So if the file size is unknown, it can be safely
  determined with an initial H5Fget_file_image() call with buf_ptr
  set to NULL. The file image can then be retrieved with a second
  H5Fget_file_image() call with `buf_len` set to the initial call's
  return value.

  While the current file size can also be retrieved with
  H5Fget_filesize(), that call may produce a larger value than is
  needed. The value returned by H5Fget_filesize() includes the user
  block, if it exists, and any unallocated space at the end of the
  file. It is safe in all situations to get the file size with
  H5Fget_file_image() and it often produces a value that is more
  appropriate for the size of a file image buffer.

  H5FIM_UG before using this feature set.

  note: \Bold{Recommended Reading:} This function is part of the file image
  operations feature set. It is highly recommended to study the guide
  attention: H5Pget_file_image() will fail, returning a negative value, if the
  file is too large for the supplied buffer.

  see: H5LTopen_file_image(), H5Pset_file_image(), H5Pget_file_image(),
  H5Pset_file_image_callbacks(), H5Pget_file_image_callbacks()

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1725)

  Source: [H5Fpublic.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1035) · [LMX adapter: document.lm2:53392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53392) · [H5Fpublic.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1084) · [LMX adapter: document.lm2:53392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53392)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_eb92882fddcbd555).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L55347)

  H5Fget_fileno() retrieves a file number for a file specified by the file identifier `file_id` and the pointer `fnumber` to the file number.

  **Result:** \herr_t

  **Call shape [`H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L55347):**

  ```lm2
  document\hdf5\hdf5\H5Fget_fileno(input_file_id input_fileno)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This file number is the same for all open instances of the same
  file, as long as 1. The active VFD implements the file comparison operator,
  and 2. The current filesystem is able to determine if the same file is opened more
  than once. If these conditions are not met, it is the application's
  responsibility to avoid opening multiple handles into the same file,
  which results in undefined behavior.

  since: 1.12.0

  </details>

  **C implementation:** [H5F.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1579)

  Source: [H5Fpublic.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-771) · [LMX adapter: document.lm2:55337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55337) · [H5Fpublic.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-795) · [LMX adapter: document.lm2:55337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55337)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7b5991f02a95d264).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L54009)

  H5Fget_filesize() returns the size of the HDF5 file specified by file_id.

  **Result:** \herr_t

  **Call shape [`H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L54009):**

  ```lm2
  document\hdf5\hdf5\H5Fget_filesize(input_file_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned size is that of the entire file, as opposed to only
  the HDF5 portion of the file. I.e., size includes the user block,
  if any, the HDF5 portion of the file, and any data that may have
  been appended beyond the data written through the HDF5 library.

  since: 1.6.3

  </details>

  **C implementation:** [H5F.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1659)

  Source: [H5Fpublic.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-977) · [LMX adapter: document.lm2:54000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54000) · [H5Fpublic.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-998) · [LMX adapter: document.lm2:54000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54000)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a1c158e948175af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L46247)

  H5Fget_free_sections() retrieves free-space section information for the free-space manager with type that is associated with file file_id. If type is #H5FD_MEM_DEFAULT, this routine retrieves free-space section information for all the free-space managers in the file.

  **Result:** Returns the number of free-space sections for the specified
  free-space manager in the file; otherwise returns a negative value.

  **Call shape [`H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L46247):**

  ```lm2
  document\hdf5\hdf5\H5Fget_free_sections(input_file_id input_type input_nsects input_sect_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for `type` are the following:
  \mem_types

  H5F_sect_info_t is defined as follows (in H5Fpublic.h):
  this H5F_sect_info_t_snip

  This routine retrieves free-space section information for `nsects`
  sections or, at most, the maximum number of sections in the specified
  free-space manager. If the number of sections is not known, a
  preliminary H5Fget_free_sections() call can be made by setting \p
  sect_info to NULL and the total number of free-space sections for
  the specified free-space manager will be returned. Users can then
  allocate space for entries in `sect_info`, each of which is
  defined as an H5F_sect_info_t `struct.`

  The library fails to retrieve the file creation property list
  associated with `file_id.`
  If the parameter `sect_info` is non-null, but the parameter
  nsects is equal to 0.
  The library fails to retrieve free-space section information
  for the file.

  attention: \Bold{Failure Modes:} This routine will fail when the following
  is true:
  since: 1.10.0

  </details>

  **C implementation:** [H5F.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2147)

  Source: [H5Fpublic.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1416) · [LMX adapter: document.lm2:46230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46230) · [H5Fpublic.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1463) · [LMX adapter: document.lm2:46230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6d0414ea3de0a5f3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L42097)

  ------------------------------------------------------------------------- Function: H5Fget_freespace

  **Result:** Success:    Amount of free space for type
  Failure:    -1
  -------------------------------------------------------------------------

  **Call shape [`H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L42097):**

  ```lm2
  document\hdf5\hdf5\H5Fget_freespace(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Retrieves the amount of free space in the file.

  </details>

  **C implementation:** [H5F.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1617)

  Source: [H5F.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1607) · [H5Fpublic.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-953) · [LMX adapter: document.lm2:42089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42089)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7c1eedb96395364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L53001)

  H5Fget_info1() returns global information for the file associated with the object identifier `obj_id` in the H5F_info1_t `struct` named `file_info.`

  **Result:** \herr_t

  **Call shape [`H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L53001):**

  ```lm2
  document\hdf5\hdf5\H5Fget_info1(input_obj_id input_file_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  obj_id is an identifier for any object in the file of interest.

  H5F_info1_t struct is defined in H5Fpublic.h as follows:
  this H5F_info1_t_snip

  super_ext_size is the size of the superblock extension.

  The `sohm` sub-struct contains shared object header message
  information as follows:
  `hdr_size` is the size of the shared object header message.
  `msgs_info` is an H5_ih_info_t struct defined in H5public.h as
  follows: \snippet H5public.h H5_ih_info_t_snip

  `index_size` is the summed size of all the shared object
  header indexes. Each index might be either a B-tree or
  a list.

  1.10.0 Function H5Fget_info() renamed to H5Fget_info1() and
  deprecated in this release.

  deprecated: This function has been renamed from H5Fget_info() and is
  deprecated in favor of the macro #H5Fget_info or the function
  H5Fget_info2().

  since: 1.8.0

  </details>

  **C implementation:** [H5Fdeprec.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-86)

  Source: [H5Fpublic.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1926) · [LMX adapter: document.lm2:52990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52990) · [H5Fpublic.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1967) · [LMX adapter: document.lm2:52990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52990)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_978780a7ee6f913d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L53017)

  H5Fget_info2() returns global information for the file associated with the object identifier `obj_id` in the H5F_info2_t `struct` named `file_info.`

  **Result:** \herr_t

  **Call shape [`H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L53017):**

  ```lm2
  document\hdf5\hdf5\H5Fget_info2(input_obj_id input_file_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  obj_id is an identifier for any object in the file of interest.

  H5F_info2_t struct is defined in H5Fpublic.h as follows:
  this H5F_info2_t_snip

  The `super` sub-struct contains the following information:
  `vers` is the version number of the superblock.
  `super_size` is the size of the superblock.
  `super_ext_size` is the size of the superblock extension.

  The `free` sub-struct contains the following information:
  vers is the version number of the free-space manager.
  `hdr_size` is the size of the free-space manager header.
  `tot_space` is the total amount of free space in the file.

  The `sohm` sub-struct contains shared object header message
  information as follows:
  `vers` is the version number of the shared object header information.
  `hdr_size` is the size of the shared object header message.
  `msgs_info` is an H5_ih_info_t struct defined in H5public.h as
  follows: \snippet H5public.h H5_ih_info_t_snip
  `index_size` is the summed size of all the shared object
  header indexes. Each index might be either a B-tree or
  a list.
  `heap_size` is the size of the heap.

  since: 1.10.0

  </details>

  **C implementation:** [H5F.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2055)

  Source: [H5Fpublic.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1253) · [LMX adapter: document.lm2:53006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53006) · [H5Fpublic.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1297) · [LMX adapter: document.lm2:53006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53006)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f31808ec218a2b06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L54945)

  Given the identifier of an open file, `file_id`, H5Fget_intent() retrieves the intended access mode" flag passed with H5Fopen() when the file was opened.

  **Result:** \herr_t

  **Call shape [`H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L54945):**

  ```lm2
  document\hdf5\hdf5\H5Fget_intent(input_file_id input_intent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The value of the flag is returned in `intent.` Valid values are as
  follows:
  \file_access

  1.10.0 Function enhanced to work with SWMR functionality.

  note: The function will not return an error if intent is NULL; it will
  simply do nothing.

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1540)

  Source: [H5Fpublic.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-744) · [LMX adapter: document.lm2:54935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54935) · [H5Fpublic.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-770) · [LMX adapter: document.lm2:54935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54935)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_293099838c7f0f79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52435)

  H5AC-cache-config-t "here". H5Fget_mdc_config() loads the current metadata cache configuration into the instance of H5AC_cache_config_t pointed to by the `config_ptr` parameter.\n The fields of the H5AC_cache_config_t structure are shown below: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52435):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_config(input_file_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The `in` direction applies only to the H5AC_cache_config_t::version
  field. All other fields are out parameters.

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1772)

  Source: [H5Fpublic.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1085) · [LMX adapter: document.lm2:52423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52423) · [H5Fpublic.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1110) · [LMX adapter: document.lm2:52423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5b17ea7bb213051c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L53863)

  hit_rate_ptr is undefined if the API call fails H5Fget_mdc_hit_rate() queries the metadata cache of the target file to obtain its hit rate {(cache hits / (cache hits + cache misses))} since the last time hit rate statistics were reset. If the cache has not been accessed since the last time the hit rate stats were reset, the hit rate is defined to be 0.0.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L53863):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_hit_rate(input_file_id input_hit_rate_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The hit rate stats can be reset either manually (via H5Freset_mdc_hit_rate_stats()), or
  automatically. If the cache's adaptive resize code is enabled, the hit rate stats will be
  reset once per epoch. If they are reset manually as well, the cache may behave oddly.

  See the overview of the metadata cache in the special topics section of the user manual for
  details on the metadata cache and its adaptive resize algorithms.

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1853)

  Source: [H5Fpublic.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1132) · [LMX adapter: document.lm2:53851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53851) · [H5Fpublic.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1157) · [LMX adapter: document.lm2:53851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0732832a0de3447a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L53911)

  H5Fget_mdc_image_info() returns information about a cache image if it exists.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L53911):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_image_info(input_file_id input_image_addr input_image_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When an HDF5 file is opened in Read/Write mode, any metadata cache image will
  be read and deleted from the file on the first metadata cache access (or, if
  persistent free space managers are enabled, on the first file space
  allocation / deallocation, or read of free space manager status, whichever
  comes first).

  Thus, if the file is opened Read/Write, H5Fget_mdc_image_info() should be called
  immediately after file open and before any other operation. If H5Fget_mdc_image_info()
  is called after the cache image is loaded, it will correctly report that no cache image
  exists, as the image will have already been read and deleted from the file. In the Read Only
  case, the function may be called at any time, as any cache image will not be deleted
  from the file.

  since: 1.10.1

  </details>

  **C implementation:** [H5F.c:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2567)

  Source: [H5Fpublic.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1697) · [LMX adapter: document.lm2:53900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53900) · [H5Fpublic.h:1727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1727) · [LMX adapter: document.lm2:53900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a83e1f550ec89891).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L54481)

  The metadata cache is a central part of the HDF5 library through which all \Emph{file metadata} reads and writes take place. File metadata is normally invisible to the user and is used by the library for purposes such as locating and indexing data. File metadata should not be confused with user metadata, which consists of attributes created by users and attached to HDF5 objects such as datasets via H5A API calls.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L54481):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_logging_status(input_file_id input_is_enabled input_is_currently_logging)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the complexity of the cache, a trace/logging feature has been
  created that can be used by HDF5 developers for debugging and performance
  analysis. The functions that control this functionality will normally be
  of use to a very limited number of developers outside of The HDF Group.
  The functions have been documented to help users create logs that can
  be sent with bug reports.

  Control of the log functionality is straightforward. Logging is enabled
  via the H5Pset_mdc_log_options() function, which will modify the file
  access property list used to open or create a file. This function has
  a flag that determines whether logging begins at file open or starts
  in a paused state. Log messages can then be controlled via the
  H5Fstart_mdc_logging() and H5Fstop_mdc_logging() functions.
  H5Pget_mdc_log_options() can be used to examine a file access property
  list, and H5Fget_mdc_logging_status() will return the current state of
  the logging flags.

  The log format is described in the \ref_rfc20140224 document.

  note: Unlike H5Fstart_mdc_logging() and H5Fstop_mdc_logging(), this function can
  be called on any open file identifier.

  since: 1.10.0

  </details>

  **C implementation:** [H5F.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2364)

  Source: [H5Fpublic.h:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1609) · [LMX adapter: document.lm2:54467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54467) · [H5Fpublic.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1651) · [LMX adapter: document.lm2:54467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54467)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21a02e824fb35fe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L54852)

  H5Fget_mdc_size() queries the metadata cache of the target file for the desired size information, and returns this information in the locations indicated by the pointer parameters. If any pointer parameter is NULL, the associated data is not returned.

  **Result:** \herr_t

  **Call shape [`H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L54852):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_size(input_file_id input_max_size_ptr input_min_clean_size_ptr input_cur_size_ptr input_cur_num_entries_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the API call fails, the values returned via the pointer parameters are undefined.

  If adaptive cache resizing is enabled, the cache maximum size and minimum clean size
  may change at the end of each epoch. Current size and current number of entries can
  change on each cache access.

  Current size can exceed maximum size under certain conditions. See the overview of the
  metadata cache in the special topics section of the user manual for a discussion of this.

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1895)

  Source: [H5Fpublic.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1158) · [LMX adapter: document.lm2:54831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54831) · [H5Fpublic.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1190) · [LMX adapter: document.lm2:54831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54831)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b5561c4998af8dfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L53050)

  \Bold{Failure Modes:} When the input identifier is not a file identifier. When the pointer to the output structure is NULL. When the memory allocation for `retries` failed.

  **Result:** \herr_t\n

  **Call shape [`H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L53050):**

  ```lm2
  document\hdf5\hdf5\H5Fget_metadata_read_retry_info(input_file_id input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Fget_metadata_read_retry_info() retrieves information regarding the number
  of read retries for metadata entries with checksum for the file `file_id.`
  This information is reported in the H5F_retry_info_t struct defined in
  H5Fpublic.h as follows:
  this H5F_retry_info_t_snip
  nbins is the number of bins for each `retries`[i] of metadata entry `i.`
  It is calculated based on the current number of read attempts used in the
  library and logarithmic base 10.

  If read retries are incurred for a metadata entry `i`, the library will
  allocate memory for \TText{retries[i] (nbins * sizeof(uint32_t)} and store
  the collection of retries there. If there are no retries for a metadata entry
  i, \TText{retries[i]} will be NULL. After a call to this routine, users should
  free each \TText{retries[i]} that is non-NULL, otherwise resource leak will occur.

  For the library default read attempts of 100 for SWMR access, nbins will be 2
  as depicted below:
  \TText{retries[i][0]} is the number of 1 to 9 read retries.
  \TText{retries[i][1]} is the number of 10 to 99 read retries.
  For the library default read attempts of 1 for non-SWMR access, `nbins` will
  be 0 and each \TText{retries[i]} will be NULL.

  The following table lists the 21 metadata entries of \TText{retries[]}:
  <table>
  <tr>
  <th>Index for \TText{retries[]}</th>
  <th>Metadata entries<sup>*</sup></th>
  </tr>
  <tr><td>0</td><td>Object header (version 2)</td></tr>
  <tr><td>1</td><td>Object header chunk (version 2)</td></tr>
  <tr><td>2</td><td>B-tree header (version 2)</td></tr>
  <tr><td>3</td><td>B-tree internal node (version 2)</td></tr>
  <tr><td>4</td><td>B-tree leaf node (version 2)</td></tr>
  <tr><td>5</td><td>Fractal heap header</td></tr>
  <tr><td>6</td><td>Fractal heap direct block (optional checksum)</td></tr>
  <tr><td>7</td><td>Fractal heap indirect block</td></tr>
  <tr><td>8</td><td>Free-space header</td></tr>
  <tr><td>9</td><td>Free-space sections</td></tr>
  <tr><td>10</td><td>Shared object header message table</td></tr>
  <tr><td>11</td><td>Shared message record list</td></tr>
  <tr><td>12</td><td>Extensive array header</td></tr>
  <tr><td>13</td><td>Extensive array index block</td></tr>
  <tr><td>14</td><td>Extensive array super block</td></tr>
  <tr><td>15</td><td>Extensive array data block</td></tr>
  <tr><td>16</td><td>Extensive array data block page</td></tr>
  <tr><td>17</td><td>Fixed array super block</td></tr>
  <tr><td>18</td><td>Fixed array data block</td></tr>
  <tr><td>19</td><td>Fixed array data block page</td></tr>
  <tr><td>20</td><td>File's superblock (version 2)</td></tr>
  <tr><td colspan=2><sup>*</sup> All entries are of version 0 (zero) unless indicated
  otherwise.</td></tr>
  </table>

  note: On a system that is not atomic, the library might possibly read inconsistent
  metadata with checksum when performing single-writer/multiple-reader (SWMR)
  operations for an HDF5 file. Upon encountering such situations, the library
  will try reading the metadata again for a set number of times to attempt to
  obtain consistent data.

  The maximum number of read attempts used by the library
  will be either the value set via H5Pset_metadata_read_attempts() or the library
  default value when a value is not set.\n
  When the current number of metadata read attempts used in the library is unable
  to remedy the reading of inconsistent metadata on a system, the user can assess
  the information obtained via this routine to derive a different maximum value. The information can also be helpful for debugging purposes to identify potential
  issues with metadata flush dependencies and SWMR implementation in general.

  since: 1.10.0

  </details>

  **C implementation:** [H5F.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2104)

  Source: [H5Fpublic.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1298) · [LMX adapter: document.lm2:53039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53039) · [H5Fpublic.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1382) · [LMX adapter: document.lm2:53039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_82c3c8e2c791a08d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L54274)

  1 -- MPI file access is set to atomic mode. 0 -- MPI file access is set to nonatomic mode. H5Fget_mpi_atomicity() retrieves the current consistency semantics mode for data access for the file `file_id.`

  **Result:** \herr_t

  **Call shape [`H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L54274):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mpi_atomicity(input_file_id input_flag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Upon successful return, `flag` will be set to `1` if file access is set
  to atomic mode and `0` if file access is set to nonatomic mode.

  see: \ref_cons_semantics

  since: 1.8.9

  </details>

  **C implementation:** [H5Fmpi.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=en#line-320)

  Source: [H5Fpublic.h:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1849) · [LMX adapter: document.lm2:54264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54264) · [H5Fpublic.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1871) · [LMX adapter: document.lm2:54264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54264)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d73e42eaccf71cb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53576)

  H5Fget_name() retrieves the name of the file to which the object \p obj_id belongs. The object can be a file, group, dataset, attribute, or named datatype.

  **Result:** Returns the length of the file name if successful; otherwise returns
  a negative value.

  **Call shape [`H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53576):**

  ```lm2
  document\hdf5\hdf5\H5Fget_name(input_obj_id input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Up to `size` characters of the file name are returned in `name`;
  additional characters, if any, are not returned to the user
  application.

  \details_namelen{file,H5Fget_name}

  If an error occurs, the buffer pointed to by `name` is unchanged
  and the function returns a negative value.

  since: 1.6.3

  </details>

  **C implementation:** [H5F.c:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1999)

  Source: [H5Fpublic.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1222) · [LMX adapter: document.lm2:53563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53563) · [H5Fpublic.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1252) · [LMX adapter: document.lm2:53563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53563)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4ef7a37741466731).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L56003)

  Given the identifier of an open file, file_id, and the desired object types, types, H5Fget_obj_count() returns the number of open object identifiers for the file.

  **Result:** Returns the number of open objects if successful; otherwise returns
  a negative value.

  Success:    The number of opened object IDs

  Failure:    -1

  -------------------------------------------------------------------------

  **Call shape [`H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L56003):**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_count(input_file_id input_types)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To retrieve a count of open identifiers for open objects in all
  HDF5 application files that are currently open, as well as transient
  datatype objects that are not associated with any file, pass the value
  #H5F_OBJ_ALL in `file_id.`

  The types of objects to be counted are specified in types as
  follows:
  \obj_types

  Multiple object types can be combined with the
  logical `OR` operator (|). For example, the expression
  (#H5F_OBJ_DATASET|#H5F_OBJ_GROUP) would call for datasets and
  groups.

  1.6.8, 1.8.2 Function return type changed to `ssize_t.`
  1.6.5 #H5F_OBJ_LOCAL has been added as a qualifier on the types
  of objects to be counted. #H5F_OBJ_LOCAL restricts the
  search to objects opened through current file identifier.

  -------------------------------------------------------------------------
  Function:    H5Fget_obj_count

  Purpose:     Public function returning the number of opened object IDs
  (files, datasets, groups and datatypes) in the same file.

  since: 1.6.0

  </details>

  **C implementation:** [H5F.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-216)

  Source: [H5F.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-203) · [H5Fpublic.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-796) · [LMX adapter: document.lm2:55991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55991)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_548dcee9e495addc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L56600)

  ------------------------------------------------------------------------- obj_id_list Given the file identifier `file_id` and the type of objects to be identified, types, H5Fget_obj_ids() returns the list of identifiers for all open HDF5 objects fitting the specified criteria.

  **Result:** Returns number of objects placed into `obj_id_list` if successful;
  otherwise returns a negative value.

  **Call shape [`H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L56600):**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_ids(input_file_id input_types input_max_objs input_obj_id_list)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To retrieve identifiers for open objects in all HDF5 application
  files that are currently open, pass the value #H5F_OBJ_ALL in
  file_id.

  The types of object identifiers to be retrieved are specified in
  types using the codes listed for the same parameter in
  H5Fget_obj_count().

  To retrieve a count of open objects, use the H5Fget_obj_count()
  function. This count can be used to set the `max_objs` parameter.

  1.8.2 Function return type changed to `ssize_t` and \p
  max_objs parameter datatype changed to `size_t.`
  1.6.8 Function return type changed to `ssize_t` and \p
  max_objs parameter datatype changed to `size_t.`

  since: 1.6.0

  </details>

  **C implementation:** [H5F.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-333)

  Source: [H5Fpublic.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-834) · [LMX adapter: document.lm2:56585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56585) · [H5Fpublic.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-872) · [LMX adapter: document.lm2:56585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7be5834c5b4abfc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L56341)

  H5Fget_page_buffering_stats() retrieves page buffering statistics such as the number of metadata and raw data accesses (`accesses`), hits (`hits`), misses (`misses`), evictions (`evictions`), and accesses that bypass the page buffer (`bypasses`).

  **Result:** \herr_t

  **Call shape [`H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L56341):**

  ```lm2
  document\hdf5\hdf5\H5Fget_page_buffering_stats(input_file_id input_accesses input_hits input_misses input_evictions input_bypasses)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.10.1

  </details>

  **C implementation:** [H5F.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2519)

  Source: [H5Fpublic.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1668) · [LMX adapter: document.lm2:56318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56318) · [H5Fpublic.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1695) · [LMX adapter: document.lm2:56318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24277aa8f56d16e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L51520)

  Given the file identifier `file_id` and the file access property list `fapl_id`, H5Fget_vfd_handle() returns a pointer to the file handle from the low-level file driver currently being used by the HDF5 library for file I/O.

  **Result:** \herr_t

  **Call shape [`H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L51520):**

  ```lm2
  document\hdf5\hdf5\H5Fget_vfd_handle(input_file_id input_fapl input_file_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  FAMILY driver and H5Pset_multi_type() for the `MULTI` driver

  note: For most drivers, the value of `fapl_id` will be #H5P_DEFAULT. For
  the `FAMILY` or `MULTI` drivers, this value should be defined
  through the property list functions: H5Pset_family_offset() for the
  since: 1.6.0

  </details>

  **C implementation:** [H5F.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-422)

  Source: [H5Fpublic.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-873) · [LMX adapter: document.lm2:51508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51508) · [H5Fpublic.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-898) · [LMX adapter: document.lm2:51508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51508)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_87c9fbbf74e7ac55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L51765)

  H5Fincrement_filesize() sets the file's EOA to the maximum of (EOA, EOF) + `increment.` The EOA is the end-of-file address stored in the file's superblock while EOF is the file's actual end-of-file.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L51765):**

  ```lm2
  document\hdf5\hdf5\H5Fincrement_filesize(input_file_id input_increment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Fincrement_filesize

  Purpose:     Set the EOA for the file to the maximum of (EOA, EOF) + increment

  since: 1.10.2

  </details>

  **C implementation:** [H5F.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2646)

  Source: [H5F.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2636) · [H5Fpublic.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1016) · [LMX adapter: document.lm2:51754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51754)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0edb165397e99a80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L45552)

  H5Fis_accessible() checks if the file specified by \p container_name can be opened with the file access property list fapl_id.

  **Result:** \htri_t

  Success:    true/false
  Failure:    -1 (includes file does not exist)

  -------------------------------------------------------------------------

  **Call shape [`H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L45552):**

  ```lm2
  document\hdf5\hdf5\H5Fis_accessible(input_container_name input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \unicode_filename_note

  -------------------------------------------------------------------------
  Function:    H5Fis_accessible

  Purpose:     Check if the file can be opened with the given fapl.

  note: The H5Fis_accessible() function enables files to be checked with a
  given file access property list, unlike H5Fis_hdf5(), which only uses
  the default file driver when opening a file.
  since: 1.12.0

  </details>

  **C implementation:** [H5F.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-464)

  Source: [H5F.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-453) · [H5Fpublic.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-266) · [LMX adapter: document.lm2:45541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45541)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a7da4f202853f2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L41447)

  H5Fis_hdf5() determines whether a file is in the HDF5 format.

  **Result:** \htri_t

  true/false/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L41447):**

  ```lm2
  document\hdf5\hdf5\H5Fis_hdf5(input_file_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  \unicode_filename_note

  -------------------------------------------------------------------------
  Function:    H5Fis_hdf5

  Purpose:     Check the file signature to detect an HDF5 file.

  Bugs:        This function is not robust: it only uses the default file
  driver when attempting to open the file when in fact it
  should use all known file drivers.

  since: 1.0.0
  deprecated: 1.12.0 Deprecated in favor of the function H5Fis_accessible()

  </details>

  **C implementation:** [H5Fdeprec.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-144)

  Source: [H5Fdeprec.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-130) · [H5Fpublic.h:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1983) · [LMX adapter: document.lm2:41440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41440)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b98dd3332971455f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L49596)

  H5Fmount() mounts the file specified by `child` onto the object specified by `loc` and `name` using the mount properties `plist` If the object specified by `loc` is a dataset, named datatype or attribute, then the file will be mounted at the location where the attribute, dataset, or named datatype is attached.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L49596):**

  ```lm2
  document\hdf5\hdf5\H5Fmount(input_loc_id input_name input_child input_plist)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example
  H5F_examples.c mount

  -------------------------------------------------------------------------
  Function:    H5Fmount

  Purpose:     Mount file CHILD_ID onto the group specified by LOC_ID and
  NAME using mount properties PLIST_ID.

  note: To date, no file mount properties have been defined in HDF5. The
  proper value to pass for `plist` is #H5P_DEFAULT, indicating the
  default file mount property list.

  since: 1.0.0

  </details>

  **C implementation:** [H5F.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1183)

  Source: [H5F.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1172) · [H5Fpublic.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-899) · [LMX adapter: document.lm2:49580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-49580)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef3ff4d8979966b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L45683)

  {it is neither tested nor supported} for use in applications. \fapl_id H5Fopen() is the primary function for accessing existing HDF5 files. This function opens the named file in the specified access mode and with the specified access property list.

  **Result:** \hid_t{file}

  Success:    A file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L45683):**

  ```lm2
  document\hdf5\hdf5\H5Fopen(input_filename input_flags input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that H5Fopen() does not create a file if it does not already
  exist; see H5Fcreate().

  The `filename` parameter specifies the name of the file to be
  opened.

  The `fapl_id` parameter specifies the file access property list.
  The use of #H5P_DEFAULT specifies that default I/O access properties
  are to be used.

  The `flags` parameter specifies whether the file will be opened in
  read-write or read-only mode, #H5F_ACC_RDWR or #H5F_ACC_RDONLY,
  respectively. More complex behaviors of file access are controlled
  through the file-access property list.

  The return value is a file identifier for the open file; this file
  identifier should be closed by calling H5Fclose() when it is no
  longer needed.

  Example
  H5F_examples.c open

  \unicode_filename_note

  1.10.0 The #H5F_ACC_SWMR_WRITE and #H5F_ACC_SWMR_READ flags were added.

  -------------------------------------------------------------------------
  Function:    H5Fopen

  Purpose:     This is the primary function for accessing existing HDF5
  files.  The FLAGS argument determines whether writing to an
  existing file will be allowed or not.  All flags may be
  combined with the bit-wise OR operator (`|') to change the
  behavior of the file open call.  The more complex behaviors
  of a file's access are controlled through the file-access
  property list.

  See Also:    H5Fpublic.h for a list of possible values for FLAGS.

  note: #H5F_ACC_RDWR and #H5F_ACC_RDONLY are mutually exclusive; use
  exactly one.
  attention: \Bold{Special cases — Multiple opens:} A file can often be opened
  with a new H5Fopen() call without closing an already-open
  identifier established in a previous H5Fopen() or H5Fcreate()
  call. Each such H5Fopen() call will return a unique identifier
  and the file can be accessed through any of these identifiers as
  long as the identifier remains valid.

  In such multiply-opened
  cases, the open calls must use the same flags argument and the
  file access property lists must use the same file close degree
  property setting (see the external link discussion below and
  H5Pset_fclose_degree()).\n
  In some cases, such as files on a local Unix file system, the
  HDF5 library can detect that a file is multiply opened and will
  maintain coherent access among the file identifiers.\n
  But in many other cases, such as parallel file systems or
  networked file systems, it is not always possible to detect
  multiple opens of the same physical file.

  In such cases, HDF5
  will treat the file identifiers as though they are accessing
  different files and will be unable to maintain coherent access. Errors are likely to result in these cases. While unlikely, the
  HDF5 library may not be able to detect, and thus report,
  such errors.\n
  It is generally recommended that applications avoid multiple
  opens of the same file.

  attention: \Bold{Special restriction on multiple opens of a file first
  opened by means of an external link:} When an external link is
  followed, the external file is always opened with the weak file
  close degree property setting, #H5F_CLOSE_WEAK (see
  H5Lcreate_external() and H5Pset_fclose_degree()). If the file is
  reopened with H5Fopen while it remains held open from such an
  external link call, the file access property list used in the
  open call must include the file close degree setting
  #H5F_CLOSE_WEAK or the open will fail.

  since: 1.0.0

  see: H5Fclose()

  </details>

  **C implementation:** [H5F.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-812)

  Source: [H5F.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-792) · [H5Fpublic.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-396) · [LMX adapter: document.lm2:45664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45664)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e666fdf2acb650f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L43785)

  ------------------------------------------------------------------------- Function: H5Fopen_async

  **Result:** Success:    A file ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L43785):**

  ```lm2
  document\hdf5\hdf5\H5Fopen_async(input_app_file input_app_func input_app_line input_filename input_flags input_access_plist input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Fopen

  See Also:    H5Fpublic.h for a list of possible values for FLAGS.

  </details>

  **C implementation:** [H5F.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-848)

  Source: [H5F.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-835) · [H5Fpublic.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-507) · [LMX adapter: document.lm2:43765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43765)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c2aab4eb3725b1b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L42021)

  H5Freopen() returns a new file identifier for an already-open HDF5 file, as specified by `file_id.` Both identifiers share caches and other information. The only difference between the identifiers is that the new identifier is not mounted anywhere and no files are mounted on it.

  **Result:** \hid_t{file}

  Success:    New file ID

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L42021):**

  ```lm2
  document\hdf5\hdf5\H5Freopen(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new file identifier should be closed by calling H5Fclose() when
  it is no longer needed.

  file_id then use H5Freopen() on `file_id` to reopen it.

  -------------------------------------------------------------------------
  Function:    H5Freopen

  Purpose:     Reopen a file.  The new file handle which is returned points
  to the same file as the specified file handle.  Both handles
  share caches and other information.  The only difference
  between the handles is that the new handle is not mounted
  anywhere and no files are mounted on it.

  note: Note that there is no circumstance under which H5Freopen() can
  actually open a closed file; the file must already be open and have an
  active `file_id.` E.g., one cannot close a file with H5Fclose() on
  since: 1.0.0

  </details>

  **C implementation:** [H5F.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1440)

  Source: [H5F.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1424) · [H5Fpublic.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-512) · [LMX adapter: document.lm2:41995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e8707c2b8d3af2ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L44901)

  ------------------------------------------------------------------------- Function: H5Freopen_async

  **Result:** Success:    A file ID
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L44901):**

  ```lm2
  document\hdf5\hdf5\H5Freopen_async(input_app_file input_app_func input_app_line input_file_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Freopen

  See Also:    H5Fpublic.h for a list of possible values for FLAGS.

  </details>

  **C implementation:** [H5F.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1477)

  Source: [H5F.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1464) · [H5Fpublic.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-549) · [LMX adapter: document.lm2:44882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44882)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_23c8460eff981adf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L42050)

  H5Freset_mdc_hit_rate_stats() resets the hit rate statistics counters in the metadata cache associated with the specified file.

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L42050):**

  ```lm2
  document\hdf5\hdf5\H5Freset_mdc_hit_rate_stats(input_file_id)
  ```

  <a id="worked-capi_32ea39a0d9208496"></a>
  **LMX example · `H5Freset_mdc_hit_rate_stats`**

  Check the HDF5 status after `H5Freset_mdc_hit_rate_stats`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Freset_mdc_hit_rate_stats(file_id)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  If the adaptive cache resizing code is enabled, the hit rate statistics are reset at the beginning
  of each epoch. This API call allows you to do the same thing from your program.

  The adaptive cache resizing code may behave oddly if you use this call when adaptive cache resizing
  is enabled. However, the call should be useful if you choose to control metadata cache size from your
  program.

  See `TNMDC` for details about the metadata cache and the adaptive cache resizing
  algorithms. If you have not read, understood, and thought about the material covered in that
  documentation,
  you should not be using this API call.

  -------------------------------------------------------------------------
  Function:    H5Freset_mdc_hit_rate_stats

  Purpose:     Reset the hit rate statistic whose current value can
  be obtained via the H5Fget_mdc_hit_rate() call.  Note
  that this statistic will also be reset once per epoch
  by the automatic cache resize code if it is enabled.

  It is probably a bad idea to call this function unless
  you are controlling cache size from your program instead
  of using our cache size control code.

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1947)

  Source: [H5F.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1930) · [H5Fpublic.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1192) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_32ea39a0d9208496).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L42059)

  ------------------------------------------------------------------------- Function: H5Freset_page_buffering_stats

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L42059):**

  ```lm2
  document\hdf5\hdf5\H5Freset_page_buffering_stats(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Resets statistics for the page buffer layer.

  </details>

  **C implementation:** [H5F.c:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2485)

  Source: [H5F.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2475) · [H5Fpublic.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1652) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9041e9f960c041f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52238)

  H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier `file_id.` If the boolean flag `minimize` is set to `true`, then the library will create minimized dataset object headers in the file. {All} files that refer to the same file-on-disk will be affected by the most recent setting, regardless of the file identifier/handle (e.g., as returned by H5Fopen()).

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52238):**

  ```lm2
  document\hdf5\hdf5\H5Fset_dset_no_attrs_hint(input_file_id input_minimize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Fset_dset_no_attrs_hint() sets the no dataset attributes hint setting for the file specified by the file identifier `file_id.` If the boolean flag `minimize` is set to `true`, then the library will create minimized dataset object headers in the file. {All} files that refer to the same file-on-disk will be affected by the most recent setting, regardless of the file identifier/handle (e.g., as returned by H5Fopen()). By setting the minimize flag to `true`, the library expects that no attributes will be added to the dataset - attributes can be added, but they are appended with a continuation message, which can reduce performance.

  -------------------------------------------------------------------------
  Function:    H5Fset_dset_no_attrs_hint

  Purpose:     Set the file-level setting to create minimized dataset object
  headers.

  attention: This setting interacts with H5Pset_dset_no_attrs_hint(): if
  either is set to `true`, then the created dataset's object header
  will be minimized.

  since: 1.10.5

  </details>

  **C implementation:** [H5F.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2722)

  Source: [H5F.c:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2711) · [H5Fpublic.h:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1751) · [LMX adapter: document.lm2:52224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52224)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cda2da06944673d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L52220)

  ------------------------------------------------------------------------- Function: H5Fset_latest_format

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L52220):**

  ```lm2
  document\hdf5\hdf5\H5Fset_latest_format(input_file_id input_latest_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Enable switching between latest or non-latest format while
  a file is open.
  This is deprecated starting release 1.10.2 and is modified
  to call the private H5F_set_libver_bounds() to set the
  bounds.

  Before release 1.10.2, the library supports only two
  combinations of low/high bounds:
  (earliest, latest)
  (latest, latest)
  Thus, this public routine does the job in switching
  between the two combinations listed above.

  Starting release 1.10.2, we add v18 to the enumerated
  define H5F_libver_t and the library supports five combinations
  as below:
  (earliest, v18)
  (earliest, v10)
  (v18, v18)
  (v18, v10)
  (v10, v10)
  So we introduce the new public routine H5Fset_libver_bounds()
  in place of H5Fset_latest_format().
  See also RFC: Setting Bounds for Object Creation in HDF5 1.10.0.

  since: 1.10.1
  deprecated: 1.10.2 Deprecated in favor of the function H5Fset_libver_bounds()

  </details>

  **C implementation:** [H5Fdeprec.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-206)

  Source: [H5Fdeprec.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=en#line-173) · [H5Fpublic.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1968) · [LMX adapter: document.lm2:52210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1783cf5d672cd339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46207)

  H5Fset_libver_bounds() enables the switch of version bounds setting for an open file associated with `file_id.`

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46207):**

  ```lm2
  document\hdf5\hdf5\H5Fset_libver_bounds(input_file_id input_low input_high)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For the parameters `low` and `high`, see the description for
  H5Pset_libver_bounds().

  Example
  H5F_examples.c libver_bounds

  -------------------------------------------------------------------------
  Function:    H5Fset_libver_bounds

  Purpose:     Set to a different low and high bounds while a file is open.
  This public routine is introduced in place of
  H5Fset_latest_format() starting release 1.10.2.
  See explanation for H5Fset_latest_format() in H5Fdeprec.c.

  since: 1.10.2

  </details>

  **C implementation:** [H5F.c:2404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2404)

  Source: [H5F.c:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2391) · [H5Fpublic.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1488) · [LMX adapter: document.lm2:46195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_656ec2b81e9be546).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53625)

  H5AC-cache-config-t "here". H5Fset_mdc_config() attempts to configure the file's metadata cache according configuration supplied in `config_ptr.` H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53625):**

  ```lm2
  document\hdf5\hdf5\H5Fset_mdc_config(input_file_id input_config_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Fset_mdc_config

  Purpose:     Sets the current metadata cache automatic resize
  configuration, using the contents of the instance of
  H5AC_cache_config_t pointed to by config_ptr.

  since: 1.8.0

  </details>

  **C implementation:** [H5F.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1814)

  Source: [H5F.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1802) · [H5Fpublic.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1111) · [LMX adapter: document.lm2:53613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53613)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a41738113054e937).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L52206)

  `1` -- Sets MPI file access to atomic mode. `0` -- Sets MPI file access to nonatomic mode. Motivation H5Fset_mpi_atomicity() is applicable only in parallel environments using MPI I/O. The function is one of the tools used to ensure sequential consistency. This means that a set of operations will behave as though they were performed in a serial order consistent with the program order.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L52206):**

  ```lm2
  document\hdf5\hdf5\H5Fset_mpi_atomicity(input_file_id input_flag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Fset_mpi_atomicity() sets MPI consistency semantics for data access to the file,
  file_id.

  If `flag` is set to `1`, all file access operations will appear atomic, guaranteeing
  sequential consistency. If `flag` is set to `0`, enforcement of atomic file access
  will be turned off.

  H5Fset_mpi_atomicity() is a collective function and all participating processes must
  pass the same values for `file_id` and `flag.`

  This function is available only when the HDF5 library is configured with parallel support
  (\TText{HDF5_ENABLE_PARALLEL}). It is useful only when used with the #H5FD_MPIO driver
  (see H5Pset_fapl_mpio()).

  H5Fset_mpi_atomicity() calls \TText{MPI_File_set_atomicity} underneath and is not supported
  if the execution platform does not support \TText{MPI_File_set_atomicity}. When it is
  supported and used, the performance of data access operations may drop significantly.

  In certain scenarios, even when \TText{MPI_File_set_atomicity} is supported, setting
  atomicity with H5Fset_mpi_atomicity() and `flag` set to 1 does not always yield
  strictly atomic updates. For example, some H5Dwrite() calls translate to multiple
  {MPI_File_write_at} calls. This happens in all cases where the high-level file
  access routine translates to multiple lower level file access routines.
  The following scenarios will raise this issue:
  Non-contiguous file access using independent I/O
  Partial collective I/O using chunked access
  Collective I/O using filters or when data conversion is required

  This issue arises because MPI atomicity is a matter of MPI file access operations rather
  than HDF5 access operations. But the user is normally seeking atomicity at the HDF5 level.
  To accomplish this, the application must set a barrier after a write, H5Dwrite(), but before
  the next read, H5Dread(), in addition to calling H5Fset_mpi_atomicity().The barrier will
  guarantee that all underlying write operations execute atomically before the read
  operations starts. This ensures additional ordering semantics and will normally produce
  the desired behavior.

  -------------------------------------------------------------------------
  Function:    H5Fset_mpi_atomicity

  Purpose:     Sets the atomicity mode

  attention:
  see: \ref_cons_semantics

  since: 1.8.9

  </details>

  **C implementation:** [H5Fmpi.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=en#line-250)

  Source: [H5Fmpi.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=en#line-239) · [H5Fpublic.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1784) · [LMX adapter: document.lm2:52193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6dcfc9f4334ee38d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42067)

  ------------------------------------------------------------------------- Function: H5Fstart_mdc_logging

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42067):**

  ```lm2
  document\hdf5\hdf5\H5Fstart_mdc_logging(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Start metadata cache logging operations for a file.
  - Logging must have been set up via the fapl.

  </details>

  **C implementation:** [H5F.c:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2292)

  Source: [H5F.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2281) · [H5Fpublic.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1514) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4391d80aec1cb003).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L42077)

  Check that the file is opened with write access (#H5F_ACC_RDWR).

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L42077):**

  ```lm2
  document\hdf5\hdf5\H5Fstart_swmr_write(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check that the file is opened with write access (#H5F_ACC_RDWR). Check that the file is opened with the latest library format to ensure data structures with check-summed metadata are used. Check that the file is not already marked in SWMR writing mode. Enable reading retries for check-summed metadata to remedy possible checksum failures from reading inconsistent metadata on a system that is not atomic. Turn off usage of the library's accumulator to avoid possible ordering problem on a system that is not atomic. Perform a flush of the file's data buffers and metadata to set a consistent state for starting SWMR write operations.

  Library objects are groups, datasets, and committed datatypes. For
  the current implementation, groups and datasets can remain open when
  activating SWMR writing mode, but not committed datatypes. Attributes
  attached to objects cannot remain open either.

  -------------------------------------------------------------------------
  Function:    H5Fstart_swmr_write

  Purpose:     To enable SWMR writing mode for the file

  1) Refresh opened objects: part 1
  2) Flush & reset accumulator
  3) Mark the file in SWMR writing mode
  4) Set metadata read attempts and retries info
  5) Disable accumulator
  6) Evict all cache entries except the superblock
  7) Refresh opened objects (part 2)
  8) Unlock the file

  Pre-conditions:

  1) The file being opened has v3 superblock
  2) The file is opened with H5F_ACC_RDWR
  3) The file is not already marked for SWMR writing
  4) Current implementation for opened objects:
  --only allow datasets and groups without attributes
  --disallow named datatype with/without attributes
  --disallow opened attributes attached to objects

  NOTE:        Currently, only opened groups and datasets are allowed
  when enabling SWMR via H5Fstart_swmr_write().
  Will later implement a different approach--
  set up flush dependency/proxy even for file opened without
  SWMR to resolve issues with opened objects.

  since: 1.10.0

  </details>

  **C implementation:** [H5F.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2253)

  Source: [H5F.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2218) · [H5Fpublic.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1383) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3c70323210d5de4d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42085)

  ------------------------------------------------------------------------- Function: H5Fstop_mdc_logging

  **Result:** Success:    Non-negative
  Failure:    Negative
  -------------------------------------------------------------------------

  **Call shape [`H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42085):**

  ```lm2
  document\hdf5\hdf5\H5Fstop_mdc_logging(input_file_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Stop metadata cache logging operations for a file.
  - Does not close the log file.
  - Logging must have been set up via the fapl.

  </details>

  **C implementation:** [H5F.c:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2328)

  Source: [H5F.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-2316) · [H5Fpublic.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-1564) · [LMX adapter: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8fb12453a6f20c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L47433)

  Given a mount point, H5Funmount() dissociates the mount point's file from the file mounted there. This function does not close either file.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L47433):**

  ```lm2
  document\hdf5\hdf5\H5Funmount(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The mount point can be either the group in the parent or the root
  group of the mounted file (both groups have the same name). If the
  mount point was opened before the mount then it is the group in the
  parent; if it was opened after the mount then it is the root group
  of the child.

  -------------------------------------------------------------------------
  Function:    H5Funmount

  Purpose:     Given a mount point, disassociate the mount point's file
  from the file mounted there. Do not close either file.

  The mount point can either be the group in the parent or the
  root group of the mounted file (both groups have the same
  name). If the mount point was opened before the mount then
  it's the group in the parent, but if it was opened after the
  mount then it's the root group of the child.

  since: 1.0.0

  </details>

  **C implementation:** [H5F.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1301)

  Source: [H5F.c:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1284) · [H5Fpublic.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-929) · [LMX adapter: document.lm2:47423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ac96a1295b377f36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L58986)

  H5free_memory() frees the memory that has been allocated by the caller with H5allocate_memory() or by the HDF5 library on behalf of the caller.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L58986):**

  ```lm2
  document\hdf5\hdf5\H5free_memory(input_mem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Tget_member_name() provides an example of memory allocation on
  behalf of the caller: The function returns a buffer containing the
  name of a compound datatype member. It is the caller's
  responsibility to eventually free that buffer with H5free_memory().

  -------------------------------------------------------------------------
  Function:    H5free_memory

  Purpose:        Frees memory allocated by the library that it is the user's
  responsibility to free.  Ensures that the same library
  that was used to allocate the memory frees it.  Passing
  NULL pointers is allowed.

  This function is thread-safe and does not take the API
  lock.

  note: This function does not take the global thread lock and may be executed
  concurrently.

  attention: It is especially important to use this function to free memory
  allocated by the library on Windows. The C standard library is
  implemented in dynamic link libraries (DLLs) known as the C
  run-time (CRT). Each version of Visual Studio comes with two CRT
  DLLs (debug and release) and allocating and freeing across DLL
  boundaries can cause resource leaks and subtle bugs due to heap
  corruption.\n
  Only use this function to free memory allocated by the HDF5
  Library.

  It will generally not be safe to use this function to
  free memory allocated by any other means.\n
  Even when using this function, it is still best to ensure that
  all components of a C application are built with the same version
  of Visual Studio and build (debug or release) and thus linked
  against the same CRT.

  see: H5allocate_memory(), H5resize_memory()

  since: 1.8.13

  </details>

  **C implementation:** [H5.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1236)

  Source: [H5.c:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=en#line-1220) · [H5public.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=en#line-802) · [LMX adapter: document.lm2:58978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_056ad555201a3663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### File drivers

| Arguments | Meaning and use |
| --- | --- |
| `file_id` | An open HDF5 object ID. Loc_id supplies the object relative to which a name is resolved; other IDs directly select a file, dataset, attribute or group. |
| `name`, `filename` | An object/attribute name or path; src/dst and old/new distinguish source and destination names. Resolve each name relative to its corresponding loc_id. |
| `dxpl_id`, `fapl_id` | Property lists for creation, access and data transfer. Supply the class required by the argument: for example, fapl controls file access and dxpl dataset transfer. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | A file-driver object and physical I/O ranges. Vector variants take parallel address, size and buffer arrays with a shared count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L56888)

  ------------------------------------------------------------------------- Function: H5FDalloc

  **Result:** Success:    The format address of the new file memory.

  Failure:    The undefined address HADDR_UNDEF

  -------------------------------------------------------------------------

  **Call shape [`H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L56888):**

  ```lm2
  document\hdf5\hdf5\H5FDalloc(input_file input_type input_dxpl_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Allocates SIZE bytes of memory from the FILE. The memory will
  be used according to the allocation class TYPE. First we try
  to satisfy the request from one of the free lists, according
  to the free list map provided by the driver. The free list
  array has one entry for each request type and the value of
  that array element can be one of four possibilities:

  It can be the constant H5FD_MEM_DEFAULT (or zero) which
  indicates that the identity mapping is used. In other
  words, the request type maps to its own free list.

  It can be the request type itself, which has the same
  effect as the H5FD_MEM_DEFAULT value above.

  It can be the ID for another request type, which
  indicates that the free list for the specified type
  should be used instead.

  It can be the constant H5FD_MEM_NOLIST which means that
  no free list should be used for this type of request.

  If the request cannot be satisfied from a free list then
  either the driver's 'alloc' callback is invoked (if one was
  supplied) or the end-of-address marker is extended. The
  'alloc' callback is always called with the same arguments as
  the H5FDalloc().

  </details>

  **C implementation:** [H5FD.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1277)

  Source: [H5FD.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1240) · [H5FDdevelop.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-378) · [LMX adapter: document.lm2:56873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56873)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8d72f55d46fa088f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L59027)

  ------------------------------------------------------------------------- Function: H5FDclose

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L59027):**

  ```lm2
  document\hdf5\hdf5\H5FDclose(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Closes the file by calling the driver 'close' callback, which
  should free all driver-private data and free the file struct.
  Note that the public part of the file struct (the H5FD_t part)
  will be all zero during the driver close callback like during
  the 'open' callback.

  </details>

  **C implementation:** [H5FD.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1023)

  Source: [H5FD.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1009) · [H5FDdevelop.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-375) · [LMX adapter: document.lm2:59019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59019)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_89439e4e14e4e91a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L59081)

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

  **Call shape [`H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L59081):**

  ```lm2
  document\hdf5\hdf5\H5FDcmp(input_f1 input_f2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Compare the keys of two files using the file driver callback
  if the files belong to the same driver, otherwise sort the
  files by driver class pointer value.

  </details>

  **C implementation:** [H5FD.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1106)

  Source: [H5FD.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1086) · [H5FDdevelop.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-376) · [LMX adapter: document.lm2:59069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59069)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_73579fbfae4b5cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L57187)

  ------------------------------------------------------------------------- Function: H5FDctl

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L57187):**

  ```lm2
  document\hdf5\hdf5\H5FDctl(input_file input_op_code input_flags input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Perform a CTL operation.

  The desired operation is specified by the op_code
  parameter.

  The flags parameter controls management of op_codes that
  are unknown to the callback

  The input and output parameters allow op_code specific
  input and output

  </details>

  **C implementation:** [H5FD.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2722)

  Source: [H5FD.c:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2703) · [H5FDdevelop.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-415) · [LMX adapter: document.lm2:57171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c4480abfd5fdf4fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L45580)

  ------------------------------------------------------------------------- Function: H5FDdelete

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L45580):**

  ```lm2
  document\hdf5\hdf5\H5FDdelete(input_name input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Deletes a file

  </details>

  **C implementation:** [H5FD.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-3022)

  Source: [H5FD.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-3012) · [H5FDdevelop.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-414) · [LMX adapter: document.lm2:45570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45570)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_236b9e2e48942316).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L55333)

  Queries a virtual file driver (VFD) for feature flags. Takes a VFD hid_t so it can be used before the file is opened. For example, this could be used to check if a VFD supports SWMR.

  **Result:** \herr_t

  **Call shape [`H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L55333):**

  ```lm2
  document\hdf5\hdf5\H5FDdriver_query(input_driver_id input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The flags obtained here are just those of the base driver and
  do not take any configuration options (e.g., set via a fapl
  call) into consideration.

  since: 1.10.2

  </details>

  **C implementation:** [H5FD.c:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2991)

  Source: [H5FDpublic.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDpublic.h&lang=en#line-424) · [LMX adapter: document.lm2:55323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55323) · [H5FDpublic.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDpublic.h&lang=en#line-444) · [LMX adapter: document.lm2:55323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55323)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_22058ec1ade45192).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L57079)

  ------------------------------------------------------------------------- Function: H5FDflush

  **Result:** Non-negative on success/Negative on failureL

  -------------------------------------------------------------------------

  **Call shape [`H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L57079):**

  ```lm2
  document\hdf5\hdf5\H5FDflush(input_file input_dxpl_id input_closing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Notify driver to flush all cached data.  If the driver has no
  flush method then nothing happens.

  </details>

  **C implementation:** [H5FD.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2434)

  Source: [H5FD.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2423) · [H5FDdevelop.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-410) · [LMX adapter: document.lm2:57067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57067)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_048870132a5527bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L56821)

  ------------------------------------------------------------------------- Function: H5FDfree

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L56821):**

  ```lm2
  document\hdf5\hdf5\H5FDfree(input_file input_type input_dxpl_id input_addr input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Frees format addresses starting with ADDR and continuing for
  SIZE bytes in the file FILE. The type of space being freed is
  specified by TYPE, which is mapped to a free list as
  described for the H5FDalloc() function above.  If the request
  doesn't map to a free list then either the application 'free'
  callback is invoked (if defined) or the memory is leaked.

  </details>

  **C implementation:** [H5FD.c:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1326)

  Source: [H5FD.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1311) · [H5FDdevelop.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-379) · [LMX adapter: document.lm2:56804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f85278d81a2f60b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L56771)

  ------------------------------------------------------------------------- Function: H5FDget_eoa

  **Result:** Success:    First byte after allocated memory.
  Failure:    HADDR_UNDEF

  -------------------------------------------------------------------------

  **Call shape [`H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L56771):**

  ```lm2
  document\hdf5\hdf5\H5FDget_eoa(input_file input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns the address of the first byte after the last
  allocated memory in the file.

  </details>

  **C implementation:** [H5FD.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1368)

  Source: [H5FD.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1356) · [H5FDdevelop.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-380) · [LMX adapter: document.lm2:56760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56760)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ced0e1a0ed05cfe4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L56781)

  ------------------------------------------------------------------------- Function: H5FDget_eof

  **Result:** Success:    The EOF address.

  Failure:    HADDR_UNDEF

  -------------------------------------------------------------------------

  **Call shape [`H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L56781):**

  ```lm2
  document\hdf5\hdf5\H5FDget_eof(input_file input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns the end-of-file address, which is the greater of the
  end-of-format address and the actual EOF marker. This
  function is called after an existing file is opened in order
  for the library to learn the true size of the underlying file
  and to determine whether the hdf5 data has been truncated.

  It is also used when a file is first opened to learn whether
  the file is empty or not.

  It is permissible for the driver to return the maximum address
  for the file size if the file is not empty.

  </details>

  **C implementation:** [H5FD.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1462)

  Source: [H5FD.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1440) · [H5FDdevelop.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-382) · [LMX adapter: document.lm2:56760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56760)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6edc12effab3793).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L57103)

  **Call shape [`H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L57103):**

  ```lm2
  document\hdf5\hdf5\H5FDget_vfd_handle(input_file input_fapl input_file_handle)
  ```

  **C implementation:** [H5FD.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2842)

  Source: [H5FDdevelop.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-383) · [LMX adapter: document.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9ae5c7b7af512ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41436)

  ------------------------------------------------------------------------- Function: H5FDis_driver_registered_by_name

  **Result:** >0 if a VFD with that name has been registered
  0 if a VFD with that name has NOT been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41436):**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_name(input_driver_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Tests whether a VFD class has been registered or not
  according to a supplied driver name.

  </details>

  **C implementation:** [H5FD.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-435)

  Source: [H5FD.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-422) · [H5FDdevelop.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-371) · [LMX adapter: document.lm2:41427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41427)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8855a0a3fa85d7c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L40003)

  ------------------------------------------------------------------------- Function: H5FDis_driver_registered_by_value

  **Result:** >0 if a VFD with that value has been registered
  0 if a VFD with that value hasn't been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L40003):**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_value(input_driver_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Tests whether a VFD class has been registered or not
  according to a supplied driver value (ID).

  </details>

  **C implementation:** [H5FD.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-462)

  Source: [H5FD.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-449) · [H5FDdevelop.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-372) · [LMX adapter: document.lm2:39994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-39994)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_43746ce6bc63729f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L57166)

  ------------------------------------------------------------------------- Function: H5FDlock

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L57166):**

  ```lm2
  document\hdf5\hdf5\H5FDlock(input_file input_rw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Set a file lock

  </details>

  **C implementation:** [H5FD.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2581)

  Source: [H5FD.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2571) · [H5FDdevelop.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-412) · [LMX adapter: document.lm2:57156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2bba198e8043c43f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L45634)

  -------------------------------------------------------------------------- H5FDonion_get_revision_count() returns the number of revisions for an onion file. It takes the file name and file access property list that is set for the onion VFD driver.

  **Result:** \herr_t

  **Call shape [`H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L45634):**

  ```lm2
  document\hdf5\hdf5\H5FDonion_get_revision_count(input_filename input_fapl_id input_revision_count)
  ```

  <a id="worked-capi_9c739aa2e1a64c96"></a>
  **LMX example · `H5FDonion_get_revision_count`**

  Check the HDF5 status after `H5FDonion_get_revision_count`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5FDonion_get_revision_count(filename fapl_id revision_count)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.14.0

  </details>

  **C implementation:** [H5FDonion.c:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=en#line-1651)

  Source: [H5FDonion.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=en#line-163) · [LMX adapter: document.lm2:45621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45621) · [H5FDonion.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=en#line-182) · [LMX adapter: document.lm2:45621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45621)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c739aa2e1a64c96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L45702)

  ------------------------------------------------------------------------- Function: H5FDopen

  **Result:** Success:    Pointer to a new file driver struct.

  Failure:    NULL

  -------------------------------------------------------------------------

  **Call shape [`H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L45702):**

  ```lm2
  document\hdf5\hdf5\H5FDopen(input_name input_flags input_fapl_id input_maxaddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Opens a file named NAME for the type(s) of access described
  by the bit vector FLAGS according to a file access property
  list FAPL_ID (which may be the constant H5P_DEFAULT). The
  file should expect to handle format addresses in the range [0,
  MAXADDR] (if MAXADDR is the undefined address then the caller
  doesn't care about the address range).

  Possible values for the FLAGS bits are:

  H5F_ACC_RDWR:   Open the file for read and write access. If
  this bit is not set then open the file for
  read only access. It is permissible to open a
  file for read and write access when only read
  access is requested by the library (the
  library will never attempt to write to a file
  which it opened with only read access).

  H5F_ACC_CREATE: Create the file if it doesn't already exist.
  However, see H5F_ACC_EXCL below.

  H5F_ACC_TRUNC:  Truncate the file if it already exists. This
  is equivalent to deleting the file and then
  creating a new empty file.

  H5F_ACC_EXCL:   When used with H5F_ACC_CREATE, if the file
  already exists then the open should fail.
  Note that this is unsupported/broken with
  some file drivers (e.g., sec2 across nfs) and
  will contain a race condition when used to
  perform file locking.

  The MAXADDR is the maximum address which will be requested by
  the library during an allocation operation. Usually this is
  the same value as the MAXADDR field of the class structure,
  but it can be smaller if the driver is being used under some
  other driver.

  Note that when the driver 'open' callback gets control that
  the public part of the file struct (the H5FD_t part) will be
  incomplete and will be filled in after that callback returns.

  </details>

  **C implementation:** [H5FD.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-848)

  Source: [H5FD.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-797) · [H5FDdevelop.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-374) · [LMX adapter: document.lm2:45688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45688)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_46ea8d48865d8beb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L58563)

  **Call shape [`H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L58563):**

  ```lm2
  document\hdf5\hdf5\H5FDquery(input_f input_flags)
  ```

  **C implementation:** [H5FD.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1179)

  Source: [H5FDdevelop.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-377) · [LMX adapter: document.lm2:58556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58556)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_883daabd2fdc78ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L56868)

  **Call shape [`H5FDread`](../../docs/core_catalog/bindings/document.lm2#L56868):**

  ```lm2
  document\hdf5\hdf5\H5FDread(input_file input_type input_dxpl_id input_addr input_size input_buf)
  ```

  **C implementation:** [H5FD.c:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1618)

  Source: [H5FDdevelop.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-384) · [LMX adapter: document.lm2:56851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e78ecf989b7b253a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57014)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDread_selection() with the exception noted below.

  **Result:** Success:    SUCCEED
  All reads have completed successfully, and
  the results have been written into the supplied
  buffers.

  Failure:    FAIL
  The contents of supplied buffers are undefined.

  -------------------------------------------------------------------------

  **Call shape [`H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57014):**

  ```lm2
  document\hdf5\hdf5\H5FDread_from_selection(input_file input_type input_dxpl_id input_count input_mem_space_ids input_file_space_ids input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Perform count reads from the specified file at the
  locations selected in the dataspaces in the file_spaces
  array, with each of those dataspaces starting at the file
  address specified by the corresponding element of the
  offsets array, and with the size of each element in the
  dataspace specified by the corresponding element of the
  element_sizes array.  The memory type provided by type is
  the same for all selections.  Data read is returned in
  the locations selected in the dataspaces in the
  mem_spaces array, within the buffers provided in the
  corresponding elements of the bufs array.

  If i > 0 and element_sizes[i] == 0, presume
  element_sizes[n] = element_sizes[i-1] for all n >= i and
  < count.

  Note:
  It will skip selection and vector read calls whether the underlying
  VFD supports selection and vector reads or not.

  It will translate the selection read to a series of
  scalar read calls.

  All reads are done according to the data transfer property
  list dxpl_id (which may be the constant H5P_DEFAULT).

  </details>

  **C implementation:** [H5FD.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2273)

  Source: [H5FD.c:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2232) · [H5FDdevelop.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-404) · [LMX adapter: document.lm2:56983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56983)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_592c8ef2157c1ea5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L57044)

  **Call shape [`H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L57044):**

  ```lm2
  document\hdf5\hdf5\H5FDread_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  **C implementation:** [H5FD.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1884)

  Source: [H5FDdevelop.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-392) · [LMX adapter: document.lm2:57018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57018)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9acd78d64188d345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L57127)

  **Call shape [`H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L57127):**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector(input_file input_dxpl_id input_count input_types input_addrs input_sizes input_bufs)
  ```

  **C implementation:** [H5FD.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1717)

  Source: [H5FDdevelop.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-388) · [LMX adapter: document.lm2:57108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_910504f3e5520467).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57062)

  **Call shape [`H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57062):**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector_from_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  **C implementation:** [H5FD.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2080)

  Source: [H5FDdevelop.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-398) · [LMX adapter: document.lm2:57018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57018)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ab947ea5525b738).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L59064)

  ------------------------------------------------------------------------- Function: H5FDregister

  **Result:** Success:    A file driver ID which is good until the
  library is closed or the driver is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L59064):**

  ```lm2
  document\hdf5\hdf5\H5FDregister(input_cls)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Registers a new file driver as a member of the virtual file
  driver class.  Certain fields of the class struct are
  required and that is checked here so it doesn't have to be
  checked every time the field is accessed.

  </details>

  **C implementation:** [H5FD.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-334)

  Source: [H5FD.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-317) · [H5FDdevelop.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-370) · [LMX adapter: document.lm2:59055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59055)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_db2f14d7e345ba5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L56799)

  ------------------------------------------------------------------------- Function: H5FDset_eoa

  **Result:** Success:	Non-negative
  Failure:	Negative, no side effect

  -------------------------------------------------------------------------

  **Call shape [`H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L56799):**

  ```lm2
  document\hdf5\hdf5\H5FDset_eoa(input_file input_type input_eoa)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Set the end-of-address marker for the file. The ADDR is the
  address of the first byte past the last allocated byte of the
  file. This function is called from two places:

  It is called after an existing file is opened in order to
  "allocate" enough space to read the superblock and then
  to "allocate" the entire hdf5 file based on the contents
  of the superblock.

  It is called during file memory allocation if the
  allocation request cannot be satisfied from the free list
  and the driver didn't supply an allocation callback.

  </details>

  **C implementation:** [H5FD.c:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1415)

  Source: [H5FD.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1393) · [H5FDdevelop.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-381) · [LMX adapter: document.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56786)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b72f079d62fd78ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L54589)

  H5FDsubfiling_get_file_mapping() retrieves the names of all physical subfiles that collectively make up a logical HDF5 file using the subfiling Virtual File Driver (VFD). The subfiling VFD distributes file data across multiple subfiles to improve parallel I/O performance, particularly systems where metadata operations can become a bottleneck.

  **Result:** \herr_t

  **Upstream example:**

  ```c
  for (size_t i = 0; i < len; i++) {
      H5free_memory(filenames[i]);
  }
  H5free_memory(filenames);
  ```

  **Call shape [`H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L54589):**

  ```lm2
  document\hdf5\hdf5\H5FDsubfiling_get_file_mapping(input_file_id input_filenames input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function returns an array of subfile names corresponding to the physical files
  stored on the file system. Each MPI rank may be responsible for different subfiles,
  and this function provides visibility into which subfiles are associated with the
  calling rank.

  **Typical use cases include:**
  - **File management**: Understanding the physical storage layout for backup and archival
  - **Performance analysis**: Identifying subfile distribution patterns
  - **File fusion**: Providing subfile lists to tools like h5fuse for recombining files
  - **Debugging**: Troubleshooting subfiling configuration and I/O patterns
  - **Storage optimization**: Analyzing subfile sizes and distribution

  **Memory management**: The caller must call H5free_memory() on each string in the
  filenames array, and then call H5free_memory() on the `filenames` array itself:

  **VFD requirement**: This function only works with files that use the subfiling VFD.
  Calling it on files using other VFDs will result in an error. This function will not
  be accessible if support for the subfiling VFD is unavailable or disabled.

  **MPI context**: The function returns subfiles associated with the calling MPI rank.
  Different ranks may receive different subfile lists depending on the subfiling
  configuration and I/O concentrator (IOC) assignment.

  Example

  note:
  note:
  note:
  note:
  warning:
  see: H5Pset_fapl_subfiling()
  see: H5Pget_fapl_subfiling()
  see: H5free_memory()

  since: 2.0.0

  </details>

  **C implementation:** [H5FDsubfiling.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=en#line-568)

  Source: [H5FDsubfiling.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=en#line-420) · [LMX adapter: document.lm2:54574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54574) · [H5FDsubfiling.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=en#line-515) · [LMX adapter: document.lm2:54574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54574)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_326f1b882268d986).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L57089)

  ------------------------------------------------------------------------- Function: H5FDtruncate

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L57089):**

  ```lm2
  document\hdf5\hdf5\H5FDtruncate(input_file input_dxpl_id input_closing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Notify driver to truncate the file back to the allocated size.

  </details>

  **C implementation:** [H5FD.c:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2508)

  Source: [H5FD.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2498) · [H5FDdevelop.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-411) · [LMX adapter: document.lm2:57067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57067)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_057798cd6caf3c27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L59035)

  ------------------------------------------------------------------------- Function: H5FDunlock

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L59035):**

  ```lm2
  document\hdf5\hdf5\H5FDunlock(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Remove a file lock

  </details>

  **C implementation:** [H5FD.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2647)

  Source: [H5FD.c:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2637) · [H5FDdevelop.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-413) · [LMX adapter: document.lm2:59019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59019)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a21d64def91eb1fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L41763)

  ------------------------------------------------------------------------- Function: H5FDunregister

  **Result:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L41763):**

  ```lm2
  document\hdf5\hdf5\H5FDunregister(input_driver_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Removes a driver ID from the library. This in no way affects
  file access property lists which have been defined to use
  this driver or files which are already opened under this
  driver.

  </details>

  **C implementation:** [H5FD.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-489)

  Source: [H5FD.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-476) · [H5FDdevelop.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-373) · [LMX adapter: document.lm2:41756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41756)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e6173d185b0b6991).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L56846)

  ------------------------------------------------------------------------- Function: H5FDwrite

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L56846):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite(input_file input_type input_dxpl_id input_addr input_size input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Writes SIZE bytes to FILE beginning at address ADDR according
  to the data transfer property list DXPL_ID (which may be the
  constant H5P_DEFAULT). The bytes to be written come from the
  buffer BUF.

  </details>

  **C implementation:** [H5FD.c:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1663)

  Source: [H5FD.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1650) · [H5FDdevelop.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-386) · [LMX adapter: document.lm2:56826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7f520bd8a62d2c30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56923)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDwrite_selection() with the exception noted below.

  **Result:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56923):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_from_selection(input_file input_type input_dxpl_id input_count input_mem_space_ids input_file_space_ids input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Perform count writes to the specified file at the
  locations selected in the dataspaces in the file_spaces
  array, with each of those dataspaces starting at the file
  address specified by the corresponding element of the
  offsets array, and with the size of each element in the
  dataspace specified by the corresponding element of the
  element_sizes array.  The memory type provided by type is
  the same for all selections.  Data write is from
  the locations selected in the dataspaces in the
  mem_spaces array, within the buffers provided in the
  corresponding elements of the bufs array.

  If i > 0 and element_sizes[i] == 0, presume
  element_sizes[n] = element_sizes[i-1] for all n >= i and
  < count.

  Note:
  It will skip selection and vector write calls whether the underlying
  VFD supports selection and vector writes or not.

  It will translate the selection write to a series of
  scalar write calls.

  All writes are done according to the data transfer property
  list dxpl_id (which may be the constant H5P_DEFAULT).

  </details>

  **C implementation:** [H5FD.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2367)

  Source: [H5FD.c:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2328) · [H5FDdevelop.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-407) · [LMX adapter: document.lm2:56893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56893)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08ef8ad352e33f12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L56956)

  ------------------------------------------------------------------------- Function: H5FDwrite_selection

  **Result:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L56956):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Perform count writes to the specified file at the
  locations selected in the dataspaces in the file_spaces
  array, with each of those dataspaces starting at the file
  address specified by the corresponding element of the
  offsets array, and with the size of each element in the
  dataspace specified by the corresponding element of the
  element_sizes array.  The memory type provided by type is
  the same for all selections.  Data write is from
  the locations selected in the dataspaces in the
  mem_spaces array, within the buffers provided in the
  corresponding elements of the bufs array.

  If i > 0 and element_sizes[i] == 0, presume
  element_sizes[n] = element_sizes[i-1] for all n >= i and
  < count.

  If the underlying VFD supports selection writes, pass the
  call through directly.

  If it doesn't, convert the selection write into a sequence
  of individual writes.

  All writes are done according to the data transfer property
  list dxpl_id (which may be the constant H5P_DEFAULT).

  </details>

  **C implementation:** [H5FD.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1979)

  Source: [H5FD.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1942) · [H5FDdevelop.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-395) · [LMX adapter: document.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a7cad08330af53f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L57151)

  **Call shape [`H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L57151):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector(input_file input_dxpl_id input_count input_types input_addrs input_sizes input_bufs)
  ```

  **C implementation:** [H5FD.c:1792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-1792)

  Source: [H5FDdevelop.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-390) · [LMX adapter: document.lm2:57132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e999d714d25a40b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56978)

  ------------------------------------------------------------------------- Purpose: This is similar to H5FDwrite_selection() with the exception noted below.

  **Result:** Success:    SUCCEED
  All writes have completed successfully

  Failure:    FAIL
  One or more of the writes failed.

  -------------------------------------------------------------------------

  **Call shape [`H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56978):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector_from_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Perform count writes to the specified file at the
  locations selected in the dataspaces in the file_spaces
  array, with each of those dataspaces starting at the file
  address specified by the corresponding element of the
  offsets array, and with the size of each element in the
  dataspace specified by the corresponding element of the
  element_sizes array.  The memory type provided by type is
  the same for all selections.  Data write is from
  the locations selected in the dataspaces in the
  mem_spaces array, within the buffers provided in the
  corresponding elements of the bufs array.

  If i > 0 and element_sizes[i] == 0, presume
  element_sizes[n] = element_sizes[i-1] for all n >= i and
  < count.

  Note:
  It will skip selection write call whether the underlying VFD
  supports selection writes or not.

  It will translate the selection write to a vector write call
  if vector writes are supported, or a series of scalar write
  calls otherwise.

  All writes are done according to the data transfer property
  list dxpl_id (which may be the constant H5P_DEFAULT).

  </details>

  **C implementation:** [H5FD.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2176)

  Source: [H5FD.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=en#line-2136) · [H5FDdevelop.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=en#line-401) · [LMX adapter: document.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e78c44f68bfae609).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L45566)

  H5Fdelete() deletes an HDF5 file `filename` with a file access property list `fapl_id.` The `fapl_id` should be configured with the same VOL connector or VFD that was used to open the file.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L45566):**

  ```lm2
  document\hdf5\hdf5\H5Fdelete(input_filename input_fapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This API was introduced for use with the Virtual Object Layer
  (VOL). With the VOL, HDF5 "files" can map to arbitrary storage
  schemes such as object stores and relational database tables. The
  data created by these implementations may be inconvenient for a
  user to remove without a detailed knowledge of the storage scheme.
  H5Fdelete() gives VOL connector authors the ability to add
  connector-specific delete code to their connectors so that users
  can remove these "files" without detailed knowledge of the storage
  scheme.

  For a VOL connector, H5Fdelete() deletes the file in a way that
  makes sense for the specified VOL connector.

  For the native HDF5 connector, HDF5 files will be deleted via the
  VFDs, each of which will have to be modified to delete the files it
  creates.

  For all implementations, H5Fdelete() will first check if the file
  is an HDF5 file via H5Fis_accessible(). This is done to ensure that
  H5Fdelete() cannot be used as an arbitrary file deletion call.

  \unicode_filename_note

  -------------------------------------------------------------------------
  Function:    H5Fdelete

  Purpose:     Deletes an HDF5 file.

  since: 1.12.0

  </details>

  **C implementation:** [H5F.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1117)

  Source: [H5F.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=en#line-1107) · [H5Fpublic.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=en#line-663) · [LMX adapter: document.lm2:45556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45556)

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

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L57650)

  **Call shape [`H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L57650):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_close(input_attr input_connector_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1894)

  Source: [H5VLconnector_passthru.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-167) · [LMX adapter: document.lm2:57639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57639)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_16f2938b032b2e8c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L58209)

  Public wrappers for attribute callbacks

  **Call shape [`H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L58209):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_create(input_obj input_loc_params input_connector_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1113)

  Source: [H5VLconnector_passthru.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-151) · [LMX adapter: document.lm2:58185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58185) · [H5VLconnector_passthru.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-152) · [LMX adapter: document.lm2:58185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_80a4f9ff660220dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L57728)

  **Call shape [`H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L57728):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_get(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1530)

  Source: [H5VLconnector_passthru.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-161) · [LMX adapter: document.lm2:57715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57715)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2028bfb99efc3f68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L58259)

  **Call shape [`H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L58259):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_open(input_obj input_loc_params input_connector_id input_name input_aapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1221)

  Source: [H5VLconnector_passthru.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-155) · [LMX adapter: document.lm2:58242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d26d1dac746dfac).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L57920)

  **Call shape [`H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L57920):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1745)

  Source: [H5VLconnector_passthru.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-165) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_008c4943c8cc8156).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45272)

  ------------------------------------------------------------------------- Function: H5VLattr_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45272):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional_op(input_app_file input_app_func input_app_line input_attr_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on an attribute

  </details>

  **C implementation:** [H5VLcallback.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1779)

  Source: [H5VLcallback.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1768) · [H5VLconnector.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1113) · [LMX adapter: document.lm2:45251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_988e3a5f46a37257).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L57634)

  **Call shape [`H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L57634):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_read(input_attr input_connector_id input_dtype_id input_buf input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1324)

  Source: [H5VLconnector_passthru.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-157) · [LMX adapter: document.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8b5250a9003afb85).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L58363)

  **Call shape [`H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L58363):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1639)

  Source: [H5VLconnector_passthru.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-163) · [LMX adapter: document.lm2:58348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c89752ae5eb321d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L57613)

  **Call shape [`H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L57613):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_write(input_attr input_connector_id input_dtype_id input_buf input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1427)

  Source: [H5VLconnector_passthru.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-159) · [LMX adapter: document.lm2:57597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57597)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5151426a08b28962).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L57527)

  **Call shape [`H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L57527):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_get(input_obj input_connector_id input_blob_id input_buf input_size input_ctx)
  ```

  **C implementation:** [H5VLcallback.c:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7570)

  Source: [H5VLconnector_passthru.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-277) · [LMX adapter: document.lm2:57511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a80559f02fda19df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L58039)

  ------------------------------------------------------------------------- Function: H5VLblob_optional

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L58039):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_optional(input_obj input_connector_id input_blob_id input_args)
  ```

  <a id="worked-capi_dda2e41447b4a1c3"></a>
  **LMX example · `H5VLblob_optional`**

  Check the HDF5 status after `H5VLblob_optional`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5VLblob_optional(obj connector_id blob_id givenArgs)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose: Optional operation on blobs through the VOL

  </details>

  **C implementation:** [H5VLcallback.c:7768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7768)

  Source: [H5VLcallback.c:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7758) · [H5VLconnector_passthru.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-281) · [LMX adapter: document.lm2:58025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dda2e41447b4a1c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L57550)

  Public wrappers for blob callbacks

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L57550):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_put(input_obj input_connector_id input_buf input_size input_blob_id input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLblob_put

  Purpose:     Put a blob through the VOL

  </details>

  **C implementation:** [H5VLcallback.c:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7470)

  Source: [H5VLcallback.c:7460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7460) · [H5VLconnector_passthru.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-274) · [LMX adapter: document.lm2:57532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_703478808f3ca8eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L58020)

  ------------------------------------------------------------------------- Function: H5VLblob_specific

  **Result:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L58020):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_specific(input_obj input_connector_id input_blob_id input_args)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose: Specific operation on blobs through the VOL

  </details>

  **C implementation:** [H5VLcallback.c:7669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7669)

  Source: [H5VLcallback.c:7659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7659) · [H5VLconnector_passthru.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-279) · [LMX adapter: document.lm2:58007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58007)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6beabd0d4531427a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L57665)

  **Call shape [`H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L57665):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_close(input_dset input_connector_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2842)

  Source: [H5VLconnector_passthru.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-187) · [LMX adapter: document.lm2:57654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57654)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c11a254bdf6cddf9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L58153)

  Public wrappers for dataset callbacks

  **Call shape [`H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L58153):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_create(input_obj input_loc_params input_connector_id input_name input_lcpl_id input_type_id input_space_id input_dcpl_id input_dapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2003)

  Source: [H5VLconnector_passthru.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-169) · [LMX adapter: document.lm2:58127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58127) · [H5VLconnector_passthru.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-170) · [LMX adapter: document.lm2:58127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d049685aa3d907a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L57746)

  **Call shape [`H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L57746):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_get(input_dset input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2478)

  Source: [H5VLconnector_passthru.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-181) · [LMX adapter: document.lm2:57733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57733)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b312ac7a2a8152ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L58280)

  **Call shape [`H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L58280):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_open(input_obj input_loc_params input_connector_id input_name input_dapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2111)

  Source: [H5VLconnector_passthru.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-173) · [LMX adapter: document.lm2:58263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58263)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4aadce73a8a414b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L57930)

  **Call shape [`H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L57930):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2687)

  Source: [H5VLconnector_passthru.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-185) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6ac77dfd80656afa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45297)

  ------------------------------------------------------------------------- Function: H5VLdataset_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45297):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional_op(input_app_file input_app_func input_app_line input_dset_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on a dataset

  </details>

  **C implementation:** [H5VLcallback.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2720)

  Source: [H5VLcallback.c:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2709) · [H5VLconnector.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1115) · [LMX adapter: document.lm2:45276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a6aa9e9744c9e12f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L58823)

  **Call shape [`H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L58823):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_read(input_count input_dset input_connector_id input_mem_type_id input_mem_space_id input_file_space_id input_plist_id input_buf input_req)
  ```

  **C implementation:** [H5VLcallback.c:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2230)

  Source: [H5VLconnector_passthru.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-175) · [LMX adapter: document.lm2:58799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58799)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20fc279d7082dd23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L57764)

  **Call shape [`H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L57764):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2583)

  Source: [H5VLconnector_passthru.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-183) · [LMX adapter: document.lm2:57751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57751)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8d1e72dc69b3c77e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L58794)

  **Call shape [`H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L58794):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_write(input_count input_dset input_connector_id input_mem_type_id input_mem_space_id input_file_space_id input_plist_id input_buf input_req)
  ```

  **C implementation:** [H5VLcallback.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2361)

  Source: [H5VLconnector_passthru.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-178) · [LMX adapter: document.lm2:58770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d8871261f657a035).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L57680)

  **Call shape [`H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L57680):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_close(input_dt input_connector_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3564)

  Source: [H5VLconnector_passthru.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-201) · [LMX adapter: document.lm2:57669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_56a9532cd2c2d501).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L58237)

  Public wrappers for named datatype callbacks

  **Call shape [`H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L58237):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_commit(input_obj input_loc_params input_connector_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:2949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-2949)

  Source: [H5VLconnector_passthru.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-189) · [LMX adapter: document.lm2:58213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58213) · [H5VLconnector_passthru.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-190) · [LMX adapter: document.lm2:58213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e90b8f7f0868318a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L57782)

  **Call shape [`H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L57782):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_get(input_dt input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3162)

  Source: [H5VLconnector_passthru.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-195) · [LMX adapter: document.lm2:57769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57769)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b7634c69313d77f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L58322)

  **Call shape [`H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L58322):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_open(input_obj input_loc_params input_connector_id input_name input_tapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3057)

  Source: [H5VLconnector_passthru.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-193) · [LMX adapter: document.lm2:58305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58305)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_45c8981a7d2d22b3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L57940)

  **Call shape [`H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L57940):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3415)

  Source: [H5VLconnector_passthru.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-199) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ad45cb88129047a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45372)

  ------------------------------------------------------------------------- Function: H5VLdatatype_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45372):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional_op(input_app_file input_app_func input_app_line input_type_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on a datatype

  </details>

  **C implementation:** [H5VLcallback.c:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3448)

  Source: [H5VLcallback.c:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3437) · [H5VLconnector.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1117) · [LMX adapter: document.lm2:45351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a225dce1d247a98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L57800)

  **Call shape [`H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L57800):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3267)

  Source: [H5VLconnector_passthru.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-197) · [LMX adapter: document.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57787)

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

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L57695)

  **Call shape [`H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L57695):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_close(input_file input_connector_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4382)

  Source: [H5VLconnector_passthru.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-213) · [LMX adapter: document.lm2:57684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57684)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6b444feb6cd4609).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L45745)

  Public wrappers for file callbacks

  **Call shape [`H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L45745):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_create(input_name input_flags input_fcpl_id input_fapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3664)

  Source: [H5VLconnector_passthru.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-203) · [LMX adapter: document.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45729) · [H5VLconnector_passthru.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-204) · [LMX adapter: document.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45729)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bd0e7cc1d19e085e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L57818)

  **Call shape [`H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L57818):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_get(input_file input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3994)

  Source: [H5VLconnector_passthru.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-207) · [LMX adapter: document.lm2:57805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57805)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6e30359949e3d5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L45763)

  **Call shape [`H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L45763):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_open(input_name input_flags input_fapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:3890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-3890)

  Source: [H5VLconnector_passthru.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-206) · [LMX adapter: document.lm2:45750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a5c8f0516319148f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L57950)

  **Call shape [`H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L57950):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4233)

  Source: [H5VLconnector_passthru.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-211) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e5a8633e8522b655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45322)

  ------------------------------------------------------------------------- Function: H5VLfile_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45322):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional_op(input_app_file input_app_func input_app_line input_file_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on a file

  </details>

  **C implementation:** [H5VLcallback.c:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4266)

  Source: [H5VLcallback.c:4255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4255) · [H5VLconnector.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1119) · [LMX adapter: document.lm2:45301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c75d0431f650dcd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L57836)

  **Call shape [`H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L57836):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4132)

  Source: [H5VLconnector_passthru.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-209) · [LMX adapter: document.lm2:57823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57823)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f6106258e6a5d91c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L57710)

  **Call shape [`H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L57710):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_close(input_grp input_connector_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5057)

  Source: [H5VLconnector_passthru.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-227) · [LMX adapter: document.lm2:57699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57699)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d0d8a50fba89d752).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L58180)

  Public wrappers for group callbacks

  **Call shape [`H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L58180):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_create(input_obj input_loc_params input_connector_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4488)

  Source: [H5VLconnector_passthru.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-215) · [LMX adapter: document.lm2:58158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58158) · [H5VLconnector_passthru.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-216) · [LMX adapter: document.lm2:58158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_00b8c9d9b071fa72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L57854)

  **Call shape [`H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L57854):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_get(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4698)

  Source: [H5VLconnector_passthru.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-221) · [LMX adapter: document.lm2:57841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33d8c79328ad73b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L58301)

  **Call shape [`H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L58301):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_open(input_obj input_loc_params input_connector_id input_name input_gapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4595)

  Source: [H5VLconnector_passthru.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-219) · [LMX adapter: document.lm2:58284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_04acf8f6a76e2a3b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L57960)

  **Call shape [`H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L57960):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4907)

  Source: [H5VLconnector_passthru.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-225) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_55bd20f41a78305f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45347)

  ------------------------------------------------------------------------- Function: H5VLgroup_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45347):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional_op(input_app_file input_app_func input_app_line input_group_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on a group

  </details>

  **C implementation:** [H5VLcallback.c:4941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4941)

  Source: [H5VLcallback.c:4930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4930) · [H5VLconnector.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1121) · [LMX adapter: document.lm2:45326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45326)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_321107113d5f9211).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L57872)

  **Call shape [`H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L57872):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:4801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-4801)

  Source: [H5VLconnector_passthru.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-223) · [LMX adapter: document.lm2:57859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57859)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_da6239835f488c0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L58501)

  **Call shape [`H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L58501):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_copy(input_src_obj input_loc_params1 input_dst_obj input_loc_params2 input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5287)

  Source: [H5VLconnector_passthru.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-232) · [LMX adapter: document.lm2:58480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d53a895324236cd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L57299)

  Public wrappers for link callbacks

  **Call shape [`H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L57299):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_create(input_args input_obj input_loc_params input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5176)

  Source: [H5VLconnector_passthru.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-229) · [LMX adapter: document.lm2:57279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57279) · [H5VLconnector_passthru.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-230) · [LMX adapter: document.lm2:57279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57279)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d871fff29ab39b01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L58383)

  **Call shape [`H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L58383):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_get(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5509)

  Source: [H5VLconnector_passthru.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-238) · [LMX adapter: document.lm2:58368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58368)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53f909a00e432d00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L58514)

  **Call shape [`H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L58514):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_move(input_src_obj input_loc_params1 input_dst_obj input_loc_params2 input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5404)

  Source: [H5VLconnector_passthru.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-235) · [LMX adapter: document.lm2:58480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cf6529924ec851a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L58464)

  **Call shape [`H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L58464):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5723)

  Source: [H5VLconnector_passthru.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-242) · [LMX adapter: document.lm2:58448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58448)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_380c397aaaf9f143).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44280)

  ------------------------------------------------------------------------- Function: H5VLlink_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44280):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional_op(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on a link

  </details>

  **C implementation:** [H5VLcallback.c:5756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5756)

  Source: [H5VLcallback.c:5745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5745) · [H5VLconnector.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1123) · [LMX adapter: document.lm2:44255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44255)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e186570c77d33711).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L58403)

  **Call shape [`H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L58403):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5617)

  Source: [H5VLconnector_passthru.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-240) · [LMX adapter: document.lm2:58388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58388)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_950952943543010c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L42426)

  --------------------------------------------------------------------------- Function: H5VLobject

  **Result:** Success:    Object pointer
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L42426):**

  ```lm2
  document\hdf5\hdf5\H5VLobject(input_obj_id)
  ```

  <a id="worked-capi_d60bf58590b56047"></a>
  **LMX example · `H5VLobject`**

  Save the address returned by `H5VLobject` and check it before accessing the data.

  ```lm2
  @: address := document\hdf5\hdf5\H5VLobject(obj_id)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Retrieve the object pointer associated with an hid_t for a
  VOL object.

  Note:        This routine is mainly targeted toward unwrapping objects for
  testing.

  </details>

  **C implementation:** [H5VL.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-619)

  Source: [H5VL.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-604) · [H5VLconnector.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1100) · [LMX adapter: document.lm2:42418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42418)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d60bf58590b56047).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L58122)

  **Call shape [`H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L58122):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_copy(input_src_obj input_loc_params1 input_src_name input_dst_obj input_loc_params2 input_dst_name input_connector_id input_ocpypl_id input_lcpl_id input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:6002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6002)

  Source: [H5VLconnector_passthru.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-248) · [LMX adapter: document.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58097)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f4c1536116a69d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L58423)

  **Call shape [`H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L58423):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_get(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6109)

  Source: [H5VLconnector_passthru.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-251) · [LMX adapter: document.lm2:58408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58408)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d2189270d026e88d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L54304)

  --------------------------------------------------------------------------- Function: H5VLobject_is_native

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  ---------------------------------------------------------------------------

  **Call shape [`H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L54304):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_is_native(input_obj_id input_is_native)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Determines whether an object ID represents a native VOL
  connector object.

  since: 1.12.2

  </details>

  **C implementation:** [H5VL.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-644)

  Source: [H5VL.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-633) · [H5VLpublic.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-437) · [LMX adapter: document.lm2:54294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4463cb4502488f4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L58343)

  Public wrappers for object callbacks

  **Call shape [`H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L58343):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_open(input_obj input_loc_params input_connector_id input_opened_type input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-5888)

  Source: [H5VLconnector_passthru.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-245) · [LMX adapter: document.lm2:58327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58327) · [H5VLconnector_passthru.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-246) · [LMX adapter: document.lm2:58327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a433bfdf96f90b9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L58475)

  **Call shape [`H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L58475):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6323)

  Source: [H5VLconnector_passthru.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-255) · [LMX adapter: document.lm2:58448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58448)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_150506db8a612b6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44297)

  ------------------------------------------------------------------------- Function: H5VLobject_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44297):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional_op(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on an object

  </details>

  **C implementation:** [H5VLcallback.c:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6356)

  Source: [H5VLcallback.c:6345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6345) · [H5VLconnector.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1126) · [LMX adapter: document.lm2:44255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44255)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e85cccf1939f8b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L58443)

  **Call shape [`H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L58443):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:6217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6217)

  Source: [H5VLconnector_passthru.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-253) · [LMX adapter: document.lm2:58428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58428)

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

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L41707)

  H5VLclose() closes a VOL connector identifier. This does not affect the file access property lists which have been defined to use this VOL connector or files which are already opened under this connector.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L41707):**

  ```lm2
  document\hdf5\hdf5\H5VLclose(input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLclose

  Purpose:     Closes a VOL connector ID.  This in no way affects
  file access property lists which have been defined to use
  this VOL connector or files which are already opened under with
  this connector.

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-439)

  Source: [H5VL.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-425) · [H5VLpublic.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-390) · [LMX adapter: document.lm2:41698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41698)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_340b47b3322d3a91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L58974)

  Closes the internal state of the HDF5 library, undoing the effects of H5VLopen_lib_context(). This function must be called as a \em pair with H5VLopen_lib_context(). It can be invoked before, after, or independently of H5VLfree_lib_state().

  **Result:** \herr_t

  **Call shape [`H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L58974):**

  ```lm2
  document\hdf5\hdf5\H5VLclose_lib_context(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: \vol_only_api

  since: 2.0.0

  </details>

  **C implementation:** [H5VL.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-825)

  Source: [H5VLconnector_passthru.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-109) · [LMX adapter: document.lm2:58965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58965) · [H5VLconnector_passthru.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-128) · [LMX adapter: document.lm2:58965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58965)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_170a8f1cca9eec08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L58662)

  Helper routines for VOL connector authors

  **Result:** Success:    Non-negative, *cmp set to a value like strcmp

  Failure:    Negative, *cmp unset

  ---------------------------------------------------------------------------

  **Call shape [`H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L58662):**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_cls(input_cmp input_connector_id1 input_connector_id2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------------------
  Function:    H5VLcmp_connector_cls

  Purpose:     Compares two connector classes (based on their value field)

  Note:        This routine is _only_ for HDF5 VOL connector authors!  It is
  _not_ part of the public API for HDF5 application developers.

  </details>

  **C implementation:** [H5VL.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-516)

  Source: [H5VL.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-501) · [H5VLconnector_passthru.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-57) · [LMX adapter: document.lm2:58650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58650)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a89a5e23fff8f692).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L58645)

  --------------------------------------------------------------------------- Function: H5VLcmp_connector_info

  **Result:** Success:    Non-negative, with *cmp set to positive if
  info1 is greater than info2, negative if info2
  is greater than info1 and zero if info1 and info2
  are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L58645):**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_info(input_cmp input_connector_id input_info1 input_info2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Compares two connector info objects

  Note:	Both info objects must be from the same VOL connector class

  </details>

  **C implementation:** [H5VLcallback.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-551)

  Source: [H5VLcallback.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-535) · [H5VLconnector_passthru.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-146) · [LMX adapter: document.lm2:58630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58630)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fc3c08e8e3b7af88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L45802)

  --------------------------------------------------------------------------- Function: H5VLconnector_info_to_str

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L45802):**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_info_to_str(input_info input_connector_id input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Serialize a connector's info into a string

  </details>

  **C implementation:** [H5VLcallback.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-653)

  Source: [H5VLcallback.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-642) · [H5VLconnector_passthru.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-148) · [LMX adapter: document.lm2:45790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45790)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_971a3283d2fb0df8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L45616)

  **Call shape [`H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L45616):**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_str_to_info(input_str input_connector_id input_info)
  ```

  **C implementation:** [H5VLcallback.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-739)

  Source: [H5VLconnector_passthru.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-149) · [LMX adapter: document.lm2:45607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b9094ce595d98a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L54529)

  Public wrappers for info fields and callbacks

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L54529):**

  ```lm2
  document\hdf5\hdf5\H5VLcopy_connector_info(input_connector_id input_dst_vol_info input_src_vol_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------------------
  Function:    H5VLcopy_connector_info

  Purpose:     Copies a VOL connector's info object

  </details>

  **C implementation:** [H5VLcallback.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-454)

  Source: [H5VLcallback.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-443) · [H5VLconnector_passthru.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-144) · [LMX adapter: document.lm2:54517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-54517)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dd7e744ab216a22a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43616)

  **Call shape [`H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43616):**

  ```lm2
  document\hdf5\hdf5\H5VLfind_opt_operation(input_subcls input_op_name input_op_val)
  ```

  **C implementation:** [H5VL.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-981)

  Source: [H5VLconnector.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1111) · [LMX adapter: document.lm2:43607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05458e8fe6b81755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52401)

  --------------------------------------------------------------------------- Function: H5VLfree_connector_info

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52401):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_connector_info(input_connector_id input_vol_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Free VOL connector info object

  </details>

  **C implementation:** [H5VLcallback.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-623)

  Source: [H5VLcallback.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-612) · [H5VLconnector_passthru.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-147) · [LMX adapter: document.lm2:52391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7ffb249cc68fd3b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L58998)

  --------------------------------------------------------------------------- Function: H5VLfree_lib_state

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L58998):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_lib_state(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Free a retrieved library state.

  Note:        This routine is _only_ for HDF5 VOL connector authors!  It is
  _not_ part of the public API for HDF5 application developers.

  Note:        This routine must be called as a "pair" with
  H5VLretrieve_lib_state.

  </details>

  **C implementation:** [H5VL.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-861)

  Source: [H5VL.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-844) · [H5VLconnector_passthru.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-129) · [LMX adapter: document.lm2:58990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58990)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_6b19e082e7a2df48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57428)

  --------------------------------------------------------------------------- Function: H5VLfree_wrap_ctx

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57428):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_wrap_ctx(input_wrap_ctx input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Release a VOL connector's object wrapping context

  </details>

  **C implementation:** [H5VLcallback.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-1000)

  Source: [H5VLcallback.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-989) · [H5VLconnector_passthru.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-136) · [LMX adapter: document.lm2:57418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57418)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ee2331546198ffc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55152)

  **Call shape [`H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55152):**

  ```lm2
  document\hdf5\hdf5\H5VLget_cap_flags(input_connector_id input_cap_flags)
  ```

  **C implementation:** [H5VLcallback.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-300)

  Source: [H5VLconnector_passthru.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-141) · [LMX adapter: document.lm2:55145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c53b4b517fe62a1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L42401)

  ------------------------------------------------------------------------- Function: H5VLget_connector_id

  **Result:** A valid VOL connector ID. This ID will need to be closed
  using H5VLclose().

  H5I_INVALID_HID on error.

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L42401):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id(input_obj_id)
  ```

  <a id="worked-capi_b8519af9c2a2e174"></a>
  **LMX example · `H5VLget_connector_id`**

  Collect the inputs of `H5VLget_connector_id` in one method description.

  ```lm2
  ReadH5VLgetConnectorId:
      document\hdf5\hdf5\hid_t: obj_id
      return: document\hdf5\hdf5\hid_t
      run:
          return: document\hdf5\hdf5\H5VLget_connector_id(obj_id)
  ```

  Calling `run` yields a `hid_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Retrieves the VOL connector ID for a given object ID.

  </details>

  **C implementation:** [H5VL.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-290)

  Source: [H5VL.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-277) · [H5VLpublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-318) · [LMX adapter: document.lm2:42393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b8519af9c2a2e174).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L41461)

  H5VLget_connector_id_by_name() retrieves the identifier for a registered VOL connector with the name `name.` The identifier must be closed with H5VLclose() when no longer in use.

  **Result:** \hid_t{VOL connector}

  A valid VOL connector ID if a connector by that name has
  been registered. This ID will need to be closed using
  H5VLclose().

  H5I_INVALID_HID on error or if a VOL connector of that
  name has not been registered.

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L41461):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_name(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLget_connector_id_by_name

  Purpose:     Retrieves the ID for a registered VOL connector.

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-324)

  Source: [H5VL.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-309) · [H5VLpublic.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-333) · [LMX adapter: document.lm2:41451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41451)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_623068519831a2b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L41064)

  H5VLget_connector_id_by_value() retrieves the identifier for a registered VOL connector with the value `connector_value.` The identifier will need to be closed by H5VLclose().

  **Result:** \hid_t{VOL connector}

  A valid VOL connector ID if a connector with that value has
  been registered. This ID will need to be closed using
  H5VLclose().

  H5I_INVALID_HID on error or if a VOL connector with that
  value has not been registered.

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L41064):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_value(input_connector_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  connector_value has a type of H5VL_class_value_t, which is
  defined in H5VLpublic.h as follows:
  this H5VL_class_value_t_snip

  Valid VOL connector identifiers can have values from 0 through 255
  for connectors defined by the HDF5 library. Values 256 through 511
  are available for testing new connectors. Subsequent values should
  be obtained by contacting the The HDF Help Desk.

  -------------------------------------------------------------------------
  Function:    H5VLget_connector_id_by_value

  Purpose:     Retrieves the ID for a registered VOL connector.

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-364)

  Source: [H5VL.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-349) · [H5VLpublic.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-347) · [LMX adapter: document.lm2:41054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_904bcaf1d3e946f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53540)

  H5VLget_connector_name() retrieves up to `size` elements of the VOL name `name` associated with the object or file identifier \p id.

  **Result:** Returns the length of the connector name on success, and a negative value on failure.

  **Call shape [`H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53540):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_name(input_id input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Passing in a NULL pointer for size will return the size of the
  connector name. This can be used to determine the size of the
  buffer to allocate for the name.

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-407)

  Source: [H5VLpublic.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-370) · [LMX adapter: document.lm2:53518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53518) · [H5VLpublic.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-389) · [LMX adapter: document.lm2:53518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_21116e635348ebd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L57567)

  ------------------------------------------------------------------------- Function: H5VLget_file_type

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L57567):**

  ```lm2
  document\hdf5\hdf5\H5VLget_file_type(input_file_obj input_connector_id input_dtype_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of dtype_id with its location set to be in
  the file, with updated size, etc.

  </details>

  **C implementation:** [H5VL.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-676)

  Source: [H5VL.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-665) · [H5VLconnector.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1104) · [LMX adapter: document.lm2:57555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57555)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_26c57f408071e417).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L57391)

  Pass-through callbacks

  **Result:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L57391):**

  ```lm2
  document\hdf5\hdf5\H5VLget_object(input_obj input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------------------
  Function:    H5VLget_object

  Purpose:     Retrieves an underlying object.

  </details>

  **C implementation:** [H5VLcallback.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-769)

  Source: [H5VLcallback.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-758) · [H5VLconnector_passthru.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-131) · [LMX adapter: document.lm2:57381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1429d40b95d78bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L53255)

  **Call shape [`H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L53255):**

  ```lm2
  document\hdf5\hdf5\H5VLget_value(input_connector_id input_conn_value)
  ```

  **C implementation:** [H5VLcallback.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-330)

  Source: [H5VLconnector_passthru.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-142) · [LMX adapter: document.lm2:53248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_038e0a8074554e1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L58075)

  **Call shape [`H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L58075):**

  ```lm2
  document\hdf5\hdf5\H5VLget_wrap_ctx(input_obj input_connector_id input_wrap_ctx)
  ```

  **C implementation:** [H5VLcallback.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-812)

  Source: [H5VLconnector_passthru.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-133) · [LMX adapter: document.lm2:58066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58066)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c53aaa4b64fc292).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L41739)

  Public wrappers for generic callbacks

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L41739):**

  ```lm2
  document\hdf5\hdf5\H5VLinitialize(input_connector_id input_vipl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLinitialize

  Purpose:     Calls the connector-specific callback to initialize the connector.

  </details>

  **C implementation:** [H5VLcallback.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-224)

  Source: [H5VLcallback.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-213) · [H5VLconnector_passthru.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-138) · [LMX adapter: document.lm2:41729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41729)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a4b9713f5b5f5a2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L45816)

  **Call shape [`H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L45816):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_cap_flags(input_info input_connector_id input_cap_flags)
  ```

  **C implementation:** [H5VLcallback.c:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6575)

  Source: [H5VLconnector_passthru.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-261) · [LMX adapter: document.lm2:45807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45807)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f8b20924e4a56ba8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L57446)

  Public wrappers for connector/container introspection callbacks

  **Call shape [`H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L57446):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_conn_cls(input_obj input_connector_id input_lvl input_conn_cls)
  ```

  **C implementation:** [H5VLcallback.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6497)

  Source: [H5VLconnector_passthru.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-258) · [LMX adapter: document.lm2:57433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57433) · [H5VLconnector_passthru.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-259) · [LMX adapter: document.lm2:57433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57433)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1aaf9802687b600a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L57483)

  **Call shape [`H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L57483):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_opt_query(input_obj input_connector_id input_subcls input_opt_type input_flags)
  ```

  **C implementation:** [H5VLcallback.c:6683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6683)

  Source: [H5VLconnector_passthru.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-262) · [LMX adapter: document.lm2:57470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_039ba775c3e05f39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41474)

  H5VLis_connector_registered_by_name() tests whether a VOL class has been registered or not, according to the supplied connector name name.

  **Result:** \htri_t

  >0 if a VOL connector with that name has been registered
  0 if a VOL connector with that name has NOT been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41474):**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_name(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLis_connector_registered_by_name

  Purpose:     Tests whether a VOL class has been registered or not
  according to a supplied connector name.

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-236)

  Source: [H5VL.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-223) · [H5VLpublic.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-281) · [LMX adapter: document.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5de20a957a495a65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L41077)

  H5VLis_connector_registered_by_value() tests whether a VOL class has been registered, according to the supplied connector value \p connector_value.

  **Result:** \htri_t

  >0 if a VOL connector with that value has been registered
  0 if a VOL connector with that value hasn't been registered
  <0 on errors

  -------------------------------------------------------------------------

  **Call shape [`H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L41077):**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_value(input_connector_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  connector_value has a type of H5VL_class_value_t, which is
  defined in H5VLpublic.h as follows:
  this H5VL_class_value_t_snip

  Valid VOL connector identifiers can have values from 0 through 255
  for connectors defined by the HDF5 library. Values 256 through 511
  are available for testing new connectors. Subsequent values should
  be obtained by contacting the The HDF Help Desk.

  -------------------------------------------------------------------------
  Function:    H5VLis_connector_registered_by_value

  Purpose:     Tests whether a VOL class has been registered or not
  according to a supplied connector value (ID).

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-263)

  Source: [H5VL.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-250) · [H5VLpublic.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-295) · [LMX adapter: document.lm2:41068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41068)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_458f19376f78f04a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L50939)

  This API call maps pre-VOL haddr_t native file format addresses to the more generic H5O_token_t tokens used by the VOL.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L50939):**

  ```lm2
  document\hdf5\hdf5\H5VLnative_addr_to_token(input_loc_id input_addr input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLnative_addr_to_token

  Purpose:     Converts a native VOL haddr_t address to an abstract VOL token.

  since: 1.12.0

  </details>

  **C implementation:** [H5VLnative.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=en#line-374)

  Source: [H5VLnative.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=en#line-364) · [H5VLnative.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.h&lang=en#line-526) · [LMX adapter: document.lm2:50927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b55270eda753ab14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L46405)

  This API call maps generic H5O_token_t tokens used by the VOL to pre-VOL haddr_t native file format addresses.

  **Result:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Call shape [`H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L46405):**

  ```lm2
  document\hdf5\hdf5\H5VLnative_token_to_addr(input_loc_id input_token input_addr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLnative_token_to_addr

  Purpose:     Converts an abstract VOL token to a native VOL haddr_t address.

  since: 1.12.0

  </details>

  **C implementation:** [H5VLnative.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=en#line-467)

  Source: [H5VLnative.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=en#line-457) · [H5VLnative.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.h&lang=en#line-543) · [LMX adapter: document.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46394)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_dbab92bf890a4b57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L59167)

  Opens a new internal context for the HDF5 library. The context returned (via the OUT parameter) must be passed to H5VLclose_lib_context() to conclude the library's context and release resources.

  **Result:** Returns a non-negative value if `*context` is set; otherwise returns
  negative value if `*context` is unset.

  **Call shape [`H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L59167):**

  ```lm2
  document\hdf5\hdf5\H5VLopen_lib_context(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: \vol_only_api

  since: 2.0.0

  </details>

  **C implementation:** [H5VL.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-772)

  Source: [H5VLconnector_passthru.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-87) · [LMX adapter: document.lm2:59158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59158) · [H5VLconnector_passthru.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-107) · [LMX adapter: document.lm2:59158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a16f740cf733839).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L57971)

  Public wrappers for generic 'optional' callback

  **Call shape [`H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L57971):**

  ```lm2
  document\hdf5\hdf5\H5VLoptional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **C implementation:** [H5VLcallback.c:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8223)

  Source: [H5VLconnector_passthru.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-291) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906) · [H5VLconnector_passthru.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-292) · [LMX adapter: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_adff6db7a7872294).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L46800)

  **Result:** \herr_t

  **Call shape [`H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L46800):**

  ```lm2
  document\hdf5\hdf5\H5VLquery_optional(input_obj_id input_subcls input_opt_type input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.12.1

  </details>

  **C implementation:** [H5VL.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-892)

  Source: [H5VLpublic.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-423) · [LMX adapter: document.lm2:46788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46788) · [H5VLpublic.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-436) · [LMX adapter: document.lm2:46788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46788)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_fd3d3a959690a51a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L58625)

  H5VLregister_connector() registers a new VOL connector as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Result:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L58625):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector(input_cls input_vipl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  vipl_id is either #H5P_DEFAULT or the identifier of a VOL
  initialization property list of class #H5P_VOL_INITIALIZE created
  with H5Pcreate(). When created, this property list contains no
  library properties. If a VOL connector author decides that
  initialization-specific data are needed, they can be added to the
  empty list and retrieved by the connector in the VOL connector's
  initialize callback. Use of the VOL initialization property list is
  uncommon, as most VOL-specific properties are added to the file
  access property list via the connector's API calls which set the
  VOL connector for the file open/create. For more information, see
  the \ref_vol_doc.

  H5VL_class_t is defined in H5VLconnector.h in the source code. It
  contains class information for each VOL connector:
  this H5VL_class_t_snip

  -------------------------------------------------------------------------
  Function:    H5VLregister_connector

  Purpose:     Registers a new VOL connector as a member of the virtual object
  layer class.

  VIPL_ID is a VOL initialization property list which must be
  created with H5Pcreate(H5P_VOL_INITIALIZE) (or H5P_DEFAULT).

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-82)

  Source: [H5VL.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-64) · [H5VLconnector.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1068) · [LMX adapter: document.lm2:58613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58613)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4d0f7d179939ac33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L45537)

  H5VLregister_connector_by_name() registers a new VOL connector with the name `connector_name` as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Result:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L45537):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_name(input_connector_name input_vipl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  vipl_id is either #H5P_DEFAULT or the identifier of a VOL
  initialization property list of class #H5P_VOL_INITIALIZE created
  with H5Pcreate(). When created, this property list contains no
  library properties. If a VOL connector author decides that
  initialization-specific data are needed, they can be added to the
  empty list and retrieved by the connector in the VOL connector's
  initialize callback. Use of the VOL initialization property list is
  uncommon, as most VOL-specific properties are added to the file
  access property list via the connector's API calls which set the
  VOL connector for the file open/create. For more information, see
  \ref_vol_doc.

  -------------------------------------------------------------------------
  Function:    H5VLregister_connector_by_name

  Purpose:     Registers a new VOL connector as a member of the virtual object
  layer class.

  VIPL_ID is a VOL initialization property list which must be
  created with H5Pcreate(H5P_VOL_INITIALIZE) (or H5P_DEFAULT).

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-131)

  Source: [H5VL.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-113) · [H5VLpublic.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-214) · [LMX adapter: document.lm2:45524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45524)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_29659db6af07c781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L43586)

  H5VLregister_connector_by_value() registers a new VOL connector with value connector_value as a member of the virtual object layer class. This VOL connector identifier is good until the library is closed or the connector is unregistered.

  **Result:** \hid_t{VOL connector}

  Success:    A VOL connector ID which is good until the
  library is closed or the connector is
  unregistered.

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L43586):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_value(input_connector_value input_vipl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  connector_value has a type of H5VL_class_value_t, which is
  defined in H5VLpublic.h as follows:
  this H5VL_class_value_t_snip

  Valid VOL connector identifiers can have values from 0 through 255
  for connectors defined by the HDF5 library. Values 256 through 511
  are available for testing new connectors. Subsequent values should
  be obtained by contacting the The HDF Help Desk.

  vipl_id is either #H5P_DEFAULT or the identifier of a VOL
  initialization property list of class #H5P_VOL_INITIALIZE created
  with H5Pcreate(). When created, this property list contains no
  library properties. If a VOL connector author decides that
  initialization-specific data are needed, they can be added to the
  empty list and retrieved by the connector in the VOL connector's
  initialize callback. Use of the VOL initialization property list is
  uncommon, as most VOL-specific properties are added to the file
  access property list via the connector's API calls which set the
  VOL connector for the file open/create. For more information, see
  the \ref_vol_doc.

  -------------------------------------------------------------------------
  Function:    H5VLregister_connector_by_value

  Purpose:     Registers a new VOL connector as a member of the virtual object
  layer class.

  VIPL_ID is a VOL initialization property list which must be
  created with H5Pcreate(H5P_VOL_INITIALIZE) (or H5P_DEFAULT).

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-187)

  Source: [H5VL.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-169) · [H5VLpublic.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-243) · [LMX adapter: document.lm2:43573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43573)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d7c2a4585359b4d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43624)

  User-defined optional operations

  **Call shape [`H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43624):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_opt_operation(input_subcls input_op_name input_op_val)
  ```

  **C implementation:** [H5VL.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-943)

  Source: [H5VLconnector.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1109) · [LMX adapter: document.lm2:43607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43607) · [H5VLconnector.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1110) · [LMX adapter: document.lm2:43607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b727a36656908094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L58002)

  **Call shape [`H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L58002):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_cancel(input_req input_connector_id input_status)
  ```

  **C implementation:** [H5VLcallback.c:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7009)

  Source: [H5VLconnector_passthru.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-269) · [LMX adapter: document.lm2:57993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57993)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_970628f2909d23b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L57414)

  ------------------------------------------------------------------------- Function: H5VLrequest_free

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L57414):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_free(input_req input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Frees a request

  </details>

  **C implementation:** [H5VLcallback.c:7372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7372)

  Source: [H5VLcallback.c:7361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7361) · [H5VLconnector_passthru.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-272) · [LMX adapter: document.lm2:57404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b322478f7c98fd4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L57465)

  ------------------------------------------------------------------------- Function: H5VLrequest_notify

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L57465):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_notify(input_req input_connector_id input_cb input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Registers a user callback to be invoked when an asynchronous
  operation completes

  </details>

  **C implementation:** [H5VLcallback.c:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6902)

  Source: [H5VLcallback.c:6890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6890) · [H5VLconnector_passthru.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-268) · [LMX adapter: document.lm2:57451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57451)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3679b139f6876464).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L57890)

  ------------------------------------------------------------------------- Function: H5VLrequest_optional

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L57890):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional(input_req input_connector_id input_args)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on an asynchronous request

  </details>

  **C implementation:** [H5VLcallback.c:7228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7228)

  Source: [H5VLcallback.c:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7217) · [H5VLconnector_passthru.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-271) · [LMX adapter: document.lm2:57877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57877)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ec990e05324bf7b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L57901)

  ------------------------------------------------------------------------- Function: H5VLrequest_optional_op

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L57901):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional_op(input_req input_connector_id input_args)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs an optional connector-specific operation on a request

  </details>

  **C implementation:** [H5VLcallback.c:7259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7259)

  Source: [H5VLcallback.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7248) · [H5VLconnector.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1129) · [LMX adapter: document.lm2:57877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57877)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e4d2b70f5f53ae22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L57988)

  ------------------------------------------------------------------------- Function: H5VLrequest_specific

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L57988):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_specific(input_req input_connector_id input_args)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Performs a connector-specific operation on an asynchronous request

  </details>

  **C implementation:** [H5VLcallback.c:7118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7118)

  Source: [H5VLcallback.c:7107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7107) · [H5VLconnector_passthru.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-270) · [LMX adapter: document.lm2:57976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57976)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_08e962ef855897f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L58092)

  Public wrappers for asynchronous request callbacks

  **Call shape [`H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L58092):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_wait(input_req input_connector_id input_timeout input_status)
  ```

  **C implementation:** [H5VLcallback.c:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-6792)

  Source: [H5VLconnector_passthru.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-265) · [LMX adapter: document.lm2:58080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58080) · [H5VLconnector_passthru.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-266) · [LMX adapter: document.lm2:58080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58080)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c54658e396da73e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L41553)

  --------------------------------------------------------------------------- Function: H5VLrestore_lib_state

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L41553):**

  ```lm2
  document\hdf5\hdf5\H5VLrestore_lib_state(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Restores the internal state of the HDF5 library.

  Note:        This routine is _only_ for HDF5 VOL connector authors!  It is
  _not_ part of the public API for HDF5 application developers.

  </details>

  **C implementation:** [H5VL.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-805)

  Source: [H5VL.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-791) · [H5VLconnector_passthru.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-108) · [LMX adapter: document.lm2:41545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9bdbe075cb01e88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L59177)

  Library context and state routines

  **Call shape [`H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L59177):**

  ```lm2
  document\hdf5\hdf5\H5VLretrieve_lib_state(input_state)
  ```

  **C implementation:** [H5VL.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-752)

  Source: [H5VLconnector_passthru.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-85) · [LMX adapter: document.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59171) · [H5VLconnector_passthru.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-86) · [LMX adapter: document.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4044df973c9eacfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L41715)

  ------------------------------------------------------------------------- Function: H5VLterminate

  **Result:** Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L41715):**

  ```lm2
  document\hdf5\hdf5\H5VLterminate(input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Calls the connector-specific callback to terminate the connector.

  </details>

  **C implementation:** [H5VLcallback.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-262)

  Source: [H5VLcallback.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-251) · [H5VLconnector_passthru.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-140) · [LMX adapter: document.lm2:41698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41698)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f6ee55e9c7bb960).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L58061)

  Public wrappers for token callbacks

  **Result:** Success:    Non-negative, with *cmp_value set to positive if
  token1 is greater than token2, negative if token2
  is greater than token1 and zero if token1 and
  token2 are equal.
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L58061):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_cmp(input_obj input_connector_id input_token1 input_token2 input_cmp_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ---------------------------------------------------------------------------
  Function:    H5VLtoken_cmp

  Purpose:     Compares two VOL connector object tokens

  Note:        Both object tokens must be from the same VOL connector class

  </details>

  **C implementation:** [H5VLcallback.c:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7894)

  Source: [H5VLcallback.c:7878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7878) · [H5VLconnector_passthru.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-283) · [LMX adapter: document.lm2:58044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-58044)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_31ec4095d362f7c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L57336)

  --------------------------------------------------------------------------- Function: H5VLtoken_from_str

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L57336):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_from_str(input_obj input_obj_type input_connector_id input_token_str input_token)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Deserialize a string into a connector object token

  </details>

  **C implementation:** [H5VLcallback.c:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8116)

  Source: [H5VLcallback.c:8105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8105) · [H5VLconnector_passthru.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-288) · [LMX adapter: document.lm2:57320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a8364e4429c2c005).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L57376)

  --------------------------------------------------------------------------- Function: H5VLtoken_to_str

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L57376):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_to_str(input_obj input_obj_type input_connector_id input_token input_token_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Serialize a connector's object token into a string

  </details>

  **C implementation:** [H5VLcallback.c:8004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-8004)

  Source: [H5VLcallback.c:7993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-7993) · [H5VLconnector_passthru.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-286) · [LMX adapter: document.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c63fa14770b6340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L41725)

  H5VLunregister_connector() removes a VOL connector identifier from the library. This does not affect the file access property lists which have been defined to use the VOL connector or any files which are already opened with this connector.

  **Result:** \herr_t

  Success:    Non-negative
  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L41725):**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_connector(input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5VLunregister_connector

  Purpose:     Removes a VOL connector ID from the library. This in no way affects
  file access property lists which have been defined to use
  this VOL connector or files which are already opened under with
  this connector.

  The native VOL connector cannot be unregistered and attempts
  to do so are considered an error.

  attention: H5VLunregister_connector() will fail if attempting to unregister
  the native VOL connector.

  since: 1.12.0

  </details>

  **C implementation:** [H5VL.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-474)

  Source: [H5VL.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-457) · [H5VLpublic.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=en#line-405) · [LMX adapter: document.lm2:41698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-41698)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3f096d714f712483).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43602)

  --------------------------------------------------------------------------- Function: H5VLunregister_opt_operation

  **Result:** Success:    Non-negative
  Failure:    Negative

  ---------------------------------------------------------------------------

  **Call shape [`H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43602):**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_opt_operation(input_subcls input_op_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Unregister a optional operation for a VOL object subclass, by name.

  </details>

  **C implementation:** [H5VL.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-1018)

  Source: [H5VL.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-1007) · [H5VLconnector.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=en#line-1112) · [LMX adapter: document.lm2:43591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1638030b9a4816a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57400)

  --------------------------------------------------------------------------- Function: H5VLunwrap_object

  **Result:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57400):**

  ```lm2
  document\hdf5\hdf5\H5VLunwrap_object(input_obj input_connector_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Unwrap an object from connector

  </details>

  **C implementation:** [H5VLcallback.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-968)

  Source: [H5VLcallback.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-957) · [H5VLconnector_passthru.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-135) · [LMX adapter: document.lm2:57381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e1919e81e65ac535).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57355)

  --------------------------------------------------------------------------- Function: H5VLwrap_object

  **Result:** Success:    Non-NULL
  Failure:    NULL

  ---------------------------------------------------------------------------

  **Call shape [`H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57355):**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_object(input_obj input_obj_type input_connector_id input_wrap_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asks a connector to wrap an underlying object.

  </details>

  **C implementation:** [H5VLcallback.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-896)

  Source: [H5VLcallback.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=en#line-885) · [H5VLconnector_passthru.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-134) · [LMX adapter: document.lm2:57341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57341)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b82158e12984eabd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L57315)

  --------------------------------------------------------------------------- Function: H5VLwrap_register

  **Result:** \hid_t{VOL connector}

  Success:    Non-negative hid_t for the object.
  Failure:    Negative (H5I_INVALID_HID)

  ---------------------------------------------------------------------------

  **Call shape [`H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L57315):**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_register(input_obj input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Wrap an internal object with a "wrap context" and register an
  hid_t for the resulting object.

  Note:        This routine is mainly targeted toward wrapping objects for
  iteration routine callbacks (i.e. the callbacks from H5Aiterate*,
  H5Literate* / H5Lvisit*, and H5Ovisit* ).

  type must be a VOL-managed object class (H5I_FILE,
  H5I_GROUP, H5I_DATATYPE, H5I_DATASET, H5I_MAP, or H5I_ATTR).

  note: This routine is mainly targeted toward wrapping objects for
  iteration routine callbacks (i.e. the callbacks from H5Aiterate*,
  H5Literate* / H5Lvisit*, and H5Ovisit* ). Using it in an application
  will return an error indicating the API context isn't available or
  can't be retrieved.

  </details>

  **C implementation:** [H5VL.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-556)

  Source: [H5VL.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=en#line-537) · [H5VLconnector_passthru.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=en#line-59) · [LMX adapter: document.lm2:57304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57304)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1a6492812041f346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
