# Datatypes

Datatypes — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L40337) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-datatypes"></a>
## Datatypes

An HDF5 datatype describes element size, byte order and structure: a number, string, array or compound. Build, compare and use it for data transfers, then close owned datatype handles.

### Datatype settings and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `type_id` | A datatype ID. Mem_type_id describes the in-memory representation separately from a dataset’s stored datatype. |
| `size`, `prec`, `offset`, `spos`, `epos`, `esize`, `mpos`, `msize` | Datatype size, precision and field layout: sign/exponent/mantissa positions and sizes, byte order and string settings. Get reads a type setting; set changes it. |
| `lock_count`, `acquired`, `count`, `num_threads` | H5TS locking state: acquisition count, successful-acquisition flag and thread count. |

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L59442)

  HDF5 global library lock routines

  **Result:** Non-negative on success / Negative on failure

  --------------------------------------------------------------------------

  **Call shape [`H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L59442):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_acquire(input_lock_count input_acquired)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --------------------------------------------------------------------------
  Function:    H5TSmutex_acquire

  Purpose:     Attempts to acquire the HDF5 library global lock. Should be preceded by a call to
  H5TSmutex_release().

  Parameters:
  lock_count; IN: The lock count that was held on the mutex before its release
  acquired; OUT: Whether the HDF5 library global lock was acquired

  </details>

  **C implementation:** [H5TS.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-89)

  Source: [H5TS.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-74) · [H5TSdevelop.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSdevelop.h&lang=en#line-41) · [LMX adapter: document.lm2:59432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59432)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_50460e24e50df682).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59775)

  -------------------------------------------------------------------------- Function: H5TSmutex_get_attempt_count

  **Result:** Non-negative on success / Negative on failure

  Programmer:  Houjun Tang
  June 24, 2019

  --------------------------------------------------------------------------

  **Call shape [`H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59775):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_get_attempt_count(input_count)
  ```

  <a id="worked-capi_1b56109f4d003fe2"></a>
  **LMX example · `H5TSmutex_get_attempt_count`**

  Check the HDF5 status after `H5TSmutex_get_attempt_count`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5TSmutex_get_attempt_count(count)
  int: failed := status < 0
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Get the current count of the global lock attempt

  </details>

  **C implementation:** [H5TS.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-116)

  Source: [H5TS.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-103) · [H5TSdevelop.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSdevelop.h&lang=en#line-44) · [LMX adapter: document.lm2:59767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59767)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b56109f4d003fe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59787)

  -------------------------------------------------------------------------- Function: H5TSmutex_release

  **Result:** Non-negative on success / Negative on failure
  --------------------------------------------------------------------------

  **Call shape [`H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59787):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_release(input_lock_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Releases the HDF5 library global lock. Should be followed by a call to H5TSmutex_acquire().

  This should be used by applications to temporarily release the lock in order to either perform
  multi-threaded work of their own or yield control to another thread using HDF5. The value
  returned in lock_count should be provided to H5TSmutex_acquire() in order to resume a
  consistent library state.

  Parameters:
  lock_count; OUT: The current lock count for the calling thread.

  </details>

  **C implementation:** [H5TS.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-144)

  Source: [H5TS.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-127) · [H5TSdevelop.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSdevelop.h&lang=en#line-43) · [LMX adapter: document.lm2:59779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_47af2c3ad88d2863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59869)

  H5TSset_internal_threads() directs the HDF5 library to us num_threads threads to accelerate parallelizable operations.

  **Result:** \herr_t

  Non-negative on success / Negative on failure
  --------------------------------------------------------------------------

  **Call shape [`H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59869):**

  ```lm2
  document\hdf5\hdf5\H5TSset_internal_threads(input_num_threads)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is currently only used to accelerate read operations for
  chunked datasets that either have data filters applied or for which
  the chunks are small enough to fit in cache. In this case, the
  library parallelizes the reads from disk, the data filter
  operations, and the memory scatter operation. However, all of these
  operations are currently protected by a mutex so no performance gain
  is expected and this feature is purely experimental. These mutexes
  will be relaxed in the future to enable performance acceleration.

  Currently, the library will immediately create `num_threads`
  threads and retain them until this function is called again. Calling
  this function with `num_threads` set to `0` or `1` will terminate
  these threads and disable internal multithreading.

  This is currently only used to accelerate raw data reads of chunked
  datasets. This will occur when the following conditions are met:
  This function must be called with `num_threads` > `0` . H5Pset_io_threads() must not be called with `threads_enabled`
  set to `false` .

  Selection I/O must not be used. See H5Pset_selection_io(). At least one chunk must exist on disk and not be cached by the
  dataset chunk cache.

  For unfiltered datasets, the chunk cache must be large enough to
  fit at least one chunk. See H5Pset_chunk_cache(). No data filters re-enter the HDF5 API.

  All data filters must
  set the `H5Z_FEAT_FILTER_NO_H5_CALLS` capability flag. The file driver must not re-enter the HDF5 API. It must set the
  H5FD_FEAT_READWRITE_NO_H5_CALLS capability flag.

  For concurrent execution of the data filter, that filter must
  be thread-safe and report that capability with the
  H5Z_FEAT_FILTER_THREADSAFE capability flag. The file must not use an MPI-based file driver.

  --------------------------------------------------------------------------
  Function:    H5TSset_internal_threads

  Purpose:     Sets the number of threads that the library can use
  internally to accelerate operations that be parallelized.
  This number is in addition to the main thread, which the
  library currently does not use for this type of parallel
  execution.

  Creates a global thread pool for the HDF5 library to use to
  accelerate parallelizable operations, or destroys it if
  num_threads == 0.

  This function does use the error stack because it is not
  meant to be called within a concurrent section.

  Parameters:
  num_threads; IN: The number of threads to use for
  internally concurrent execution.

  note: This function is only present when the library is built with
  thread support, i.e. when `H5_HAVE_THREADS` is defined.  This is
  the usual case; the exceptions are builds without a threading
  package and static libraries on Windows.

  note: Use of this function may increase memory usage during concurrent
  operations due to the need to maintain state for each thread
  simultaneously.

  warning: Errors that are printed inside the threaded area, for example by the
  data filters, do not currently respect non-default error settings,
  except that if errors are disabled on the parent thread, for example
  by #H5E_BEGIN_TRY or H5Epause_stack(), they will also be disabled in
  the child threads.

  since: 2.3.0

  </details>

  **C implementation:** [H5TS.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-183)

  Source: [H5TS.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=en#line-159) · [H5TSpublic.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSpublic.h&lang=en#line-45) · [LMX adapter: document.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-59860)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05b8e443f7e4c8ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L47501)

  H5Tset_cset() sets the character set to be used in a dataset with a string or character datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L47501):**

  ```lm2
  document\hdf5\hdf5\H5Tset_cset(input_type_id input_cset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid values for cset include the following:

  For example, if the character set for the datatype `type_id` is set
  to #H5T_CSET_UTF8, string or character data of datatype dtype_id
  will be encoded using the UTF-8 Unicode character set.

  ASCII and UTF-8 Unicode are the only currently supported character
  encodings. Extended ASCII encodings (for example, ISO 8859) are
  not supported. This encoding policy is not enforced by the HDF5
  library. Using encodings other than ASCII and UTF-8 can lead to
  compatibility and usability problems.

  Note that H5Tset_cset()  sets the character set for a character or
  string datatype while H5Pset_char_encoding()  sets the character
  set used for an HDF5 link or attribute name.

  -------------------------------------------------------------------------
  Function:	H5Tset_cset

  Purpose:	HDF5 is able to distinguish between character sets of
  different nationalities and to convert between them to the
  extent possible.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tcset.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=en#line-77)

  Source: [H5Tcset.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=en#line-65) · [H5Tpublic.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2969) · [LMX adapter: document.lm2:47491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47491)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_215755e41005b713).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L56130)

  H5Tset_ebias() sets the exponent bias of a floating-point type.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L56130):**

  ```lm2
  document\hdf5\hdf5\H5Tset_ebias(input_type_id input_ebias)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tset_ebias

  Purpose:	Sets the exponent bias of a floating-point type.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfloat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-177)

  Source: [H5Tfloat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-167) · [H5Tpublic.h:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2914) · [LMX adapter: document.lm2:56120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cbb0994cd6fcac71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L56531)

  H5Tset_fields() sets the locations and sizes of the various floating-point bit fields. The field positions are bit positions in the significant region of the datatype. Bits are numbered with the least significant bit number zero.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L56531):**

  ```lm2
  document\hdf5\hdf5\H5Tset_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fields are not allowed to extend beyond the number of bits of
  precision, nor are they allowed to overlap with one another.

  -------------------------------------------------------------------------
  Function:	H5Tset_fields

  Purpose:	Sets the locations and sizes of the various floating point
  bit fields.  The field positions are bit positions in the
  significant region of the datatype.  Bits are numbered with
  the least significant bit number zero.

  Fields are not allowed to extend beyond the number of bits of
  precision, nor are they allowed to overlap with one another.

  note: The size and precision of, as well as any offset for, a floating-point
  datatype should generally be set appropriately before calling
  H5Tset_fields(). Otherwise, H5Tset_fields() may fail when checking that
  the values make sense for the datatype. However, if the precision of a
  floating-point datatype will be decreased during its creation with a call
  to H5Tset_precision(), then H5Tset_fields() should instead be called
  first to set appropriate values for `spos`, `epos`, `esize`, `mpos`
  and `msize` before reducing the precision of the datatype with
  H5Tset_precision(). This is of particular concern if another floating-point
  datatype was copied as a starting point.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfloat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-91)

  Source: [H5Tfloat.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-75) · [H5Tpublic.h:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2876) · [LMX adapter: document.lm2:56515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_28b3da9970e88326).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L47566)

  H5Tset_inpad() If any internal bits of a floating point-type are unused (that is, those significant bits which are not part of the sign, exponent, or mantissa), then H5Tset_inpad() will be filled according to the value of the padding value property inpad. Valid padding types are: this H5T_pad_t_snip

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L47566):**

  ```lm2
  document\hdf5\hdf5\H5Tset_inpad(input_type_id input_pad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tset_inpad

  Purpose:	If any internal bits of a floating point type are unused
  (that is, those significant bits which are not part of the
  sign, exponent, or mantissa) then they will be filled
  according to the value of this property.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfloat.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-323)

  Source: [H5Tfloat.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-310) · [H5Tpublic.h:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2948) · [LMX adapter: document.lm2:47554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47554)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0faaa69725511b6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L47532)

  H5Tset_norm() sets the mantissa normalization of a floating-point datatype. Valid normalization types are: this H5T_norm_t_snip

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L47532):**

  ```lm2
  document\hdf5\hdf5\H5Tset_norm(input_type_id input_norm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tset_norm

  Purpose:	Sets the mantissa normalization method for a floating point
  datatype.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfloat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-247)

  Source: [H5Tfloat.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-236) · [H5Tpublic.h:2930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2930) · [LMX adapter: document.lm2:47521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47521)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ecade3369b613cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L56147)

  H5Tset_offset() sets the bit offset of the first significant bit.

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

  **Call shape [`H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L56147):**

  ```lm2
  document\hdf5\hdf5\H5Tset_offset(input_type_id input_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Tset_offset() sets the bit offset of the first significant bit. The significant bits of an atomic datum can be offset from the beginning of the memory for that datum by an amount of padding. The offset property specifies the number of bits of padding that appear “to the right of” the value. That is, if we have a 32-bit datum with 16-bits of precision having the value 0x1122, then it will be laid out in memory as (from small byte address toward larger byte addresses): If the offset is incremented then the total size is incremented also if necessary to prevent significant bits of the value from hanging over the edge of the datatype.

  The offset of an #H5T_STRING cannot be set to anything but zero.

  When called with a #H5T_COMPLEX datatype, H5Tset_offset() sets
  the offset for the base datatype of the complex number datatype.

  -------------------------------------------------------------------------
  Function:	H5Tset_offset

  Purpose:	Sets the bit offset of the first significant bit.  The
  significant bits of an atomic datum can be offset from the
  beginning of the memory for that datum by an amount of
  padding. The `offset' property specifies the number of bits
  of padding that appear to the "right of" the value.  That is,
  if we have a 32-bit datum with 16-bits of precision having
  the value 0x1122 then it will be laid out in memory as (from
  small byte address toward larger byte addresses):

  Big	     Big       Little	Little
  Endian   Endian    Endian	Endian
  offset=0 offset=16 offset=0 offset=16

  0:  [ pad]   [0x11]    [0x22]	[ pad]
  1:  [ pad]   [0x22]    [0x11]	[ pad]
  2:  [0x11]   [ pad]    [ pad]	[0x22]
  3:  [0x22]   [ pad]    [ pad]	[0x11]

  If the offset is incremented then the total size is
  incremented also if necessary to prevent significant bits of
  the value from hanging over the edge of the data type.

  The offset of an H5T_STRING cannot be set to anything but
  zero.

  since: 1.0.0

  </details>

  **C implementation:** [H5Toffset.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=en#line-153)

  Source: [H5Toffset.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=en#line-120) · [H5Tpublic.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2803) · [LMX adapter: document.lm2:56134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07109a604cd98d8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L47549)

  H5Tset_order() sets the byte order of a datatype.\n Byte order can currently be set to any of the following: this H5T_order_t_snip #H5T_ORDER_MIXED (3) is a valid value for order only when returned by the function H5Tget_order(); it cannot be set with H5Tset_order().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L47549):**

  ```lm2
  document\hdf5\hdf5\H5Tset_order(input_type_id input_order)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #H5T_ORDER_NONE (4) is a valid value for order, but it has no
  effect. It is valid only for fixed-length strings and object and
  region references and specifies “no particular order.”

  The byte order of a derived datatype is initially the same as
  that of the parent type, but can be changed with H5Tset_order().

  This function cannot be used with a datatype after it has been
  committed.

  ENUM datatypes: Byte order must be set before any member on
  an ENUM is defined.
  Compound datatypes: Byte order is set individually on each member
  of a compound datatype; members of a compound datatype need not
  have the same byte order.
  Opaque datatypes: Byte order can be set but has no effect.

  -------------------------------------------------------------------------
  Function:	H5Tset_order

  Purpose:	Sets the byte order for a datatype.

  Notes:	There are some restrictions on this operation:
  1. For enum type, members shouldn't be defined yet.
  2. H5T_ORDER_NONE only works for reference and fixed-length
  string.
  3. For opaque type, the order will be ignored.
  4. For compound type, all restrictions above apply to the
  members.

  note: Special considerations:
  since: 1.0.0

  </details>

  **C implementation:** [H5Torder.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=en#line-177)

  Source: [H5Torder.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=en#line-159) · [H5Tpublic.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2731) · [LMX adapter: document.lm2:47537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47537)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b424179bd754d289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L47582)

  H5Tset_pad() sets the least and most-significant bits padding types. Available values are: \padding_type

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L47582):**

  ```lm2
  document\hdf5\hdf5\H5Tset_pad(input_type_id input_lsb input_msb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tset_pad

  Purpose:	Sets the LSB and MSB pad types.

  since: 1.2.0

  </details>

  **C implementation:** [H5Tpad.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=en#line-72)

  Source: [H5Tpad.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=en#line-62) · [H5Tpublic.h:2840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2840) · [LMX adapter: document.lm2:47571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47571)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_492f7dc636809e9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L56162)

  H5Tset_precision() sets the precision of an atomic datatype. The precision is the number of significant bits which, unless padding is present, is 8 times larger than the value returned by H5Tget_size().

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L56162):**

  ```lm2
  document\hdf5\hdf5\H5Tset_precision(input_type_id input_prec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the precision is increased then the offset is decreased and
  then the size is increased to insure that significant bits do not
  "hang over" the edge of the datatype.

  Changing the precision of an #H5T_STRING automatically changes
  the size as well. The precision must be a multiple of 8.

  When decreasing the precision of a floating point type, set the
  locations and sizes of the sign, mantissa, and exponent fields
  first.

  When called with a #H5T_COMPLEX datatype, H5Tset_precision() sets
  the precision for the base datatype of the complex number datatype.

  -------------------------------------------------------------------------
  Function:	H5Tset_precision

  Purpose:	Sets the precision of a datatype.  The precision is
  the number of significant bits which, unless padding is
  present, is 8 times larger than the value returned by
  H5Tget_size().

  If the precision is increased then the offset is decreased
  and then the size is increased to insure that significant
  bits do not "hang over" the edge of the datatype.

  The precision property of strings is read-only.

  When decreasing the precision of a floating point type, set
  the locations and sizes of the sign, mantissa, and exponent
  fields first.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tprecis.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=en#line-120)

  Source: [H5Tprecis.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=en#line-97) · [H5Tpublic.h:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2770) · [LMX adapter: document.lm2:56151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f6dbb04b9c86811c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L47597)

  H5Tset_sign() sets the sign property for an integer type: \sign_prop

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L47597):**

  ```lm2
  document\hdf5\hdf5\H5Tset_sign(input_type_id input_sign)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Tset_sign

  Purpose:     Sets the sign property for an integer.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfixed.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=en#line-98)

  Source: [H5Tfixed.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=en#line-88) · [H5Tpublic.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2859) · [LMX adapter: document.lm2:47587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47587)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7f98079849508380).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L56176)

  H5Tset_size() sets the total size, `size`, in bytes, for a datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L56176):**

  ```lm2
  document\hdf5\hdf5\H5Tset_size(input_type_id input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  size must have a positive value unless it is passed in as
  #H5T_VARIABLE and the datatype is a string datatype.

  Numeric datatypes: If the datatype is atomic and the size
  is decreased so that significant bits of the datatype extend
  beyond the edge of the new size, then the offset property of the
  datatype is decreased toward zero.  If the offset becomes zero
  and the significant bits of the datatype still hang over the edge
  of the new size, then the number of significant bits is decreased.

  String or character datatypes: The size set for a string
  datatype should include space for the null-terminator character,
  otherwise it will not be stored on (or retrieved from) the
  disk. Adjusting the size of a string automatically sets the
  precision to `8*size.`

  Variable-length string datatypes: If `dtype_id` is a
  variable-length string, size must normally be set to #H5T_VARIABLE.
  See \ref_vlen_strings.

  Compound datatypes: This function may be used to increase or
  decrease the size of a compound datatype, but the function will
  fail if the new size is too small to accommodate all member fields.

  Ineligible datatypes: This function cannot be used with
  enumerated datatypes (#H5T_ENUM), array datatypes (#H5T_ARRAY),
  variable-length array datatypes (#H5T_VLEN), reference datatypes
  (#H5T_REFERENCE), or complex number datatypes (#H5T_COMPLEX).

  -------------------------------------------------------------------------
  Function:    H5Tset_size

  Purpose:    Sets the total size in bytes for a datatype (this operation
  is not permitted on reference datatypes).  If the size is
  decreased so that the significant bits of the datatype
  extend beyond the edge of the new size, then the `offset'
  property is decreased toward zero.  If the `offset' becomes
  zero and the significant bits of the datatype still hang
  over the edge of the new size, then the number of significant
  bits is decreased.

  Adjusting the size of an H5T_STRING automatically sets the
  precision to 8*size.

  All datatypes have a positive size.

  see: H5Tget_size()

  since: 1.0.0

  </details>

  **C implementation:** [H5T.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3092)

  Source: [H5T.c:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3070) · [H5Tpublic.h:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2683) · [LMX adapter: document.lm2:56166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56166)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64f4825519d26d70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L47612)

  H5Tset_strpad() defines the type of padding used for a string datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L47612):**

  ```lm2
  document\hdf5\hdf5\H5Tset_strpad(input_type_id input_strpad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The method used to store character strings differs with the
  programming language.  C usually null terminates strings while
  Fortran left-justifies and space-pads strings.

  Valid values of `strpad` are as follows:
  \str_pad_type
  When converting from a longer string to a shorter string, the
  behavior is as follows. If the shorter string is #H5T_STR_NULLPAD
  or #H5T_STR_SPACEPAD, then the string is simply truncated. If
  the short string is #H5T_STR_NULLTERM, it is truncated and a null
  terminator is appended.

  When converting from a shorter string to a longer string, the
  longer string is padded on the end by appending nulls or spaces.

  -------------------------------------------------------------------------
  Function:	H5Tset_strpad

  Purpose:	The method used to store character strings differs with the
  programming language: C usually null terminates strings while
  Fortran left-justifies and space-pads strings.	This property
  defines the storage mechanism for the string.

  When converting from a long string to a short string if the
  short string is H5T_STR_NULLPAD or H5T_STR_SPACEPAD then the
  string is simply truncated; otherwise if the short string is
  H5T_STR_NULLTERM it will be truncated and a null terminator
  is appended.

  When converting from a short string to a long string, the
  long string is padded on the end by appending nulls or
  spaces.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tstrpad.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=en#line-88)

  Source: [H5Tstrpad.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=en#line-65) · [H5Tpublic.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3002) · [LMX adapter: document.lm2:47602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47602)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c768ec7712a6fbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L48421)

  H5Tset_tag() tags an opaque datatype `type` with a descriptive ASCII identifier, `tag.`

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L48421):**

  ```lm2
  document\hdf5\hdf5\H5Tset_tag(input_type input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  tag is intended to provide a concise description; the maximum
  size is hard-coded in the HDF5 library as 256 bytes
  (#H5T_OPAQUE_TAG_MAX).

  1.6.5 The #H5T_OPAQUE_TAG_MAX macro constant, specifying the
  maximum size of an opaque datatype tag, was added in
  H5Tpublic.h.

  -------------------------------------------------------------------------
  Function:	H5Tset_tag

  Purpose:	Tag an opaque datatype with a unique ASCII identifier.

  since: 1.2.0

  </details>

  **C implementation:** [H5Topaque.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=en#line-36)

  Source: [H5Topaque.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=en#line-26) · [H5Tpublic.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2033) · [LMX adapter: document.lm2:48411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48411)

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

- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52782)

  H5Tarray_create1() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.

  **Result:** \hid_t{array datatype}

  **Call shape [`H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52782):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create1(input_base_id input_ndims input_dim input_perm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rank is the number of dimensions and the size of each dimension
  is specified in the array dims. The value of rank is currently
  limited to #H5S_MAX_RANK and must be greater than 0 (zero). All
  dimension sizes specified in dims must be greater than 0 (zero).

  The array `perm` is designed to contain the dimension permutation,
  i.e. C versus FORTRAN array order.   (The parameter perm is
  currently unused and is not yet implemented.)

  1.8.0 Function H5Tarray_create() renamed to H5Tarray_create1()
  and deprecated in this release.

  deprecated: This function has been renamed from H5Tarray_create() and is
  deprecated in favor of the macro #H5Tarray_create or the function
  H5Tarray_create2().

  since: 1.4.0

  </details>

  **C implementation:** [H5Tarray.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-309)

  Source: [H5Tpublic.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3230) · [LMX adapter: document.lm2:52768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52768) · [H5Tpublic.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3265) · [LMX adapter: document.lm2:52768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52768)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e6ce748c51d49c5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L57014)

  H5Tarray_create2() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.

  **Result:** \hid_t{array datatype}

  **Call shape [`H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L57014):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create2(input_base_id input_ndims input_dim)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ndims is the number of dimensions and the size of each dimension
  is specified in the array `dim.` The value of `rank` is
  currently limited to #H5S_MAX_RANK and must be greater than 0
  (zero). All dimension sizes specified in `dim` must be greater
  than 0 (zero).

  since: 1.8.0

  </details>

  **C implementation:** [H5Tarray.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-81)

  Source: [H5Tpublic.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1944) · [LMX adapter: document.lm2:57002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57002) · [H5Tpublic.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1968) · [LMX adapter: document.lm2:57002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a77ce635069ed867).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L44178)

  ------------------------------------------------------------------------- Function: H5Tclose

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L44178):**

  ```lm2
  document\hdf5\hdf5\H5Tclose(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Frees a datatype and all associated memory.

  </details>

  **C implementation:** [H5T.c:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2671)

  Source: [H5T.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2661) · [H5Tpublic.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1364) · [LMX adapter: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4001680d6069497).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45924)

  ------------------------------------------------------------------------- Function: H5Tclose_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45924):**

  ```lm2
  document\hdf5\hdf5\H5Tclose_async(input_app_file input_app_func input_app_line input_type_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Tclose.

  </details>

  **C implementation:** [H5T.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2702)

  Source: [H5T.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2692) · [H5Tpublic.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1381) · [LMX adapter: document.lm2:45910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45910)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_508b77be9f08a5ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L50206)

  H5Tcommit1() commits the transient datatype (not immutable) to a file, turning it into a named datatype.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L50206):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit1(input_loc_id input_name input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The datatype `dtype_id` is committed as a named datatype at the
  location `loc_id`, which is either a file or group identifier,
  with the name `name.`

  name can be a relative path based at `loc_id` or an absolute
  path from the root of the file. Use of this function requires
  that any intermediate groups specified in the path already exist.

  As is the case for any object in a group, the length of the name
  of a named datatype is not limited.

  See H5Tcommit_anon() for a discussion of the differences between
  H5Tcommit() and H5Tcommit_anon().

  This function will not accept a datatype that cannot actually
  hold data. This currently includes compound datatypes with no
  fields and enumerated datatypes with no members.

  1.8.7 Function modified in this release to reject datatypes that
  will not accommodate actual data, such as a compound datatype with
  no fields or an enumerated datatype with no members.
  1.8.0 C function H5Tcommit() renamed to H5Tcommit1() and deprecated
  in this release.

  -------------------------------------------------------------------------
  Function:	H5Tcommit1

  Purpose:	Save a transient datatype to a file and turn the type handle
  into a named, immutable type.

  Note:	Deprecated in favor of H5Tcommit2

  deprecated: This function has been renamed from H5Tcommit() and is
  deprecated in favor of the macro #H5Tcommit or the function
  H5Tcommit2().

  since: 1.2.0

  </details>

  **C implementation:** [H5Tdeprec.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-92)

  Source: [H5Tdeprec.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-79) · [H5Tpublic.h:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3159) · [LMX adapter: document.lm2:50194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50194)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_144b479d3b59a469).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L50476)

  H5Tcommit2() saves a transient datatype as an immutable committed datatype in a file. The datatype specified by `dtype_id` is committed to the file with the name name at the location specified by `loc_id` and with the datatype creation and access property lists `tcpl_id` and `tapl_id`, respectively.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L50476):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit2(input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  loc_id may be a file identifier, or a group identifier within
  that file. `name` may be either an absolute path in the file or
  a relative path from `loc_id` naming the newly-committed datatype.

  The link creation property list, `lcpl_id`, governs creation of
  the link(s) by which the new committed datatype is accessed and
  the creation of any intermediate groups that may be missing.

  Once committed, this datatype may be used to define the datatype
  of any other dataset or attribute in the file.

  This function will not accept a datatype that cannot actually hold
  information. This currently includes compound datatypes with no
  fields and enumerated datatypes with no members.

  Committed datatypes are sometimes referred to as named datatypes.

  1.8.7 Function modified in this release to reject datatypes that
  will not accommodate actual data, such as a compound datatype
  with no fields or an enumerated datatype with no members.

  -------------------------------------------------------------------------
  Function:    H5Tcommit2

  Purpose:     Save a transient datatype to a file and turn the type handle
  into a "named", immutable type.

  since: 1.8.0

  </details>

  **C implementation:** [H5Tcommit.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-160)

  Source: [H5Tcommit.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-149) · [H5Tpublic.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1431) · [LMX adapter: document.lm2:50457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50457)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b3bf0e8f7a02355b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L43361)

  H5Tcommit_anon() explicitly includes property lists, which provides for greater control of the creation process and of the properties of the new named datatype. H5Tcommit() always uses default properties. H5Tcommit_anon() neither provides the new named datatype's name nor links it into the HDF5 file structure; those actions must be performed separately through a call to H5Olink(), which offers greater control over linking.

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L43361):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_anon(input_loc_id input_type_id input_tcpl_id input_tapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will not accept a datatype that cannot actually
  hold data. This currently includes compound datatypes with no
  fields and enumerated datatypes with no members.

  1.8.7 Function modified in this release to reject datatypes that
  will not accommodate actual data, such as a compound datatype
  with no fields or an enumerated datatype with no members.

  -------------------------------------------------------------------------
  Function:    H5Tcommit_anon

  Purpose:     Save a transient datatype to a file and turn the type handle
  into a "named", immutable type.

  The resulting ID should be linked into the file with
  H5Olink or it will be deleted when closed.

  Note:        The datatype access property list is unused currently, but
  is checked for sanity anyway.

  since: 1.2.0

  </details>

  **C implementation:** [H5Tcommit.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-309)

  Source: [H5Tcommit.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-292) · [H5Tpublic.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1533) · [LMX adapter: document.lm2:43347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43347)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5662eefbfbafdf04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L45308)

  ------------------------------------------------------------------------- Function: H5Tcommit_async

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L45308):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Tcommit2

  </details>

  **C implementation:** [H5Tcommit.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-185)

  Source: [H5Tcommit.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-175) · [H5Tpublic.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1479) · [LMX adapter: document.lm2:45287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45287)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_022f5538c7d4ba7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L44221)

  1.8.0 Fortran API was added

  **Result:** true/false/Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L44221):**

  ```lm2
  document\hdf5\hdf5\H5Tcommitted(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Tcommitted

  Purpose:     Determines if a datatype is committed or not.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tcommit.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-568)

  Source: [H5Tcommit.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-558) · [H5Tpublic.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1606) · [LMX adapter: document.lm2:44214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_484bdc346bc87c05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L52272)

  -------------------------------------------------------------------------- H5Tconvert() converts `nelmts` elements from a source datatype, specified by `src_id`, to a destination datatype, `dst_id.` The source elements are packed in `buf` and on return the destination elements will be packed in `buf.` That is, the conversion is performed in place.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L52272):**

  ```lm2
  document\hdf5\hdf5\H5Tconvert(input_src_id input_dst_id input_nelmts input_buf input_background input_plist_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The optional background buffer is for use with compound datatypes.
  It is an array of `nelmts` values for the destination datatype
  which can then be merged with the converted values to recreate the
  compound datatype. For instance, background might be an array of
  structs with the `a` and `b` fields already initialized and the
  conversion of buf supplies the `c` and `d` field values.

  The parameter `plist_id` contains the dataset transfer property list
  identifier which is passed to the conversion functions. As of
  Release 1.2, this parameter is only used to pass along the
  variable-length datatype custom allocation information.

  1.6.3 `nelmts` parameter type changed to size_t.
  1.4.0 `nelmts` parameter type changed to hsize_t.

  -------------------------------------------------------------------------
  Function:  H5Tconvert

  Purpose:   Convert NELMTS elements from type SRC_ID to type DST_ID. The
  source elements are packed in BUF and on return the
  destination will be packed in BUF. That is, the conversion
  is performed in place.

  The optional background buffer is an
  array of NELMTS values of destination type which are merged
  with the converted values to fill in cracks (for instance,
  BACKGROUND might be an array of structs with the `a' and `b'
  fields already initialized and the conversion of BUF supplies
  the `c' and `d' field values). The PLIST_ID a dataset transfer
  property list which is passed to the conversion functions.  (It's
  currently only used to pass along the VL datatype custom allocation
  information -QAK 7/1/99)

  note: H5Tconvert() will not resize the buffer `buf`; it must be large
  enough to hold the larger of the input and output data.

  since: 1.0.0

  </details>

  **C implementation:** [H5T.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3721)

  Source: [H5T.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3700) · [H5Tpublic.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3035) · [LMX adapter: document.lm2:52253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52253)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5aab4e8865f5d8fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L44069)

  ------------------------------------------------------------------------- Function: H5Tcopy

  **Result:** Success:    The ID of a new datatype

  Failure:    H5I_INVALID_HID

  Note:        The returned type is always transient and unlocked. If the
  TYPE_ID argument is a dataset instead of a datatype then
  this function returns a transient, modifiable datatype
  which is a copy of the dataset's datatype.

  -------------------------------------------------------------------------

  **Call shape [`H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L44069):**

  ```lm2
  document\hdf5\hdf5\H5Tcopy(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Copies a datatype.  The resulting datatype is not locked.
  The datatype should be closed when no longer needed by
  calling H5Tclose().

  </details>

  **C implementation:** [H5T.c:2575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2575)

  Source: [H5T.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2556) · [H5Tpublic.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1339) · [LMX adapter: document.lm2:44059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44059)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_472001ced27346b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L44541)

  H5Tcreate() creates a new datatype of the specified class with the specified number of bytes. This function is used only with the following datatype classes: - #H5T_COMPOUND - #H5T_OPAQUE - #H5T_ENUM - #H5T_STRING

  **Result:** \hid_t{datatype}

  Success:    A new type identifier.

  Failure:    Negative

  Errors:
  ARGS      BADVALUE    Invalid size.
  DATATYPE  CANTINIT    Can't create type.
  DATATYPE  CANTREGISTER    Can't register datatype ID.

  -------------------------------------------------------------------------

  **Call shape [`H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L44541):**

  ```lm2
  document\hdf5\hdf5\H5Tcreate(input_type input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Other datatypes, including integer and floating-point datatypes,
  are typically created by using H5Tcopy() to copy and modify a
  predefined datatype.

  When creating a variable-length string datatype, `size` must
  be #H5T_VARIABLE; see \ref_vlen_strings.

  When creating a fixed-length string datatype, `size` will
  be the length of the string in bytes. The length of the
  string in characters will depend on i the encoding used; see
  #H5Pset_char_encoding.

  ENUMs created with this function have a signed native integer
  base datatype.  Use H5Tenum_create() if a different integer base
  datatype is required.

  The datatype identifier returned from this function should be
  released with H5Tclose or resource leaks will result.

  -------------------------------------------------------------------------
  Function:   H5Tcreate

  Purpose:    Create a new type and initialize it to reasonable values.
  The type is a member of type class TYPE and is SIZE bytes.

  see: H5Tclose()

  since: 1.0.0

  </details>

  **C implementation:** [H5T.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2533)

  Source: [H5T.c:2515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2515) · [H5Tpublic.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1296) · [LMX adapter: document.lm2:44529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e448afc3841faee2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L42684)

  H5Tenum_create() creates a new enumeration datatype based on the specified base datatype, dtype_id, which must be an integer datatype.

  **Result:** \hid_t{enumeration datatype}

  Success:	ID of new enumeration data type

  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L42684):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_create(input_base_id)
  ```

  <a id="worked-capi_9bc7c4fba3113347"></a>
  **LMX example · `H5Tenum_create`**

  Collect the inputs of `H5Tenum_create` in one method description.

  ```lm2
  ReadH5TenumCreate:
      document\hdf5\hdf5\hid_t: base_id
      return: document\hdf5\hdf5\hid_t
      run:
          return: document\hdf5\hdf5\H5Tenum_create(base_id)
  ```

  Calling `run` yields a `hid_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  If a particular architecture datatype is required, a little endian
  or big endian datatype for example, use a native datatype as the
  base datatype and use H5Tconvert()  on values as they are read
  from or written to a dataset.

  -------------------------------------------------------------------------
  Function:	H5Tenum_create

  Purpose:	Create a new enumeration data type based on the specified
  TYPE, which must be an integer type.

  since: 1.2.0

  </details>

  **C implementation:** [H5Tenum.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-43)

  Source: [H5Tenum.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-30) · [H5Tpublic.h:1798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1798) · [LMX adapter: document.lm2:42675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42675)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bc7c4fba3113347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L50047)

  H5Tenum_insert() inserts a new enumeration datatype member into an enumeration datatype.

  **Result:** \herr_t

  Success:	non-negative

  Failure:	negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L50047):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_insert(input_type input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  type_id is the datatype identifier for the enumeration datatype,
  name is the name of the new member, and `value` points to the
  value of the new member.

  name and `value` must both be unique within `dtype_id.`

  value points to data which must be of the integer base datatype
  used when the enumeration datatype was created. If a particular
  architecture datatype is required, a little endian or big endian
  datatype for example, use a native datatype as the base datatype
  and use H5Tconvert() on values as they are read from or written
  to a dataset.

  -------------------------------------------------------------------------
  Function:	H5Tenum_insert

  Purpose:	Insert a new enumeration data type member into an enumeration
  type. TYPE is the enumeration type, NAME is the name of the
  new member, and VALUE points to the value of the new member.
  The NAME and VALUE must both be unique within the TYPE. VALUE
  points to data which is of the data type defined when the
  enumeration type was created.

  since: 1.2.0

  </details>

  **C implementation:** [H5Tenum.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-120)

  Source: [H5Tenum.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-103) · [H5Tpublic.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1820) · [LMX adapter: document.lm2:50035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50035)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2a28f77d5b4e27a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L52248)

  H5Tfind() finds a conversion function that can handle a conversion from type `src_id` to type `dst_id.` The `pcdata` argument is a pointer to a pointer to type conversion data which was created and initialized by the soft type conversion function of this path when the conversion function was installed on the path.

  **Result:** Returns a pointer to a suitable conversion function if successful.
  Otherwise returns NULL.

  **Call shape [`H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L52248):**

  ```lm2
  document\hdf5\hdf5\H5Tfind(input_src_id input_dst_id input_pcdata)
  ```

  **C implementation:** [H5T.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3636)

  Source: [H5Tdevelop.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=en#line-174) · [LMX adapter: document.lm2:52236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52236) · [H5Tdevelop.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=en#line-193) · [LMX adapter: document.lm2:52236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52236)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef2f61dd6a89bff7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L51367)

  H5Tinsert() adds another member to the compound datatype, specified type_id.

  **Result:** \herr_t

  Success:	Non-negative, the PARENT_ID compound data
  type is modified to include a copy of the
  member type MEMBER_ID.

  Failure:	Negative

  Errors:

  -------------------------------------------------------------------------

  **Call shape [`H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L51367):**

  ```lm2
  document\hdf5\hdf5\H5Tinsert(input_parent_id input_name input_offset input_member_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new member has a `name` which must be unique within the
  compound datatype. The `offset` argument defines the start of the
  member in an instance of the compound datatype, and `member_id`
  is the datatype identifier of the new member.

  -------------------------------------------------------------------------
  Function:	H5Tinsert

  Purpose:	Adds another member to the compound datatype PARENT_ID.  The
  new member has a NAME which must be unique within the
  compound datatype. The OFFSET argument defines the start of
  the member in an instance of the compound datatype, and
  MEMBER_ID is the type of the new member.

  note: Members of a compound datatype do not have to be atomic
  datatypes; a compound datatype can have a member which is a
  compound datatype.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tcompound.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-317)

  Source: [H5Tcompound.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-297) · [H5Tpublic.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1752) · [LMX adapter: document.lm2:51352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1904eaf9327c1d2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L44194)

  ------------------------------------------------------------------------- Function: H5Tlock

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L44194):**

  ```lm2
  document\hdf5\hdf5\H5Tlock(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:    Locks a type, making it read only and non-destructable.
  This is normally done by the library for predefined datatypes so
  the application doesn't inadvertently change or delete a
  predefined type.

  Once a datatype is locked it can never be unlocked unless
  the entire library is closed.

  </details>

  **C implementation:** [H5T.c:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2799)

  Source: [H5T.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2783) · [H5Tpublic.h:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1412) · [LMX adapter: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b24512258d1a5d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L48224)

  H5Topen1() opens a named datatype at the location specified by loc_id and returns an identifier for the datatype. `loc_id` can be either a file or group identifier. The identifier should eventually be closed by calling H5Tclose() to release resources.

  **Result:** \herr_t

  Success:	Object ID of the named datatype.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L48224):**

  ```lm2
  document\hdf5\hdf5\H5Topen1(input_loc_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.8.0 Function H5Topen() renamed to H5Topen1() and deprecated in
  this release.

  -------------------------------------------------------------------------
  Function:	H5Topen1

  Purpose:	Opens a named datatype.

  Note:	Deprecated in favor of H5Topen2

  deprecated: This function has been renamed from H5Topen() and is
  deprecated in favor of the macro #H5Topen or the function
  H5Topen2().

  since: 1.0.0

  </details>

  **C implementation:** [H5Tdeprec.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-154)

  Source: [H5Tdeprec.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-140) · [H5Tpublic.h:3204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3204) · [LMX adapter: document.lm2:48177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48177)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24e3dd1234dd282d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L50190)

  -------------------------------------------------------------------------- H5Topen2() opens a committed datatype at the location specified by `loc_id` and returns an identifier for the datatype. \p loc_id is either a file or group identifier. The identifier should eventually be closed by calling H5Tclose() to release resources.

  **Result:** \hid_t{datatype}

  Success:    Object ID of the named datatype

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L50190):**

  ```lm2
  document\hdf5\hdf5\H5Topen2(input_loc_id input_name input_tapl_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The committed datatype is opened with the datatype access property
  list tapl_id.

  -------------------------------------------------------------------------
  Function:    H5Topen2

  Purpose:     Opens a named datatype using a Datatype Access Property
  List.

  since: 1.8.0

  </details>

  **C implementation:** [H5Tcommit.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-680)

  Source: [H5Tcommit.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-667) · [H5Tpublic.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1495) · [LMX adapter: document.lm2:50175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d15abcf0ce33dd57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L45518)

  ------------------------------------------------------------------------- Function: H5Topen_async

  **Result:** Success:    Object ID of the named datatype

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L45518):**

  ```lm2
  document\hdf5\hdf5\H5Topen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_tapl_id input_es_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Asynchronous version of H5Topen2.

  </details>

  **C implementation:** [H5Tcommit.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-706)

  Source: [H5Tcommit.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-694) · [H5Tpublic.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1519) · [LMX adapter: document.lm2:45500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-45500)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63cd2072268c256e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L44202)

  ------------------------------------------------------------------------- Function: H5Tpack

  **Result:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L44202):**

  ```lm2
  document\hdf5\hdf5\H5Tpack(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Recursively removes padding from within a compound datatype
  to make it more efficient (space-wise) to store that data.

  </details>

  **C implementation:** [H5Tcompound.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-357)

  Source: [H5Tcompound.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-346) · [H5Tpublic.h:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1780) · [LMX adapter: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f0b4ffc4b1f51a1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L44565)

  H5Tregister() registers a hard or soft conversion function for a datatype conversion path. The parameter `pers` indicates whether a conversion function is hard (#H5T_PERS_HARD) or soft (#H5T_PERS_SOFT). User-defined functions employing compiler casting are designated as \Emph{hard}; other user-defined conversion functions registered with the HDF5 library (with H5Tregister() ) are designated as \Emph{soft}. The HDF5 library also has its own hard and soft conversion functions.

  **Result:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L44565):**

  ```lm2
  document\hdf5\hdf5\H5Tregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A conversion path can have only one hard function. When type is
  #H5T_PERS_HARD, `func` replaces any previous hard function.

  When type is #H5T_PERS_SOFT, H5Tregister() adds the function to the
  end of the master soft list and replaces the soft function in all
  applicable existing conversion paths. Soft functions are used when
  determining which conversion function is appropriate for this path.

  The `name` is used only for debugging and should be a short
  identifier for the function.

  The path is specified by the source and destination datatypes \p
  src_id and `dst_id.` For soft conversion functions, only the class
  of these types is important.

  The type of the conversion function pointer is declared as:
  this H5T_conv_t_snip

  The `H5T_cdata_t` `struct` is declared as:
  this H5T_cdata_t_snip

  -------------------------------------------------------------------------
  Function:    H5Tregister

  Purpose:    Register a hard or soft conversion function for a data type
  conversion path.  The path is specified by the source and
  destination data types SRC_ID and DST_ID (for soft functions
  only the class of these types is important). If FUNC is a
  hard function then it replaces any previous path; if it's a
  soft function then it replaces all existing paths to which it
  applies and is used for any new path to which it applies as
  long as that path doesn't have a hard function.

  since: 1.6.3 The following change occurred in the `H5T_conv_t` function:
  the `nelmts` parameter type changed to size_t.

  </details>

  **C implementation:** [H5T.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3459)

  Source: [H5T.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3442) · [H5Tdevelop.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=en#line-91) · [LMX adapter: document.lm2:44546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44546)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b068f060dfbf4898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L44579)

  H5Tunregister() removes a conversion function matching criteria such as soft or hard conversion, source and destination types, and the conversion function.

  **Result:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L44579):**

  ```lm2
  document\hdf5\hdf5\H5Tunregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a user is trying to remove a conversion function he registered,
  all parameters can be used. If he is trying to remove a library's
  default conversion function, there is no guarantee the `name` and
  func parameters will match the user's chosen values. Passing in
  some values may cause this function to fail. A good practice is to
  pass in NULL as their values.

  All parameters are optional. The missing parameters will be used to
  generalize the search criteria.

  The conversion function pointer type declaration is described in
  H5Tregister().

  1.6.3 The following change occurred in the `H5T_conv_t` function:
  the `nelmts` parameter type changed to size_t.

  -------------------------------------------------------------------------
  Function:  H5Tunregister

  Purpose:   Removes conversion paths that match the specified criteria.
  All arguments are optional. Missing arguments are wild cards.
  The special no-op path cannot be removed.

  </details>

  **C implementation:** [H5T.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3600)

  Source: [H5T.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3586) · [H5Tdevelop.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=en#line-139) · [LMX adapter: document.lm2:44546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44546)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f418269c2e6bc7cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L42692)

  ------------------------------------------------------------------------- Function: H5Tvlen_create

  **Result:** Success:    ID of new VL datatype
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L42692):**

  ```lm2
  document\hdf5\hdf5\H5Tvlen_create(input_base_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Create a new variable-length datatype based on the
  specified base datatype ID.

  </details>

  **C implementation:** [H5Tvlen.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tvlen.c&lang=en#line-139)

  Source: [H5Tvlen.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tvlen.c&lang=en#line-127) · [H5Tpublic.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1906) · [LMX adapter: document.lm2:42675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42675)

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

- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L43920)

  ------------------------------------------------------------------------- Function: H5Tcompiler_conv

  **Result:** true:           hard conversion.
  false:          soft conversion.
  FAIL:           failed.

  -------------------------------------------------------------------------

  **Call shape [`H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L43920):**

  ```lm2
  document\hdf5\hdf5\H5Tcompiler_conv(input_src_id input_dst_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:   Finds out whether the library's conversion function from
  type src_id to type dst_id is a compiler (hard) conversion.
  A hard conversion uses compiler's casting; a soft conversion
  uses the library's own conversion function.

  </details>

  **C implementation:** [H5T.c:3680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3680)

  Source: [H5T.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3665) · [H5Tdevelop.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=en#line-194) · [LMX adapter: document.lm2:43911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-43911)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f03f74fe27735cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L42705)

  ------------------------------------------------------------------------- Function: H5Tcomplex_create

  **Result:** Success:    ID of new complex number datatype
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L42705):**

  ```lm2
  document\hdf5\hdf5\H5Tcomplex_create(input_base_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Create a new complex number datatype based on the specified
  base datatype ID.

  </details>

  **C implementation:** [H5Tcomplex.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcomplex.c&lang=en#line-76)

  Source: [H5Tcomplex.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcomplex.c&lang=en#line-64) · [H5Tpublic.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2006) · [LMX adapter: document.lm2:42696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42696)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35547b0743645c3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L42559)

  H5Tdecode1() Given an object description of datatype in binary in a buffer, H5Tdecode() reconstructs the HDF5 datatype object and returns a new object handle for it. The binary description of the object is encoded by H5Tencode(). User is responsible for passing in the right buffer.

  **Result:** \hid_t{datatype}

  Success:    datatype ID(non-negative)

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L42559):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode1(input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The datatype identifier returned by this function can be released
  with H5Tclose() when the identifier is no longer needed so that
  resource leaks will not develop.
  2.0.0 C function H5Tdecode() renamed to H5Tdecode1() and deprecated
  in this release.

  -------------------------------------------------------------------------
  Function:  H5Tdecode1

  Purpose:   Decode a binary object description and return a new object
  handle.

  Note:      Deprecated in favor of H5Tdecode2

  deprecated: This function has been renamed from H5Tdecode() and is
  deprecated in favor of the macro #H5Tdecode or the function
  H5Tdecode2().

  since: 1.8.0

  </details>

  **C implementation:** [H5Tdeprec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-208)

  Source: [H5Tdeprec.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=en#line-193) · [H5Tpublic.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3130) · [LMX adapter: document.lm2:42529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-42529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e31ee69049adc3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L46673)

  H5Tdecode2() Given an object description of datatype in binary in a buffer, H5Tdecode2() reconstructs the HDF5 datatype object and returns a new object handle for it. The binary description of the object is encoded by H5Tencode(). User is responsible for passing in the right buffer.

  **Result:** \hid_t{datatype}

  Success:    datatype ID(non-negative)

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L46673):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode2(input_buf input_buf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The datatype identifier returned by this function can be released
  with H5Tclose() when the identifier is no longer needed so that
  resource leaks will not develop.

  -------------------------------------------------------------------------
  Function:  H5Tdecode2

  Purpose:   Decode a binary object description and return a new object
  handle.

  since: 2.0.0

  </details>

  **C implementation:** [H5T.c:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3846)

  Source: [H5T.c:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3833) · [H5Tpublic.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1663) · [LMX adapter: document.lm2:46661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-46661)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_48c6cf05e3aa95a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L47453)

  H5Tdetect_class() determines whether the datatype specified in type_id contains any datatypes of the datatype class specified in `dtype_class.`

  **Result:** \htri_t

  true (1) or false (0) on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L47453):**

  ```lm2
  document\hdf5\hdf5\H5Tdetect_class(input_type_id input_cls)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is useful primarily in recursively examining all the
  fields and/or base types of compound, array, and variable-length
  datatypes.

  Valid class identifiers, as defined in H5Tpublic.h, are:
  this H5T_class_t_snip

  -------------------------------------------------------------------------
  Function:   H5Tdetect_class

  Purpose:    Check whether a datatype contains (or is) a certain type of
  datatype.

  since: 1.6.0

  </details>

  **C implementation:** [H5T.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2895)

  Source: [H5T.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2884) · [H5Tpublic.h:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2127) · [LMX adapter: document.lm2:47442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c93efa6b341fa86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L54003)

  H5Tencode() Given datatype identifier, H5Tencode() converts a datatype description into binary form in a buffer. Using this binary form in the buffer, a datatype object can be reconstructed using H5Tdecode() to return a new object handle (`hid_t`) for this datatype.

  **Result:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L54003):**

  ```lm2
  document\hdf5\hdf5\H5Tencode(input_obj_id input_buf input_nalloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the provided buffer is NULL, only the size of buffer needed is
  returned through `nalloc.`

  A preliminary H5Tencode() call can be made to find out the size
  of the buffer needed. This value is returned as `nalloc.` That
  value can then be assigned to `nalloc` for a second H5Tencode()
  call, which will retrieve the actual encoded object.

  If the library finds that `nalloc` is not big enough for the
  object, it simply returns the size of the buffer needed through
  nalloc without encoding the provided buffer.

  -------------------------------------------------------------------------
  Function:  H5Tencode

  Purpose:   Given an datatype ID, converts the object description into
  binary in a buffer.

  since: 1.2.0

  </details>

  **C implementation:** [H5T.c:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3812)

  Source: [H5T.c:3799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3799) · [H5Tpublic.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1629) · [LMX adapter: document.lm2:53976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53976)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_358340569b5b59ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L51635)

  H5Tenum_nameof() finds the symbol name that corresponds to the specified `value` of the enumeration datatype `type.`

  **Result:** Returns a non-negative value if successful. Otherwise returns a
  negative value

  **Call shape [`H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L51635):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_nameof(input_type input_value input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  At most `size` characters of the symbol `name` are copied into
  the `name` buffer. If the entire symbol name and null terminator
  do not fit in the name buffer, then as many characters as possible
  are copied (not null terminated) and the function fails.

  since: 1.2.0

  </details>

  **C implementation:** [H5Tenum.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-284)

  Source: [H5Tpublic.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1851) · [LMX adapter: document.lm2:51621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51621) · [H5Tpublic.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1876) · [LMX adapter: document.lm2:51621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-51621)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_092b29263296fde0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50868)

  H5Tenum_valueof() finds the value that corresponds to the specified name of the enumeration datatype `dtype_id.`

  **Result:** \herr_t

  **Call shape [`H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50868):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_valueof(input_type input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Values returned in `value` will be of the enumerated type's
  base type, that is, the datatype used by H5Tenum_create() when
  the enumerated type was created.

  The `value` buffer must be at least large enough to hold a value
  of that base type. If the size is unknown, you can determine it
  with H5Tget_size().

  since: 1.2.0

  </details>

  **C implementation:** [H5Tenum.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-414)

  Source: [H5Tpublic.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1877) · [LMX adapter: document.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50857) · [H5Tpublic.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1903) · [LMX adapter: document.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-50857)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a391dfc89a81932).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L44055)

  ------------------------------------------------------------------------- Function: H5Tequal

  **Result:** Success:    true if equal, false if unequal

  Failure:    Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L44055):**

  ```lm2
  document\hdf5\hdf5\H5Tequal(input_type1_id input_type2_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:   Determines if two datatypes are equal.

  </details>

  **C implementation:** [H5T.c:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2763)

  Source: [H5T.c:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2751) · [H5Tpublic.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1395) · [LMX adapter: document.lm2:44046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44046)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a13052c6caa1711).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L44186)

  type_id to be immediately flushed to disk without removing the data from the cache.

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L44186):**

  ```lm2
  document\hdf5\hdf5\H5Tflush(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  HDF5 does not possess full control over buffering.  H5Tflush()
  flushes the internal HDF5 buffers and then asks the operating
  system (the OS) to flush the system buffers for the open
  files. After that, the OS is responsible for ensuring that the
  data is actually flushed to disk.

  -------------------------------------------------------------------------
  Function:    H5Tflush

  Purpose:     Flushes all buffers associated with a named datatype to disk.

  since: 1.10.0

  see: H5Dflush()
  H5Drefresh()
  H5Tflush()
  H5Grefresh()
  H5Oflush()
  H5Orefresh()
  H5Tflush()
  H5Trefresh()
  H5Fstart_swmr_write()
  H5Pget_append_flush()
  H5Pget_object_flush_cb()
  H5Pset_append_flush()
  H5Pset_object_flush_cb()

  </details>

  **C implementation:** [H5Tcommit.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-818)

  Source: [H5Tcommit.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-808) · [H5Tpublic.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1689) · [LMX adapter: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c20a3a088079b14d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L52613)

  H5Tget_array_dims1() returns the sizes of the dimensions and the dimension permutations of the specified array datatype object.

  **Result:** Returns the non-negative number of dimensions of the array type
  if successful; otherwise, returns a negative value.

  **Call shape [`H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L52613):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims1(input_type_id input_dims input_perm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sizes of the dimensions are returned in the array `dims.`

  1.8.0 Function H5Tarray_create() renamed to H5Tarray_create1()
  and deprecated in this release.

  deprecated: This function has been renamed from H5Tget_array_dims() and is
  deprecated in favor of the macro #H5Tget_array_dims or the
  function H5Tget_array_dims2().

  since: 1.4.0

  </details>

  **C implementation:** [H5Tarray.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-357)

  Source: [H5Tpublic.h:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3267) · [LMX adapter: document.lm2:52600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52600) · [H5Tpublic.h:3294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3294) · [LMX adapter: document.lm2:52600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cb4dacd1105d9076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L52545)

  H5Tget_array_dims2() returns the sizes of the dimensions of the specified array datatype object in the array `dims.`

  **Result:** Returns the non-negative number of dimensions of the array type
  if successful; otherwise returns a negative value.

  **Call shape [`H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L52545):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims2(input_type_id input_dims)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.2.0

  </details>

  **C implementation:** [H5Tarray.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-240)

  Source: [H5Tpublic.h:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1986) · [LMX adapter: document.lm2:52534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52534) · [H5Tpublic.h:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2003) · [LMX adapter: document.lm2:52534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52534)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c0ae1644858d651).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L44242)

  ------------------------------------------------------------------------- Function: H5Tget_array_ndims

  **Result:** Success:	Number of dimensions of the array datatype
  Failure:	Negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L44242):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_ndims(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Query the number of dimensions for an array datatype.

  </details>

  **C implementation:** [H5Tarray.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-186)

  Source: [H5Tarray.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=en#line-175) · [H5Tpublic.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1969) · [LMX adapter: document.lm2:44234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc115e02a1c53842).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L44090)

  this H5T_class_t_snip

  **Result:** Success:    One of the non-negative datatype class constants.

  Failure:    H5T_NO_CLASS (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L44090):**

  ```lm2
  document\hdf5\hdf5\H5Tget_class(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:  H5Tget_class

  Purpose:   Returns the datatype class identifier for datatype TYPE_ID.

  note: The library returns #H5T_STRING for both fixed-length and
  variable-length strings.

  note: Unsupported datatype: The time datatype class, #H5T_TIME,
  is not supported. If #H5T_TIME is used, the resulting data will
  be readable and modifiable only on the originating computing
  platform; it will not be portable to other platforms.

  since: 1.0.0

  </details>

  **C implementation:** [H5T.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2831)

  Source: [H5T.c:2819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2819) · [H5Tpublic.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2102) · [LMX adapter: document.lm2:44082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44082)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b6feeda551dfd02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L44078)

  ------------------------------------------------------------------------- Function: H5Tget_create_plist

  **Result:** Success:    ID for a copy of the datatype creation
  property list.  The property list ID should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L44078):**

  ```lm2
  document\hdf5\hdf5\H5Tget_create_plist(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Returns a copy of the datatype creation property list.

  Note:        There are no datatype creation properties currently, just
  object creation ones.

  </details>

  **C implementation:** [H5Tcommit.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-758)

  Source: [H5Tcommit.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-741) · [H5Tpublic.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1586) · [LMX adapter: document.lm2:44059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44059)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edbce227a796797a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L44102)

  ------------------------------------------------------------------------- Function: H5Tget_cset

  **Result:** Success:	The character set of a string type.

  Failure:	H5T_CSET_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L44102):**

  ```lm2
  document\hdf5\hdf5\H5Tget_cset(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	HDF5 is able to distinguish between character sets of
  different nationalities and to convert between them to the
  extent possible.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tcset.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=en#line-39)

  Source: [H5Tcset.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=en#line-25) · [H5Tpublic.h:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2551) · [LMX adapter: document.lm2:44094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_10146c137cd71b0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L44269)

  ------------------------------------------------------------------------- Function: H5Tget_ebias

  **Result:** Success:	The bias

  Failure:	0

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L44269):**

  ```lm2
  document\hdf5\hdf5\H5Tget_ebias(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Retrieves the exponent bias of a floating-point type.

  </details>

  **C implementation:** [H5Tfloat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-145)

  Source: [H5Tfloat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-133) · [H5Tpublic.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2318) · [LMX adapter: document.lm2:44262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44262)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85efabddef1e9438).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L55544)

  H5Tget_fields() retrieves information about the locations of the various bit fields of a floating point datatype. The field positions are bit positions in the significant region of the datatype. Bits are numbered with the least significant bit number zero. Any (or even all) of the arguments can be null pointers.

  **Result:** \herr_t

  **Call shape [`H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L55544):**

  ```lm2
  document\hdf5\hdf5\H5Tget_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfloat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-43)

  Source: [H5Tpublic.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2293) · [LMX adapter: document.lm2:55529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55529) · [H5Tpublic.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2316) · [LMX adapter: document.lm2:55529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-55529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25a830f5de3c555a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L44142)

  this H5T_pad_t_snip

  **Result:** Success:	The internal padding type.

  Failure:	H5T_PAD_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L44142):**

  ```lm2
  document\hdf5\hdf5\H5Tget_inpad(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tget_inpad

  Purpose:	If any internal bits of a floating point type are unused
  (that is, those significant bits which are not part of the
  sign, exponent, or mantissa) then they will be filled
  according to the value of this property.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfloat.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-288)

  Source: [H5Tfloat.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-273) · [H5Tpublic.h:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2352) · [LMX adapter: document.lm2:44134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f61c220dbce8d78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56863)

  Given a compound datatype, `dtype_id`, H5Tget_member_class() returns the datatype class of the member specified by `member_no.`

  **Result:** Returns the datatype class, a non-negative value, if successful;
  otherwise returns a negative value.

  Success: Non-negative

  Failure: H5T_NO_CLASS

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56863):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_class(input_type_id input_membno)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Valid class identifiers, as defined in H5Tpublic.h, are:
  this H5T_class_t_snip

  -------------------------------------------------------------------------
  Function:	H5Tget_member_class

  Purpose:	Returns the datatype class of a member of a compound datatype.

  since: 1.4.0

  </details>

  **C implementation:** [H5Tcompound.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-143)

  Source: [H5Tcompound.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-131) · [H5Tpublic.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2482) · [LMX adapter: document.lm2:56851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a04afbc51d55cdff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L48407)

  H5Tget_member_index() retrieves the index of a field of a compound datatype or an element of an enumeration datatype.

  **Result:** \herr_t

  Success:        index of the member if exists.
  Failure:        -1.

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L48407):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_index(input_type_id input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The name of the target field or element is specified by `name.`

  Fields are stored in no particular order with index values of 0
  through N-1, where N is the value returned by H5Tget_nmembers() .

  -------------------------------------------------------------------------
  Function:    H5Tget_member_index

  Purpose:     Returns the index of a member in a compound or enumeration
  datatype by given name.Members are stored in no particular
  order with numbers 0 through N-1 where N is the value
  returned by H5Tget_nmembers().

  since: 1.4.0

  </details>

  **C implementation:** [H5Tfields.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-199)

  Source: [H5Tfields.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-185) · [H5Tpublic.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2436) · [LMX adapter: document.lm2:48396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-48396)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bf51447be4ce741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56879)

  H5Tget_member_name() retrieves the name of a field of a compound datatype or an element of an enumeration datatype.

  **Result:** Returns a valid pointer to a string allocated with malloc() if
  successful; otherwise returns NULL.

  Success:	Ptr to a string allocated with malloc().  The
  caller is responsible for freeing the string.

  Failure:	NULL

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56879):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_name(input_type_id input_membno)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The index of the target field or element is specified in \p
  member_no. Compound datatype fields and enumeration datatype
  elements are stored in no particular order with index values of
  0 through N-1, where N is the value returned by H5Tget_nmembers().

  The HDF5 library allocates a buffer to receive the name of
  the field. The caller must subsequently free the buffer with
  H5free_memory().

  -------------------------------------------------------------------------
  Function:	H5Tget_member_name

  Purpose:	Returns the name of a member of a compound or enumeration
  datatype. Members are stored in no particular order with
  numbers 0 through N-1 where N is the value returned by
  H5Tget_nmembers().

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfields.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-110)

  Source: [H5Tfields.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-94) · [H5Tpublic.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2409) · [LMX adapter: document.lm2:56867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56867)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7935e1bc00c68861).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56895)

  H5Tget_member_offset() retrieves the byte offset of the beginning of a field within a compound datatype with respect to the beginning of the compound datatype datum.

  **Result:** Returns the byte offset of the field if successful; otherwise
  returns 0 (zero).

  Success:	Byte offset.

  Failure:	Zero. Zero is a valid offset, but this
  function will fail only if a call to
  H5Tget_member_dims() fails with the same
  arguments.

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56895):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_offset(input_type_id input_membno)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that zero is a valid offset and that this function will fail
  only if a call to H5Tget_member_class() fails with the same arguments.

  1.6.4 `member_no` parameter type changed to unsigned.

  -------------------------------------------------------------------------
  Function:	H5Tget_member_offset

  Purpose:	Returns the byte offset of the beginning of a member with
  respect to the beginning of the compound datatype datum.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tcompound.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-84)

  Source: [H5Tcompound.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-68) · [H5Tpublic.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2458) · [LMX adapter: document.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56883)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bda2dd8fda275ad5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56847)

  H5Tget_member_type() returns the datatype of the specified member. The caller should invoke H5Tclose() to release resources associated with the type.

  **Result:** Returns the identifier of a copy of the datatype of the field if
  successful; otherwise returns a negative value.

  Success:	An OID of a copy of the member datatype;
  modifying the returned datatype does not
  modify the member type.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56847):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_type(input_type_id input_membno)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1.6.4 `membno` parameter type changed to unsigned.

  -------------------------------------------------------------------------
  Function:	H5Tget_member_type

  Purpose:	Returns the datatype of the specified member.	The caller
  should invoke H5Tclose() to release resources associated with
  the type.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tcompound.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-181)

  Source: [H5Tcompound.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=en#line-165) · [H5Tpublic.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2503) · [LMX adapter: document.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-56834)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b53131081b34ca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L57071)

  H5Tget_member_value() returns the value of the enumeration datatype member `member_no.`

  **Result:** \herr_t

  **Call shape [`H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L57071):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_value(input_type_id input_membno input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The member value is returned in a user-supplied buffer pointed to
  by `value.` Values returned in `value` will be of the enumerated
  type's base type, that is, the datatype used by H5Tenum_create()
  when the enumerated type was created.

  The value buffer must be at least large enough to hold a value
  of that base type. If the size is unknown, you can determine it
  with H5Tget_size().

  since: 1.0.0

  </details>

  **C implementation:** [H5Tenum.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=en#line-218)

  Source: [H5Tpublic.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2524) · [LMX adapter: document.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57060) · [H5Tpublic.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2550) · [LMX adapter: document.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-57060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9075d49807c4f6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L47516)

  H5Tget_native_type() returns the equivalent native datatype identifier for the datatype specified by `type_id.`

  **Result:** \hid_t{native datatype}

  Success:        Returns the native data type if successful.

  Failure:        negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L47516):**

  ```lm2
  document\hdf5\hdf5\H5Tget_native_type(input_type_id input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Tget_native_type() is designed primarily to facilitate the use of
  the H5Dread() function, for which users otherwise must undertake a
  multi-step process to determine the native datatype of a dataset
  prior to reading it into memory. This function can be used for
  the following purposes:

  To determine the native datatype of an atomic datatype
  To determine the base datatype of an array, enumerated, or
  variable-length datatype
  To determine the native atomic datatypes of the individual
  components of a compound datatype

  For example, if `type_id` is a compound datatype, the returned
  datatype identifier will be for a similar compound datatype with
  each element converted to the corresponding native datatype;
  nested compound datatypes will be unwound. If `type_id` is an
  array, the returned datatype identifier will be for the native
  datatype of a single array element.

  H5Tget_native_type() selects the first matching native datatype
  from the following list:

  #H5T_NATIVE_CHAR
  #H5T_NATIVE_SHORT
  #H5T_NATIVE_INT
  #H5T_NATIVE_LONG
  #H5T_NATIVE_LLONG

  #H5T_NATIVE_UCHAR
  #H5T_NATIVE_USHORT
  #H5T_NATIVE_UINT
  #H5T_NATIVE_ULONG
  #H5T_NATIVE_ULLONG

  #H5T_NATIVE_FLOAT16 (if available)
  #H5T_NATIVE_FLOAT
  #H5T_NATIVE_DOUBLE
  #H5T_NATIVE_LDOUBLE

  #H5T_NATIVE_FLOAT_COMPLEX (if available)
  #H5T_NATIVE_DOUBLE_COMPLEX (if available)
  #H5T_NATIVE_LDOUBLE_COMPLEX (if available)

  #H5T_NATIVE_B8
  #H5T_NATIVE_B16
  #H5T_NATIVE_B32
  #H5T_NATIVE_B64

  The direction parameter indicates the order in which the library
  searches for a native datatype match. Valid values for direction
  are as follows:
  this H5T_direction_t_snip

  H5Tget_native_type() is designed primarily for use with integer,
  floating point, and bitfield datatypes. String, time, opaque, and
  reference datatypes are returned as a copy of dtype_id. See above
  for compound, array, enumerated, and variable-length datatypes.

  The identifier returned by H5Tget_native_type() should eventually
  be closed by calling H5Tclose() to release resources.

  -------------------------------------------------------------------------
  Function:    H5Tget_native_type

  Purpose:     High-level API to return the native type of a datatype.
  The native type is chosen by matching the size and class of
  queried datatype from the following native primitive
  datatypes:
  H5T_NATIVE_CHAR         H5T_NATIVE_UCHAR
  H5T_NATIVE_SHORT        H5T_NATIVE_USHORT
  H5T_NATIVE_INT          H5T_NATIVE_UINT
  H5T_NATIVE_LONG         H5T_NATIVE_ULONG
  H5T_NATIVE_LLONG        H5T_NATIVE_ULLONG

  H5T_NATIVE_FLOAT16 (if available)
  H5T_NATIVE_FLOAT
  H5T_NATIVE_DOUBLE
  H5T_NATIVE_LDOUBLE

  H5T_NATIVE_FLOAT_COMPLEX (if available)
  H5T_NATIVE_DOUBLE_COMPLEX (if available)
  H5T_NATIVE_LDOUBLE_COMPLEX (if available)

  Compound, array, enum, and VL types all choose among these
  types for their members.  Time, Bitfield, Opaque, Reference
  types are only copy out.

  note: Please note that a datatype is actually an object
  identifier or handle returned from opening the datatype. It
  is not persistent, and its value can be different from one HDF5
  session to the next.

  note: H5Tequal() can be used to compare datatypes.

  note: HDF5 High Level APIs that may also be of interest are: H5LTdtype_to_text()
  creates a text description of a datatype. H5LTtext_to_dtype() creates an
  HDF5 datatype given a text description.

  since: 1.6.0

  </details>

  **C implementation:** [H5Tnative.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tnative.c&lang=en#line-71)

  Source: [H5Tnative.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tnative.c&lang=en#line-38) · [H5Tpublic.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2592) · [LMX adapter: document.lm2:47506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-47506)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b01036661505c623).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L44250)

  ------------------------------------------------------------------------- Function: H5Tget_nmembers

  **Result:** Success:	Number of members defined in the datatype.

  Failure:	Negative

  Errors:

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L44250):**

  ```lm2
  document\hdf5\hdf5\H5Tget_nmembers(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Determines how many members TYPE_ID has.  The type must be
  either a compound datatype or an enumeration datatype.

  </details>

  **C implementation:** [H5Tfields.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-41)

  Source: [H5Tfields.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=en#line-26) · [H5Tpublic.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2392) · [LMX adapter: document.lm2:44234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b1176765c8b6a925).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L44114)

  ------------------------------------------------------------------------- Function: H5Tget_norm

  **Result:** Success:	Normalization ID

  Failure:	H5T_NORM_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L44114):**

  ```lm2
  document\hdf5\hdf5\H5Tget_norm(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Returns the mantisssa normalization of a floating-point data
  type.

  </details>

  **C implementation:** [H5Tfloat.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-214)

  Source: [H5Tfloat.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=en#line-201) · [H5Tpublic.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2351) · [LMX adapter: document.lm2:44106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44106)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5e85b3995bb4d8af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L44258)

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

  **Call shape [`H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L44258):**

  ```lm2
  document\hdf5\hdf5\H5Tget_offset(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Retrieves the bit offset of the first significant bit.	The
  significant bits of an atomic datum can be offset from the
  beginning of the memory for that datum by an amount of
  padding. The `offset' property specifies the number of bits
  of padding that appear to the "right of" the value.  That is,
  if we have a 32-bit datum with 16-bits of precision having
  the value 0x1122 then it will be laid out in memory as (from
  small byte address toward larger byte addresses):

  Big	     Big       Little	Little
  Endian   Endian    Endian	Endian
  offset=0 offset=16 offset=0 offset=16

  0:  [ pad]   [0x11]    [0x22]	[ pad]
  1:  [ pad]   [0x22]    [0x11]	[ pad]
  2:  [0x11]   [ pad]    [ pad]	[0x22]
  3:  [0x22]   [ pad]    [ pad]	[0x11]

  </details>

  **C implementation:** [H5Toffset.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=en#line-55)

  Source: [H5Toffset.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=en#line-28) · [H5Tpublic.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2228) · [LMX adapter: document.lm2:44234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1440fa20857b55e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L44130)

  this H5T_order_t_snip Members of a compound datatype need not have the same byte order. If members of a compound datatype have more than one of little endian, big endian, or VAX byte order, H5Tget_order() will return #H5T_ORDER_MIXED for the compound datatype. A byte order of #H5T_ORDER_NONE will, however, be ignored; for example, if one or more members of a compound datatype have byte order #H5T_ORDER_NONE but all other members have byte order #H5T_ORDER_LE, H5Tget_order() will return #H5T_ORDER_LE for the compound datatype.

  **Result:** Success:	A byte order constant.  If the type is compound
  and its members have mixed orders, this function
  returns H5T_ORDER_MIXED.
  Failure:	H5T_ORDER_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L44130):**

  ```lm2
  document\hdf5\hdf5\H5Tget_order(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tget_order

  Purpose:	Returns the byte order of a datatype.

  since: 1.0.0

  </details>

  **C implementation:** [H5Torder.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=en#line-78)

  Source: [H5Torder.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=en#line-65) · [H5Tpublic.h:2182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2182) · [LMX adapter: document.lm2:44118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_13854c1dd2f42d39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53933)

  H5Tget_pad() retrieves the padding type of the least and most-significant bit padding. Valid padding types are: this H5T_pad_t_snip

  **Result:** \herr_t

  **Call shape [`H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53933):**

  ```lm2
  document\hdf5\hdf5\H5Tget_pad(input_type_id input_lsb input_msb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 1.0.0

  </details>

  **C implementation:** [H5Tpad.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=en#line-37)

  Source: [H5Tpublic.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2257) · [LMX adapter: document.lm2:53922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53922) · [H5Tpublic.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2275) · [LMX adapter: document.lm2:53922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-53922)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53a9abaa45f079b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L44277)

  ------------------------------------------------------------------------- Function: H5Tget_precision

  **Result:** Success:	Number of significant bits

  Failure:	0 (all atomic types have at least one
  significant bit)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L44277):**

  ```lm2
  document\hdf5\hdf5\H5Tget_precision(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	Gets the precision of a datatype.  The precision is
  the number of significant bits which, unless padding is
  present, is 8 times larger than the value returned by
  H5Tget_size().

  </details>

  **C implementation:** [H5Tprecis.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=en#line-44)

  Source: [H5Tprecis.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=en#line-28) · [H5Tpublic.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2208) · [LMX adapter: document.lm2:44262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44262)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9f6b71d4198459e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L44154)

  this H5T_sign_t_snip

  **Result:** Success:    The sign type.
  Failure:    H5T_SGN_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L44154):**

  ```lm2
  document\hdf5\hdf5\H5Tget_sign(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Tget_sign

  Purpose:     Retrieves the sign type for an integer type.

  since: 1.0.0

  </details>

  **C implementation:** [H5Tfixed.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=en#line-36)

  Source: [H5Tfixed.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=en#line-25) · [H5Tpublic.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2276) · [LMX adapter: document.lm2:44146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f3f9ed39c2c1cdee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L44289)

  For atomic datatypes, array datatypes, compound datatypes, and other datatypes of a constant size, the returned value is the size of the actual datatype in bytes.

  **Result:** Success:    Size of the datatype in bytes.     The size of
  datatype is the size of an instance of that
  datatype.

  Failure:    0 (valid datatypes are never zero size)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L44289):**

  ```lm2
  document\hdf5\hdf5\H5Tget_size(input_type_id)
  ```

  <a id="worked-capi_95c876bbc59e84bd"></a>
  **LMX example · `H5Tget_size`**

  Compare the result of `H5Tget_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\hdf5\hdf5\H5Tget_size(type_id)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  For atomic datatypes, array datatypes, compound datatypes, and other datatypes of a constant size, the returned value is the size of the actual datatype in bytes. For variable-length string datatypes the returned value is the size of the pointer to the actual string, or `sizeof`(\c char `*`). This function does not return the size of actual variable-length string data. For variable-length sequence datatypes (see H5Tvlen_create()), the returned value is the size of the `hvl_t` struct, or \c sizeof(`hvl_t`). The `hvl_t` struct contains a pointer to the actual data and a size value. This function does not return the size of actual variable-length sequence data.

  -------------------------------------------------------------------------
  Function:  H5Tget_size

  Purpose:   Determines the total size of a datatype in bytes.

  see: H5Tset_size()

  since: 1.0.0

  </details>

  **C implementation:** [H5T.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3052)

  Source: [H5T.c:3038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3038) · [H5Tpublic.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2153) · [LMX adapter: document.lm2:44262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44262)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_95c876bbc59e84bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L44166)

  ------------------------------------------------------------------------- Function: H5Tget_strpad

  **Result:** Success:	The character set of a string type.

  Failure:	H5T_STR_ERROR (Negative)

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L44166):**

  ```lm2
  document\hdf5\hdf5\H5Tget_strpad(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:	The method used to store character strings differs with the
  programming language: C usually null terminates strings while
  Fortran left-justifies and space-pads strings.	This property
  defines the storage mechanism for the string.

  </details>

  **C implementation:** [H5Tstrpad.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=en#line-40)

  Source: [H5Tstrpad.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=en#line-25) · [H5Tpublic.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2371) · [LMX adapter: document.lm2:44158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20bba8a22f95efda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L44042)

  type_id is derived. In the case of an enumeration type, the return value is an integer type.

  **Result:** Success:    Type ID for base datatype.

  Failure:    negative

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L44042):**

  ```lm2
  document\hdf5\hdf5\H5Tget_super(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The datatype identifier returned by this function must be released
  with H5Tclose()  when the identifier is no longer needed so that
  resource leaks will not develop.

  -------------------------------------------------------------------------
  Function:  H5Tget_super

  Purpose:   Returns the type from which TYPE is derived. In the case of
  an enumeration type the return value is an integer type.

  since: 1.2.0

  </details>

  **C implementation:** [H5T.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3136)

  Source: [H5T.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3123) · [H5Tpublic.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2081) · [LMX adapter: document.lm2:44034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8acd4fee6ada67e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L44301)

  type.

  **Result:** A pointer to an allocated string. The caller should free
  the string. NULL is returned for errors.

  -------------------------------------------------------------------------

  **Call shape [`H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L44301):**

  ```lm2
  document\hdf5\hdf5\H5Tget_tag(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:	H5Tget_tag

  Purpose:	Get the tag associated with an opaque datatype.

  attention: The tag is returned via a pointer to an allocated string, which
  the caller must free.

  since: 1.2.0

  </details>

  **C implementation:** [H5Topaque.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=en#line-76)

  Source: [H5Topaque.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=en#line-65) · [H5Tpublic.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2059) · [LMX adapter: document.lm2:44293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44293)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca27e6028bfa70e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L44230)

  a positive value if the specified datatype is a variable-length string 0 if the specified datatype is not a variable-length string a negative value when the function fails

  **Result:** true (1) or false (0) on success/Negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L44230):**

  ```lm2
  document\hdf5\hdf5\H5Tis_variable_str(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  H5Tis_variable_str() determines whether the datatype identified
  by `dtype_id` is a variable-length string.

  This function can be used to distinguish between fixed and
  variable-length string datatypes.

  -------------------------------------------------------------------------
  Function:  H5Tis_variable_str

  Purpose:   Check whether a datatype is a variable-length string

  since: 1.6.0

  </details>

  **C implementation:** [H5T.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3002)

  Source: [H5T.c:2992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-2992) · [H5Tpublic.h:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-2569) · [LMX adapter: document.lm2:44214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be2e41bb736999dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L52020)

  H5Treclaim() reclaims memory buffers created to store VL datatypes. It only frees the variable length data in the selection defined in the dataspace specified by `space_id.` The dataset transfer property list `plist_id` is required to find the correct allocation and/or free methods for the variable-length data in the buffer.

  **Result:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L52020):**

  ```lm2
  document\hdf5\hdf5\H5Treclaim(input_type_id input_space_id input_plist_id input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function:    H5Treclaim

  Purpose: Frees the buffers allocated for storing variable-length data
  in memory.  Only frees the VL data in the selection defined in the
  dataspace.  The dataset transfer property list is required to find the
  correct allocation/free methods for the VL data in the buffer.

  since: 1.12.0

  </details>

  **C implementation:** [H5T.c:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3765)

  Source: [H5T.c:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=en#line-3752) · [H5Tpublic.h:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-3079) · [LMX adapter: document.lm2:52006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-52006)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3945f9c857017e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L44210)

  ------------------------------------------------------------------------- Function: H5Trefresh

  **Result:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Call shape [`H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L44210):**

  ```lm2
  document\hdf5\hdf5\H5Trefresh(input_type_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Purpose:     Refreshes all buffers associated with a named datatype.

  </details>

  **C implementation:** [H5Tcommit.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-861)

  Source: [H5Tcommit.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=en#line-851) · [H5Tpublic.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=en#line-1728) · [LMX adapter: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-44170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_540f73d2656ec759).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data type](https://en.wikipedia.org/wiki/Data_type) · [Wikipedia: Hierarchical Data Format](https://en.wikipedia.org/wiki/Hierarchical_Data_Format) · [Repository: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
