# Types and compound values

Types and compound values — the netCDF library.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-types"></a>
## Types and compound values

User-defined types describe compounds, enums, opaque data and variable-length values. Define a type before variables that use it; queries expose its size and structure.

### Compound types and fields

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypeid`, `typeidp` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `fieldid`, `sizep`, `nfieldsp`, `field_typeid`, `field_typeidp`, `offset`, `offsetp`, `dim_sizes` | Compound size, member index/type, byte offset and array-member shape. Def/insert receives this description; inq returns it through the corresponding result locations. |

- [`document.netcdf\NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77063)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77063):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_compound(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-207)

  Source: [dnotnc4.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-195) · [netcdf_dispatch.h.in:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-198) · [LMX adapter: document.lm2:77050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77050)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0529f17f8dc8680).

  <a id="reading-method-capi_c0529f17f8dc8680"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76142)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76142):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_compound_field(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8)
  ```

  **C implementation:** [dnotnc4.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-269)

  Source: [dnotnc4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-253) · [netcdf_dispatch.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-203) · [LMX adapter: document.lm2:76120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3ec35f1c12418fed).

  <a id="reading-method-capi_3ec35f1c12418fed"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75837)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75837):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_compound_fieldindex(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-288)

  Source: [dnotnc4.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-276) · [netcdf_dispatch.h.in:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-205) · [LMX adapter: document.lm2:75824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75824)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ea5393407a92a016).

  <a id="reading-method-capi_ea5393407a92a016"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75966)

  **Call shape [`NC_NOTNC4_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75966):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_insert_array_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [dnotnc4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-246)

  Source: [netcdf_dispatch.h.in:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-200) · [LMX adapter: document.lm2:75942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75942) · [dnotnc4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_09aedf363e5a516b).

  <a id="reading-method-capi_09aedf363e5a516b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75915)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75915):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_insert_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-225)

  Source: [dnotnc4.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-212) · [netcdf_dispatch.h.in:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-199) · [LMX adapter: document.lm2:75899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75899)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f5fa5bd082cc381).

  <a id="reading-method-capi_1f5fa5bd082cc381"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77096)

  Create a compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_ESTRICTNC3 Attempting a netCDF-4 operation on a netCDF-3 file.
  ::NC_ENOTNC4 This file was created with the strict netcdf-3 flag, therefore netcdf-4 operations are not allowed. (see nc_open).
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Upstream example:**

  ```c
  struct s1
  {
  int i1;
  int i2;
  };
  struct s1 data[DIM_LEN], data_in[DIM_LEN];

  if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
  if (nc_def_compound(ncid, sizeof(struct s1), SVC_REC, &typeid)) ERR;
  if (nc_insert_compound(ncid, typeid, BATTLES_WITH_KLINGONS,
  HOFFSET(struct s1, i1), NC_INT)) ERR;
  if (nc_insert_compound(ncid, typeid, DATES_WITH_ALIENS,
  HOFFSET(struct s1, i2), NC_INT)) ERR;
  if (nc_def_dim(ncid, STARDATE, DIM_LEN, &dimid)) ERR;
  if (nc_def_var(ncid, SERVICE_RECORD, typeid, 1, dimids, &varid)) ERR;
  if (nc_put_var(ncid, varid, data)) ERR;
  if (nc_close(ncid)) ERR;
  ```

  **Call shape [`nc_def_compound`](../../docs/core_catalog/bindings/document.lm2#L77096):**

  ```lm2
  document.netcdf\netcdf\nc_def_compound(input_ncid input_size input_name input_typeidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_def_compound_example Example

  </details>

  **C implementation:** [dcompound.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-63)

  Source: [dcompound.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-14) · [netcdf.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-730) · [LMX adapter: document.lm2:77078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77078)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fb1b34b00856f485).

  <a id="reading-method-capi_fb1b34b00856f485"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L76525)

  Get the name, size, and number of fields in a compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound`](../../docs/core_catalog/bindings/document.lm2#L76525):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound(input_ncid input_xtype input_name input_sizep input_nfieldsp)
  ```

  **C implementation:** [dcompound.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-175)

  Source: [dcompound.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-151) · [netcdf.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-753) · [LMX adapter: document.lm2:76510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_02bd18884575dc28).

  <a id="reading-method-capi_02bd18884575dc28"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76167)

  Given the xtype and the fieldid, get all info about it.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_field`](../../docs/core_catalog/bindings/document.lm2#L76167):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_field(input_ncid input_xtype input_fieldid input_name input_offsetp input_field_typeidp input_ndimsp input_dim_sizesp)
  ```

  **C implementation:** [dcompound.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-287)

  Source: [dcompound.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-254) · [netcdf.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-770) · [LMX adapter: document.lm2:76146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2c0a321b6a32f2cb).

  <a id="reading-method-capi_2c0a321b6a32f2cb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L76187)

  Given the xtype and the fieldid, get the sizes of dimensions for that field. User must have allocated storage for the dim_sizes.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_fielddim_sizes`](../../docs/core_catalog/bindings/document.lm2#L76187):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fielddim_sizes(input_ncid input_xtype input_fieldid input_dim_sizes)
  ```

  **C implementation:** [dcompound.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-443)

  Source: [dcompound.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-422) · [netcdf.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-802) · [LMX adapter: document.lm2:76172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dbb5c725bbf61d55).

  <a id="reading-method-capi_dbb5c725bbf61d55"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75855)

  Given the xtype and the name, get the fieldid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_fieldindex`](../../docs/core_catalog/bindings/document.lm2#L75855):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldindex(input_ncid input_xtype input_name input_fieldidp)
  ```

  **C implementation:** [dcompound.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-475)

  Source: [dcompound.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-454) · [netcdf.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-781) · [LMX adapter: document.lm2:75841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1932aab50827f7b0).

  <a id="reading-method-capi_1932aab50827f7b0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L76075)

  Given the typeid and the fieldid, get the name.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_fieldname`](../../docs/core_catalog/bindings/document.lm2#L76075):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldname(input_ncid input_xtype input_fieldid input_name)
  ```

  **C implementation:** [dcompound.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-321)

  Source: [dcompound.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-300) · [netcdf.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-776) · [LMX adapter: document.lm2:76061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76061)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_284a4a419836baf3).

  <a id="reading-method-capi_284a4a419836baf3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L76205)

  Given the xtype and the fieldid, get the number of dimensions for that field (scalars are 0).

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_fieldndims`](../../docs/core_catalog/bindings/document.lm2#L76205):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldndims(input_ncid input_xtype input_fieldid input_ndimsp)
  ```

  **C implementation:** [dcompound.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-413)

  Source: [dcompound.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-392) · [netcdf.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-796) · [LMX adapter: document.lm2:76191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5dd4fa198932f6e2).

  <a id="reading-method-capi_5dd4fa198932f6e2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L76243)

  Given the xtype and fieldid, get the offset.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_fieldoffset`](../../docs/core_catalog/bindings/document.lm2#L76243):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldoffset(input_ncid input_xtype input_fieldid input_offsetp)
  ```

  **C implementation:** [dcompound.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-353)

  Source: [dcompound.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-332) · [netcdf.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-786) · [LMX adapter: document.lm2:76229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76229)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_84f872b9aab055e9).

  <a id="reading-method-capi_84f872b9aab055e9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L76224)

  Given the xtype and the fieldid, get the type of that field.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_fieldtype`](../../docs/core_catalog/bindings/document.lm2#L76224):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_fieldtype(input_ncid input_xtype input_fieldid input_field_typeidp)
  ```

  **C implementation:** [dcompound.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-383)

  Source: [dcompound.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-362) · [netcdf.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-791) · [LMX adapter: document.lm2:76210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_93b2711016c43f97).

  <a id="reading-method-capi_93b2711016c43f97"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L76344)

  Get the name of a compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_name`](../../docs/core_catalog/bindings/document.lm2#L76344):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_name(input_ncid input_xtype input_name)
  ```

  **C implementation:** [dcompound.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-203)

  Source: [dcompound.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-185) · [netcdf.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-758) · [LMX adapter: document.lm2:76332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76332)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d039cb798dfd153).

  <a id="reading-method-capi_8d039cb798dfd153"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L76542)

  Get the number of fields in this compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_nfields`](../../docs/core_catalog/bindings/document.lm2#L76542):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_nfields(input_ncid input_xtype input_nfieldsp)
  ```

  **C implementation:** [dcompound.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-249)

  Source: [dcompound.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-231) · [netcdf.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-766) · [LMX adapter: document.lm2:76530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_450c277f1ebd0c3f).

  <a id="reading-method-capi_450c277f1ebd0c3f"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L76558)

  Get the size of a compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_compound_size`](../../docs/core_catalog/bindings/document.lm2#L76558):**

  ```lm2
  document.netcdf\netcdf\nc_inq_compound_size(input_ncid input_xtype input_sizep)
  ```

  <a id="worked-capi_0ca9c5eb5fd63b37"></a>
  **LMX example · `nc_inq_compound_size`**

  Check whether `nc_inq_compound_size` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_inq_compound_size(ncid xtype sizep)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dcompound.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-226)

  Source: [dcompound.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-208) · [netcdf.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-762) · [LMX adapter: document.lm2:76546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76546)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0ca9c5eb5fd63b37).

  <a id="reading-method-capi_0ca9c5eb5fd63b37"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75993)

  Insert a named array into a compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_ESTRICTNC3 Attempting a netCDF-4 operation on a netCDF-3 file.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Call shape [`nc_insert_array_compound`](../../docs/core_catalog/bindings/document.lm2#L75993):**

  ```lm2
  document.netcdf\netcdf\nc_insert_array_compound(input_ncid input_xtype input_name input_offset input_field_typeid input_ndims input_dim_sizes)
  ```

  **C implementation:** [dcompound.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-141)

  Source: [dcompound.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-109) · [netcdf.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-739) · [LMX adapter: document.lm2:75970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75970)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ddb5678aa282b3be).

  <a id="reading-method-capi_ddb5678aa282b3be"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75937)

  Insert a named field into a compound type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Call shape [`nc_insert_compound`](../../docs/core_catalog/bindings/document.lm2#L75937):**

  ```lm2
  document.netcdf\netcdf\nc_insert_compound(input_ncid input_xtype input_name input_offset input_field_typeid)
  ```

  **C implementation:** [dcompound.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-99)

  Source: [dcompound.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcompound.c&lang=en#line-72) · [netcdf.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-734) · [LMX adapter: document.lm2:75919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75919)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b55ba291b249d9c0).

  <a id="reading-method-capi_b55ba291b249d9c0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L77577)

  **Call shape [`ncaux_abort_compound`](../../docs/core_catalog/bindings/document.lm2#L77577):**

  ```lm2
  document.netcdf\netcdf\ncaux_abort_compound(input_tag)
  ```

  **C implementation:** [daux.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-104)

  Source: [netcdf_aux.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-95) · [LMX adapter: document.lm2:77572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77572)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f018a55c4a7a61b).

  <a id="reading-method-capi_3f018a55c4a7a61b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L70655)

  This code is a variant of the H5detect.c code from HDF5. Author: D. Heimbigner 10/7/2008

  **Call shape [`ncaux_begin_compound`](../../docs/core_catalog/bindings/document.lm2#L70655):**

  ```lm2
  document.netcdf\netcdf\ncaux_begin_compound(input_ncid input_name input_alignmode input_tag)
  ```

  **C implementation:** [daux.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-72)

  Source: [daux.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-66) · [netcdf_aux.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-93) · [LMX adapter: document.lm2:70643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70643)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f1f0a9d2b089e33).

  <a id="reading-method-capi_6f1f0a9d2b089e33"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L77341)

  **Call shape [`ncaux_end_compound`](../../docs/core_catalog/bindings/document.lm2#L77341):**

  ```lm2
  document.netcdf\netcdf\ncaux_end_compound(input_tag input_xtypeid)
  ```

  **C implementation:** [daux.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-166)

  Source: [netcdf_aux.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-94) · [LMX adapter: document.lm2:77334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77334)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eb68850278fc5773).

  <a id="reading-method-capi_eb68850278fc5773"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Enumerations

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `value`, `base_typeid`, `base_nc_typep`, `base_sizep`, `num_membersp`, `identifier`, `idx` | An enum’s base integer type, member name/value or index. Queries separately return base-type size and member count. |

- [`document.netcdf\NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75873)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75873):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_enum(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-343)

  Source: [dnotnc4.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-331) · [netcdf_dispatch.h.in:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-209) · [LMX adapter: document.lm2:75860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75860)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e38cdd833fbfd494).

  <a id="reading-method-capi_e38cdd833fbfd494"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76261)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76261):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_enum_ident(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-362)

  Source: [dnotnc4.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-350) · [netcdf_dispatch.h.in:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-212) · [LMX adapter: document.lm2:76248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_297595b3a5ff39cf).

  <a id="reading-method-capi_297595b3a5ff39cf"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76095)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76095):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_enum_member(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-380)

  Source: [dnotnc4.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-367) · [netcdf_dispatch.h.in:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-211) · [LMX adapter: document.lm2:76080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76080)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b856df72b2e345ec).

  <a id="reading-method-capi_b856df72b2e345ec"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75798)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75798):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_insert_enum(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-398)

  Source: [dnotnc4.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-386) · [netcdf_dispatch.h.in:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-210) · [LMX adapter: document.lm2:75785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75785)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_904759afdb0b14f5).

  <a id="reading-method-capi_904759afdb0b14f5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75894)

  Create an enum type. Provide a base type and a name. At the moment only ints are accepted as base types.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Call shape [`nc_def_enum`](../../docs/core_catalog/bindings/document.lm2#L75894):**

  ```lm2
  document.netcdf\netcdf\nc_def_enum(input_ncid input_base_typeid input_name input_typeidp)
  ```

  **C implementation:** [denum.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-43)

  Source: [denum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-13) · [netcdf.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-854) · [LMX adapter: document.lm2:75877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75877)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7fb5e3d705f4c8e8).

  <a id="reading-method-capi_7fb5e3d705f4c8e8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L76367)

  Get information about an enum type: its name, base type and the number of members defined.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_enum`](../../docs/core_catalog/bindings/document.lm2#L76367):**

  ```lm2
  document.netcdf\netcdf\nc_inq_enum(input_ncid input_xtype input_name input_base_nc_typep input_base_sizep input_num_membersp)
  ```

  **C implementation:** [denum.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-107)

  Source: [denum.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-81) · [netcdf.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-866) · [LMX adapter: document.lm2:76349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a7eb2eaed65a7fdd).

  <a id="reading-method-capi_a7eb2eaed65a7fdd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76279)

  If value is zero and there is no matching ident, then return _UNDEFINED

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_enum_ident`](../../docs/core_catalog/bindings/document.lm2#L76279):**

  ```lm2
  document.netcdf\netcdf\nc_inq_enum_ident(input_ncid input_xtype input_value input_identifier)
  ```

  **C implementation:** [denum.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-164)

  Source: [denum.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-149) · [netcdf.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-880) · [LMX adapter: document.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cfa299fabc452bd3).

  <a id="reading-method-capi_cfa299fabc452bd3"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76115)

  Get information about an enum member: a name and value. Name size will be <= NC_MAX_NAME.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_enum_member`](../../docs/core_catalog/bindings/document.lm2#L76115):**

  ```lm2
  document.netcdf\netcdf\nc_inq_enum_member(input_ncid input_xtype input_idx input_name input_value)
  ```

  **C implementation:** [denum.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-140)

  Source: [denum.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-118) · [netcdf.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-872) · [LMX adapter: document.lm2:76099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_49a95f21947059f5).

  <a id="reading-method-capi_49a95f21947059f5"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75819)

  Insert a named value into an enum type. The value must fit within the size of the enum type, the name size must be <= NC_MAX_NAME.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Call shape [`nc_insert_enum`](../../docs/core_catalog/bindings/document.lm2#L75819):**

  ```lm2
  document.netcdf\netcdf\nc_insert_enum(input_ncid input_xtype input_name input_value)
  ```

  <a id="worked-capi_a4d3e31cc08e79af"></a>
  **LMX example · `nc_insert_enum`**

  Check whether `nc_insert_enum` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_insert_enum(ncid xtype name givenValue)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [denum.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-71)

  Source: [denum.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdenum.c&lang=en#line-51) · [netcdf.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-860) · [LMX adapter: document.lm2:75802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a4d3e31cc08e79af).

  <a id="reading-method-capi_a4d3e31cc08e79af"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Variable-length and opaque values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypep`, `base_typeid`, `base_nc_typep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `sizep`, `vl`, `vlens`, `nelems`, `datum_sizep` | An opaque datatype size or variable-length values. Vl/vlens supplies one value or an array; nelems is the array’s element count. |

- [`document.netcdf\NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77074)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77074):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_opaque(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-307)

  Source: [dnotnc4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-295) · [netcdf_dispatch.h.in:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-213) · [LMX adapter: document.lm2:77050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77050)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbdfc65f3d5e527c).

  <a id="reading-method-capi_cbdfc65f3d5e527c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70751)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70751):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_def_vlen(input_arg1 input_arg2 input_base_typeid input_arg4)
  ```

  **C implementation:** [dnotnc4.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-325)

  Source: [dnotnc4.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-313) · [netcdf_dispatch.h.in:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-206) · [LMX adapter: document.lm2:70738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_52277822afabf028).

  <a id="reading-method-capi_52277822afabf028"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77116)

  Create an opaque type. Provide a size and a name.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Call shape [`nc_def_opaque`](../../docs/core_catalog/bindings/document.lm2#L77116):**

  ```lm2
  document.netcdf\netcdf\nc_def_opaque(input_ncid input_size input_name input_xtypep)
  ```

  **C implementation:** [dopaque.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=en#line-33)

  Source: [dopaque.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=en#line-13) · [netcdf.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-888) · [LMX adapter: document.lm2:77100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_69e2a39e28bf605e).

  <a id="reading-method-capi_69e2a39e28bf605e"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70772)

  Create a variable length type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_ENAMEINUSE That name is in use.
  ::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
  ::NC_EBADNAME Name contains illegal characters.
  ::NC_EPERM Attempt to write to a read-only file.
  ::NC_ENOTINDEFINE Not in define mode.

  **Call shape [`nc_def_vlen`](../../docs/core_catalog/bindings/document.lm2#L70772):**

  ```lm2
  document.netcdf\netcdf\nc_def_vlen(input_ncid input_name input_base_typeid input_xtypep)
  ```

  **C implementation:** [dvlen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-92)

  Source: [dvlen.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-66) · [netcdf.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-820) · [LMX adapter: document.lm2:70755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70755)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ed142449a1d2aa02).

  <a id="reading-method-capi_ed142449a1d2aa02"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L77682)

  This function is a special case of "nc_free_vlens" where nelem == 1

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_free_vlen`](../../docs/core_catalog/bindings/document.lm2#L77682):**

  ```lm2
  document.netcdf\netcdf\nc_free_vlen(input_vl)
  ```

  <a id="worked-capi_74a7071b00924fa1"></a>
  **LMX example · `nc_free_vlen`**

  Check whether `nc_free_vlen` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_free_vlen(vl), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvlen.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-60)

  Source: [dvlen.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-51) · [netcdf.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1858) · [LMX adapter: document.lm2:77675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77675)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_74a7071b00924fa1).

  <a id="reading-method-capi_74a7071b00924fa1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L77454)

  When you read an array of VLEN typed instances, the library will allocate the storage space for the data in each VLEN in the array (but not the array itself). That VLEN data must be freed eventually, so pass the pointer to the array plus the number of elements in the array to this function when you're done with the data, and it will free the all the VLEN instances. The caller is still responsible for free'ing the array itself, if it was dynamically allocated.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_free_vlens`](../../docs/core_catalog/bindings/document.lm2#L77454):**

  ```lm2
  document.netcdf\netcdf\nc_free_vlens(input_nelems input_vlens)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  WARNING: this function only works if the basetype of the vlen type
  is fixed size. This means it is an atomic type except NC_STRING,
  or an NC_ENUM, or and NC_OPAQUE, or an NC_COMPOUND where all
  the fields of the compound type are themselves fixed size.

  </details>

  **C implementation:** [dvlen.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-39)

  Source: [dvlen.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-14) · [netcdf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1842) · [LMX adapter: document.lm2:77442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8a7bd71771cf02ac).

  <a id="reading-method-capi_8a7bd71771cf02ac"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L76411)

  Get information about an opaque type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_opaque`](../../docs/core_catalog/bindings/document.lm2#L76411):**

  ```lm2
  document.netcdf\netcdf\nc_inq_opaque(input_ncid input_xtype input_name input_sizep)
  ```

  **C implementation:** [dopaque.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=en#line-61)

  Source: [dopaque.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdopaque.c&lang=en#line-41) · [netcdf.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-892) · [LMX adapter: document.lm2:76397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76397)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_523bfb96cafe9a3d).

  <a id="reading-method-capi_523bfb96cafe9a3d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L76433)

  Find out about a vlen.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_vlen`](../../docs/core_catalog/bindings/document.lm2#L76433):**

  ```lm2
  document.netcdf\netcdf\nc_inq_vlen(input_ncid input_xtype input_name input_datum_sizep input_base_nc_typep)
  ```

  **C implementation:** [dvlen.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-120)

  Source: [dvlen.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-100) · [netcdf.h:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-824) · [LMX adapter: document.lm2:76416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76416)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5960b084bdc24380).

  <a id="reading-method-capi_5960b084bdc24380"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Copying and releasing values

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `xtype`, `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `memory`, `count`, `nelems`, `copy`, `copyp`, `data` | An array and element count for deep copying/reclamation. Copyp receives a new buffer; the datatype identifies nested strings and variable-length values. |

- [`document.netcdf\nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L76014)

  Copy vector of arbitrary type instances. This recursively walks the top-level instances to copy any nested data such as vlen or strings or such.

  **Result:** error code

  **Call shape [`nc_copy_data`](../../docs/core_catalog/bindings/document.lm2#L76014):**

  ```lm2
  document.netcdf\netcdf\nc_copy_data(input_ncid input_xtypeid input_memory input_count input_copy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assumes it is passed a pointer to count instances of xtype.
  WARNING: nc_copy_data does not copy the top-level memory, but
  assumes a block of proper size was passed in.  However
  nc_copy_data_all does allocate top-level memory copy.

  Should work for any netcdf format.

  </details>

  **C implementation:** [dinstance.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-184)

  Source: [dinstance.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-157) · [netcdf.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1883) · [LMX adapter: document.lm2:75998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75998)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_478c57de784adbac).

  <a id="reading-method-capi_478c57de784adbac"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L76033)

  **Result:** error code

  **Call shape [`nc_copy_data_all`](../../docs/core_catalog/bindings/document.lm2#L76033):**

  ```lm2
  document.netcdf\netcdf\nc_copy_data_all(input_ncid input_xtypeid input_memory input_count input_copyp)
  ```

  **C implementation:** [dinstance.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-229)

  Source: [dinstance.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-211) · [netcdf.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1897) · [LMX adapter: document.lm2:76019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76019)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_80febe0712c8e96a).

  <a id="reading-method-capi_80febe0712c8e96a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L77471)

  When you read an array of string typed instances, the library will allocate the storage space for the strings in the array (but not the array itself). The strings must be freed eventually, so pass the pointer to the array plus the number of elements in the array to this function when you're done with the data, and it will free the all the string instances. The caller is still responsible for free'ing the array itself, if it was dynamically allocated.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_free_string`](../../docs/core_catalog/bindings/document.lm2#L77471):**

  ```lm2
  document.netcdf\netcdf\nc_free_string(input_nelems input_data)
  ```

  <a id="worked-capi_955e3e5d165f1f62"></a>
  **LMX example · `nc_free_string`**

  Check whether `nc_free_string` succeeded.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_free_string(nelems data), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Free string space allocated by the library.

  When you read an array string typed data the library will allocate the storage
  space for the data. The allocated strings must be freed, so pass the
  pointer to the array plus a count of the number of elements in the array to this function,
  when you're done with the data, and it will free the allocated string memory.

  WARNING: This does not free the top-level array itself, only
  the strings to which it points.

  </details>

  **C implementation:** [dvar.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1320)

  Source: [dvar.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1302) · [netcdf.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1831) · [LMX adapter: document.lm2:77459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77459)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_955e3e5d165f1f62).

  <a id="reading-method-capi_955e3e5d165f1f62"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L76299)

  Reclaim an array of instances of an arbitrary type. This function is intended for use with e.g. nc_get_vara or the input to e.g. nc_put_vara. This function recursively walks the top-level instances to reclaim any nested data such as vlen or strings or such.

  **Result:** error code

  **Call shape [`nc_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L76299):**

  ```lm2
  document.netcdf\netcdf\nc_reclaim_data(input_ncid input_xtypeid input_memory input_nelems)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  WARNING: nc_reclaim_data does not reclaim the top-level
  memory because we do not know how it was allocated.  However
  nc_reclaim_data_all does attempt to reclaim top-level memory.

  WARNING: all data blocks below the top-level (e.g. string
  instances) will be reclaimed, so do not call if there is any
  static data in the instance.

  Should work for any netcdf format.

  </details>

  **C implementation:** [dinstance.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-95)

  Source: [dinstance.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-63) · [netcdf.h:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1862) · [LMX adapter: document.lm2:76284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bfa47070e49547bd).

  <a id="reading-method-capi_bfa47070e49547bd"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L76308)

  **Result:** error code

  **Call shape [`nc_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L76308):**

  ```lm2
  document.netcdf\netcdf\nc_reclaim_data_all(input_ncid input_xtypeid input_memory input_nelems)
  ```

  **C implementation:** [dinstance.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-146)

  Source: [dinstance.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdinstance.c&lang=en#line-129) · [netcdf.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1881) · [LMX adapter: document.lm2:76284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_91b18bd7ff0dbd57).

  <a id="reading-method-capi_91b18bd7ff0dbd57"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_copy_data`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecfbcbfadedf9650)

  **Call form `ncaux_copy_data`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [netcdf_aux.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-51) · [LMX description: scientific_formats_netcdf.lmx:603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=en#line-603)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecfbcbfadedf9650).

  <a id="reading-method-capi_ecfbcbfadedf9650"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_copy_data_all`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fddf07b7e34051e8)

  **Call form `ncaux_copy_data_all`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [netcdf_aux.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-52) · [LMX description: scientific_formats_netcdf.lmx:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=en#line-604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fddf07b7e34051e8).

  <a id="reading-method-capi_fddf07b7e34051e8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L74846)

  Reclaim a vector of instances of arbitrary type. Intended for use with e.g. nc_get_vara or the input to e.g. nc_put_vara. This recursively walks the top-level instances to reclaim any nested data such as vlen or strings or such.

  **Result:** error code

  **Call shape [`ncaux_reclaim_data`](../../docs/core_catalog/bindings/document.lm2#L74846):**

  ```lm2
  document.netcdf\netcdf\ncaux_reclaim_data(input_ncid input_xtype input_memory input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assumes it is passed a pointer to count instances of xtype.
  Reclaims any nested data.
  WARNING: ncaux_reclaim_data does not reclaim the top-level memory
  because we do not know how it was allocated.
  However ncaux_reclaim_data_all does reclaim top-level memory.

  WARNING: all data blocks below the top-level (e.g. string instances)
  will be reclaimed, so do not call if there is any static data in the instance.

  Should work for any netcdf format.

  WARNING: deprecated in favor the corresponding function in netcdf.h.
  These are just wrappers for nc_reclaim_data and
  nc_reclaim_data_all and nc_copy_data and nc_copy_data_all and
  are here for back compatibility.

  Reclaim the output tree of data from a call
  to e.g. nc_get_vara or the input to e.g. nc_put_vara.
  This recursively walks the top-level instances to
  reclaim any nested data such as vlen or strings or such.

  This function is just a wrapper around nc_reclaim_data.

  </details>

  **C implementation:** [daux.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-902)

  Source: [daux.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-886) · [netcdf_aux.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-26) · [LMX adapter: document.lm2:74832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74832)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a0bd1a559e17595b).

  <a id="reading-method-capi_a0bd1a559e17595b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L74856)

  This function is just a wrapper around nc_reclaim_data_all.

  **Result:** error code

  **Call shape [`ncaux_reclaim_data_all`](../../docs/core_catalog/bindings/document.lm2#L74856):**

  ```lm2
  document.netcdf\netcdf\ncaux_reclaim_data_all(input_ncid input_xtype input_memory input_count)
  ```

  **C implementation:** [daux.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-918)

  Source: [daux.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-908) · [netcdf_aux.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-50) · [LMX adapter: document.lm2:74832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74832)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_124bb3b7c0b7ec98).

  <a id="reading-method-capi_124bb3b7c0b7ec98"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Type lookup, size and alignment

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeidp`, `base_nc_typep`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `size`, `nfieldsp`, `classp`, `ntypes`, `typeids`, `basetypep`, `alignp`, `datatype` | Outputs for size, class, base type and alignment; typeids/ntypes returns the user-defined type list. |

- [`document.netcdf\NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70919)

  Get the id of a type from the name.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70919):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_typeid(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-740)

  Source: [dnotnc4.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-729) · [netcdf_dispatch.h.in:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-202) · [LMX adapter: document.lm2:70908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5c41036cbd5a3589).

  <a id="reading-method-capi_5c41036cbd5a3589"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76780)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76780):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_typeids(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-703)

  Source: [dnotnc4.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-692) · [netcdf_dispatch.h.in:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-229) · [LMX adapter: document.lm2:76761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76761)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_70f063beb029a845).

  <a id="reading-method-capi_70f063beb029a845"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76457)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76457):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_user_type(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [dnotnc4.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-723)

  Source: [dnotnc4.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-708) · [netcdf_dispatch.h.in:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-230) · [LMX adapter: document.lm2:76438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76438)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_014567aa24d74df8).

  <a id="reading-method-capi_014567aa24d74df8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L76393)

  Get the name and size of a type.

  **Result:** ::NC_NOERR No error.

  ::NC_EBADTYPE Bad typeid.

  ::NC_ENOTNC4 Seeking a user-defined type in a netCDF-3 file.

  ::NC_ESTRICTNC3 Seeking a user-defined type in a netCDF-4 file
  for which classic model has been turned on.

  ::NC_EBADGRPID Bad group ID in ncid.

  ::NC_EBADID Type ID not found.

  ::NC_EHDFERR An error was reported by the HDF5 layer.

  <h1>Example</h1>

  This example is from the test program tst_enums.c, and it uses all the
  possible inquiry functions on an enum type.

  **Upstream example:**

  ```c
     if (nc_inq_user_type(ncid, typeids[0], name_in, &base_size_in, &base_nc_type_in,
     &nfields_in, &class_in)) ERR;
     if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int) ||
     base_nc_type_in != NC_INT || nfields_in != NUM_MEMBERS || class_in != NC_ENUM) ERR;
     if (nc_inq_type(ncid, typeids[0], name_in, &base_size_in)) ERR;
     if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int)) ERR;
     if (nc_inq_enum(ncid, typeids[0], name_in, &base_nc_type, &base_size_in, &num_members)) ERR;
     if (strcmp(name_in, TYPE_NAME) || base_nc_type != NC_INT || num_members != NUM_MEMBERS) ERR;
     for (i = 0; i < NUM_MEMBERS; i++)
     {
     if (nc_inq_enum_member(ncid, typeid, i, name_in, &value_in)) ERR;
     if (strcmp(name_in, member_name[i]) || value_in != member_value[i]) ERR;
     if (nc_inq_enum_ident(ncid, typeid, member_value[i], name_in)) ERR;
     if (strcmp(name_in, member_name[i])) ERR;
     }

     if (nc_close(ncid)) ERR;
  ```

  **Call shape [`nc_inq_type`](../../docs/core_catalog/bindings/document.lm2#L76393):**

  ```lm2
  document.netcdf\netcdf\nc_inq_type(input_ncid input_xtype input_name input_size)
  ```

  **C implementation:** [dfile.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1758)

  Source: [dfile.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1692) · [netcdf.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-745) · [LMX adapter: document.lm2:76372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6c2680747e67b709).

  <a id="reading-method-capi_6c2680747e67b709"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70935)

  Get the id of a type from the name, which might be a fully qualified name

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_typeid`](../../docs/core_catalog/bindings/document.lm2#L70935):**

  ```lm2
  document.netcdf\netcdf\nc_inq_typeid(input_ncid input_name input_typeidp)
  ```

  **C implementation:** [dtype.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-102)

  Source: [dtype.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-83) · [netcdf.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-749) · [LMX adapter: document.lm2:70923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70923)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e24ec1da8e63afe6).

  <a id="reading-method-capi_e24ec1da8e63afe6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76818)

  Find all user-defined types for a location. This finds all user-defined types in a group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_typeids`](../../docs/core_catalog/bindings/document.lm2#L76818):**

  ```lm2
  document.netcdf\netcdf\nc_inq_typeids(input_ncid input_ntypes input_typeids)
  ```

  **C implementation:** [dgroup.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-245)

  Source: [dgroup.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-234) · [netcdf.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-710) · [LMX adapter: document.lm2:76808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76808)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa6751c816e4ec04).

  <a id="reading-method-capi_fa6751c816e4ec04"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76505)

  Find out about a user defined type.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_inq_user_type`](../../docs/core_catalog/bindings/document.lm2#L76505):**

  ```lm2
  document.netcdf\netcdf\nc_inq_user_type(input_ncid input_xtype input_name input_size input_base_nc_typep input_nfieldsp input_classp)
  ```

  **C implementation:** [dtype.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-146)

  Source: [dtype.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-110) · [netcdf.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-838) · [LMX adapter: document.lm2:76482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76482)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_14dea96e40318c1c).

  <a id="reading-method-capi_14dea96e40318c1c"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L76478)

  **Call shape [`ncaux_inq_any_type`](../../docs/core_catalog/bindings/document.lm2#L76478):**

  ```lm2
  document.netcdf\netcdf\ncaux_inq_any_type(input_ncid input_typeid input_name input_size input_basetypep input_nfieldsp input_classp)
  ```

  **C implementation:** [daux.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-927)

  Source: [netcdf_aux.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-57) · [LMX adapter: document.lm2:76461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76461)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c44967fa4688704).

  <a id="reading-method-capi_9c44967fa4688704"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L75443)

  Takes any type

  **Call shape [`ncaux_type_alignment`](../../docs/core_catalog/bindings/document.lm2#L75443):**

  ```lm2
  document.netcdf\netcdf\ncaux_type_alignment(input_xtype input_ncid input_alignp)
  ```

  **C implementation:** [daux.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-938)

  Source: [daux.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-933) · [netcdf_aux.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-83) · [LMX adapter: document.lm2:75434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc506059e074e545).

  <a id="reading-method-capi_fc506059e074e545"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.netcdf\nctypelen`](../../docs/core_catalog/bindings/document.lm2#L77508)

  This v2 function is used in the nc_test program.

  **Result:** Length of the type in bytes, or -1 if type not found.

  **Call shape [`nctypelen`](../../docs/core_catalog/bindings/document.lm2#L77508):**

  ```lm2
  document.netcdf\netcdf\nctypelen(input_datatype)
  ```

  <a id="worked-capi_4df8717902fc9622"></a>
  **LMX example · `nctypelen`**

  Compare the result of `nctypelen` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document.netcdf\netcdf\nctypelen(datatype)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Find the length of a type. This is how much space is required by
  the in memory to hold one element of this type.

  </details>

  **C implementation:** [dvar.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1091)

  Source: [dvar.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1080) · [netcdf.h:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1989) · [LMX adapter: document.lm2:77501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77501)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4df8717902fc9622).

  <a id="reading-method-capi_4df8717902fc9622"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
