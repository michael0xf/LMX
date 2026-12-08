# Variable definitions

Variable definitions — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L70192) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L79789) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-variables"></a>
## Variable definitions

Declare a variable with a name, type and dimension list. Its identifier is then used for reading, writing and chunk, filter or fill settings; name lookup returns its own status code.

### Defining, finding and describing variables

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `xtypep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `dimidsp`, `ndims`, `ndimsp`, `dimids` | A dimension and its length; a variable receives ndims entries in dimids. Include_parents includes parent-group dimensions in a query. |
| `varidp`, `dimidsp`, `xtypep`, `ndimsp`, `nattsp`, `nvars`, `varids` | Variable lookup/description outputs: ID, datatype, dimensions and attribute count; varids/nvars returns the variable list. |

- [`document\netcdf\NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77864)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77864):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_varids(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-670)

  Source: [dnotnc4.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L659) · [netcdf_dispatch.h.in:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_869a5ee4046bb2bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L71409)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L71409):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-114)

  Source: [dreadonly.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L100) · [netcdf_dispatch.h.in:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a9ce9e32baddc26f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71733)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71733):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_var(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-149)

  Source: [dreadonly.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L138) · [netcdf_dispatch.h.in:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7eb0ebe92b787783).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L95931)

  Returns the metadata of a variable, specified by its ID, 'varid'. The returned metadata includes the variable's name, external netCDF data type, number of dimensions, and a pointer to an arrays storing all the dimension IDs. Note users should not alter the contents pointed by arguments 'name' and 'dimids'.

  **Call shape [`cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L95931):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_var(input_hid input_varid input_name input_xtype input_ndims input_dimids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-961)

  Source: [cdl_header_parser.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L955) · [pnetcdf.h.in:4596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4596)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_470e3e63720d5a08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L71431)

  Begin _var

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTINDEFINE Not in define mode.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3 netcdf-4 file.
  ::NC_EMAXVARS NC_MAX_VARS exceeded [Not enforced after 4.5.0]
  ::NC_EBADTYPE Bad type.
  ::NC_EINVAL Invalid input.
  ::NC_ENAMEINUSE Name already in use.
  ::NC_EPERM Attempt to create object in read-only file.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int  status;
     int  ncid;
     int  lat_dim, lon_dim, time_dim;
     int  rh_id;
     int  rh_dimids[3];
     ...
     status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...

     status = nc_def_dim(ncid, "lat", 5L, &lat_dim);
     if (status != NC_NOERR) handle_error(status);
     status = nc_def_dim(ncid, "lon", 10L, &lon_dim);
     if (status != NC_NOERR) handle_error(status);
     status = nc_def_dim(ncid, "time", NC_UNLIMITED, &time_dim);
     if (status != NC_NOERR) handle_error(status);
     ...

     rh_dimids[0] = time_dim;
     rh_dimids[1] = lat_dim;
     rh_dimids[2] = lon_dim;
     status = nc_def_var (ncid, "rh", NC_DOUBLE, 3, rh_dimids, &rh_id);
     if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L71431):**

  ```lm2
  document\netcdf\netcdf\nc_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-216)

  Source: [dvar.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L141) · [netcdf.h:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d37cf70c99e74823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L76005)

  nc_inq_var_example_id_query_2 Example (find ID of a variable)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status
       int  ncid;
       int  rh_id;
       nc_type rh_type;
       int rh_ndims;
       int  rh_dimids[NC_MAX_VAR_DIMS];
       int rh_natts
          ...
       status = nc_open ("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_var (ncid, rh_id, 0, &rh_type, &rh_ndims, rh_dimids,
                            &rh_natts);
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L76005):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-124)

  Source: [dvarinq.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L68) · [netcdf.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a3cc35a377878e4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L71584)

  nc_inq_varid_example_id_query Example (find ID of a variable)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status, ncid, rh_id;
          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L71584):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varid(input_ncid input_name input_varidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-60)

  Source: [dvarinq.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L22) · [netcdf.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1250)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f5aee3a7923cf9c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77947)

  Get a list of ids for all the variables in a group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L77947):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varids(input_ncid input_nvars input_varids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dgroup.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-207)

  Source: [dgroup.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L197) · [netcdf.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6386adb2874c50f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L75963)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L75963):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varname(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-156)

  Source: [dvarinq.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L137) · [netcdf.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5c55614b1020eda2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L76182)

  Learn how many attributes are associated with a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L76182):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varnatts(input_ncid input_varid input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-249)

  Source: [dvarinq.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L231) · [netcdf.h:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1990d8bde4ea7808).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L76198)

  Learn how many dimensions are associated with a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L76198):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varndims(input_ncid input_varid input_ndimsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-202)

  Source: [dvarinq.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L184) · [netcdf.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04ab56fc199fc37d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L76427)

  Learn the type of a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L76427):**

  ```lm2
  document\netcdf\netcdf\nc_inq_vartype(input_ncid input_varid input_xtypep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-178)

  Source: [dvarinq.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L162) · [netcdf.h:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1256)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e95e65422892144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71757)

  Rename a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_EBADNAME Bad name.
  ::NC_EMAXNAME Name is too long.
  ::NC_ENAMEINUSE Name in use.
  ::NC_ENOMEM Out of memory.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int  status;
     int  ncid;
     int  rh_id;
     ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
     status = nc_rename_var (ncid, rh_id, "rel_hum");
     if (status != NC_NOERR) handle_error(status);
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71757):**

  ```lm2
  document\netcdf\netcdf\nc_rename_var(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-948)

  Source: [dvar.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L890) · [netcdf.h:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8ed84bddddd0cca2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L80104)

  **Call shape [`ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L80104):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-24)

  Source: [pnetcdf.h.in:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L814) · [pnetcdf.m4:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ddb1e0d510fe79c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L83514)

  **Call shape [`ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L83514):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-311)

  Source: [pnetcdf.h.in:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L875) · [variable.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85dd51e689f17e90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L80131)

  **Call shape [`ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L80131):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varid(input_ncid input_name input_varidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-289)

  Source: [pnetcdf.h.in:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L879) · [variable.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8896a1fa5c62cfff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L83459)

  **Call shape [`ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L83459):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varname(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-345)

  Source: [pnetcdf.h.in:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L882) · [variable.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_98a0a6e0c507d8c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L90584)

  **Call shape [`ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L90584):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varnatts(input_ncid input_varid input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-463)

  Source: [pnetcdf.h.in:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L894) · [variable.c:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a6567e217ce48677).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L90597)

  **Call shape [`ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L90597):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varndims(input_ncid input_varid input_ndimsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-404)

  Source: [pnetcdf.h.in:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L888) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0fbac260f3f9b604).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L95887)

  **Call shape [`ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L95887):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_vartype(input_ncid input_varid input_xtypep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-372)

  Source: [pnetcdf.h.in:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L885) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_12b108fcce8b74a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L80254)

  **Call shape [`ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L80254):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_var(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-603)

  Source: [pnetcdf.h.in:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L821) · [variable.c:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00f17b2dec580ede).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

<a id="example-capi_f5aee3a7923cf9c6"></a>
#### Call template: `document\netcdf\nc_inq_varid`

Look up a name that is absent from a valid empty dataset and check NC_ENOTVAR.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: ncid
        const_char_ptr: name
        @int: varidp
        return: int
        run:
            return: document\netcdf\nc_inq_varid(ncid name varidp)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ncid` | An open, fixture-owned NetCDF dataset containing no variables. |
| `name` | A readable NUL-terminated string named missing_variable. |
| `varidp` | A writable native int output slot; do not consume its value when the status is NC_ENOTVAR. |

Conditions of this example:

- Use a fresh diskless dataset where supported, or an isolated temporary dataset; verify creation before the lookup.
- Keep the dataset open through the native call and close it with nc_close after the test.

The check expects the native result: `-49`.

[LMX example](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2#L60) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2#L75)

Test execution status: `NOT_RUN`.

<a id="example-capi_8896a1fa5c62cfff"></a>
#### Call template: `document\netcdf\ncmpi_inq_varid`

Query a missing variable in a valid empty PnetCDF dataset and check NC_ENOTVAR.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: ncid
        const_char_ptr: name
        @int: varidp
        return: int
        run:
            return: document\netcdf\ncmpi_inq_varid(ncid name varidp)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ncid` | An open PnetCDF file ID for an empty dataset prepared by the fixture. |
| `name` | A readable NUL-terminated missing_variable name. |
| `varidp` | A writable int slot whose value is ignored on the expected error. |

Conditions of this example:

- Initialize the admitted MPI runtime and create/open an isolated fixture with MPI_COMM_SELF or a coordinated single-rank test.
- The file creation and close follow MPI collective requirements; the metadata query is run only after a valid file ID has been obtained.
- The fixture owns the dataset and MPI lifetime. Close the dataset before finalizing MPI.

The check expects the native result: `-49`.

[LMX example](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2#L72)

Test execution status: `NOT_RUN`.

### Layout, fill and filters

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `nparams`, `id`, `params`, `filterids`, `nfilters`, `size`, `nelems`, `preemption` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `no_fill`, `fill_value`, `chunksizesp`, `storage`, `shuffle`, `deflate`, `deflate_level`, `endian` | Storage layout/chunk dimensions, fill, filters, byte order and quantization. Fill_value has the variable’s datatype. |

- [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76566)

  No-op for filter inquiry. Reports zero filters.

  **Result:** ::NC_NOERR No error.

  **Call shape [`NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76566):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-122)

  Source: [dnotnc4.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L110) · [netcdf_dispatch.h.in:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_855542a0a7d4e68e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76745)

  No-op for filter info inquiry. Always returns NC_ENOFILTER.

  **Result:** ::NC_ENOFILTER No filter defined.

  **Call shape [`NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76745):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-141)

  Source: [dnotnc4.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L128) · [netcdf_dispatch.h.in:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1b166bce154036a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75721)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75721):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_chunking(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-527)

  Source: [dnotnc4.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L515) · [netcdf_dispatch.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f6e0e3f51e5678df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70385)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70385):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_deflate(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-493)

  Source: [dnotnc4.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L480) · [netcdf_dispatch.h.in:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72097f93d3f1d6c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70331)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70331):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_endian(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-544)

  Source: [dnotnc4.c:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L533) · [netcdf_dispatch.h.in:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_53ac984006016a4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76790)

  These functions are for dispatch layers that don't implement the enhanced model. They return NC_ENOTNC4.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

  **Call shape [`NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76790):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_filter(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-70)

  Source: [dnotnc4.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L57) · [netcdf_dispatch.h.in:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b7ad7bba2cd8b6f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70340)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70340):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_fletcher32(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-510)

  Source: [dnotnc4.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L499) · [netcdf_dispatch.h.in:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72b8729ee81e3a99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70366)

  Not implemented in some dispatch tables

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

  **Call shape [`NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70366):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-34)

  Source: [dnotnc4.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L22) · [netcdf_dispatch.h.in:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c844d6239b7445c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76576)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape [`NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76576):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-87)

  Source: [dnotnc4.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L75) · [netcdf_dispatch.h.in:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f0a90662feade137).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76756)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape [`NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76756):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-105)

  Source: [dnotnc4.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L92) · [netcdf_dispatch.h.in:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7121ac3c167f796c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76236)

  Not implemented in some dispatch tables

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

  **Call shape [`NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76236):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-51)

  Source: [dnotnc4.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L39) · [netcdf_dispatch.h.in:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_44e006f847da6eb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76701)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76701):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_set_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-455)

  Source: [dnotnc4.c:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L442) · [netcdf_dispatch.h.in:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_653cf386f607aa5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70349)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70349):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_var_par_access(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-560)

  Source: [dnotnc4.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L549) · [netcdf_dispatch.h.in:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1239948be6926fa9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75770)

  Not allowed for classic model access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75770):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_var_fill(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-133)

  Source: [dreadonly.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L121) · [netcdf_dispatch.h.in:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_349173e1120e5b38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L70521)

  This will copy a variable that is an array of primitive type and its attributes from one file to another, assuming dimensions in the output file are already defined and have same dimension IDs and length. However it doesn't work for copying netCDF-4 variables of type string or a user-defined type.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L70521):**

  ```lm2
  document\netcdf\netcdf\nc_copy_var(input_ncid_in input_varid input_ncid_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dcopy.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=en#line-282)

  Source: [dcopy.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L253) · [netcdf.h:1271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1271)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d82a0b4864b355a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76831)

  Turn on blosc for a variable.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76831):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_blosc(input_ncid input_varid input_subcompressor input_level input_blocksize input_addshuffle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-390)

  Source: [dfilter.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L374) · [netcdf_filter.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b09f7ce46d6e96a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L70589)

  Functions for accessing standardized filters

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L70589):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_bzip2(input_ncid input_varid input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-238)

  Source: [dfilter.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L224) · [netcdf_filter.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9ead0530927b2205).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75752)

  Define chunking for a variable. This must be done after nc_def_var and before nc_enddef.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ID.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ELATEDEF This variable has already been the subject of
  a nc_enddef call.  In netCDF-4 files nc_enddef will be called
  automatically for any data read or write. Once nc_enddef has been
  called after the nc_def_var call for a variable, it is impossible
  to set the chunking for that variable.
  ::NC_ENOTINDEFINE Not in define mode.  This is returned for
  netCDF classic or 64-bit offset files, or for netCDF-4 files, when
  they were created with ::NC_CLASSIC_MODEL flag by nc_create().
  ::NC_EPERM Attempt to create object in read-only file.
  ::NC_EBADCHUNK Returns if the chunk size specified for a
  variable is larger than the length of the dimensions associated with
  variable.
  ::NC_EVARSIZE Compact storage attempted for variable bigger
  than 64 KB.
  ::NC_EINVAL Attempt to set contiguous or compact storage
  for var with one or more unlimited dimensions, or chunking for a
  scalar var.

  **Upstream example:**

  ```c
     printf("**** testing chunking...");
     {
     #define NDIMS5 1
     #define DIM5_NAME "D5"
     #define VAR_NAME5 "V5"
     #define DIM5_LEN 1000

     int dimids[NDIMS5], dimids_in[NDIMS5];
     int varid;
     int ndims, nvars, natts, unlimdimid;
     nc_type xtype_in;
     char name_in[NC_MAX_NAME + 1];
     int data[DIM5_LEN], data_in[DIM5_LEN];
     size_t chunksize[NDIMS5] = {5};
     size_t chunksize_in[NDIMS5];
     int storage_in;
     int i, d;

     for (i = 0; i < DIM5_LEN; i++)
     data[i] = i;

     if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM5_NAME, DIM5_LEN, &dimids[0])) ERR;
     if (nc_def_var(ncid, VAR_NAME5, NC_INT, NDIMS5, dimids, &varid)) ERR;
     if (nc_def_var_chunking(ncid, varid, NC_CHUNKED, chunksize)) ERR;
     if (nc_put_var_int(ncid, varid, data)) ERR;

     if (nc_inq_var_chunking(ncid, varid, &storage_in, chunksize_in)) ERR;
     for (d = 0; d < NDIMS5; d++)
     if (chunksize[d] != chunksize_in[d]) ERR;
     if (storage_in != NC_CHUNKED) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75752):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_chunking(input_ncid input_varid input_storage input_chunksizesp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-732)

  Source: [dvar.c:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L620) · [netcdf.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L987)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_00e531642dc6ec99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70696)

  Set compression settings for a variable. Lower is faster, higher is better. Must be called after nc_def_var and before nc_enddef.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
  not netCDF-4/HDF5.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
  netcdf-4 file.
  ::NC_ELATEDEF Too late to change settings for this variable.
  ::NC_ENOTINDEFINE Not in define mode.
  ::NC_EPERM File is read only.
  ::NC_ESTRICTNC3 Attempting to create netCDF-4 type var in
  classic model file
  ::NC_EHDFERR Error returned by HDF5 layer.
  ::NC_EINVAL Invalid input. Deflate can't be set unless
  variable storage is NC_CHUNK.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     #define NDIMS 2
     #define NX 6
     #define NY 12

     int ncid, x_dimid, y_dimid, varid;
     int dimids[NDIMS];
     int shuffle, deflate, deflate_level;
     int data_out[NX][NY];
     int x, y, retval;

     shuffle = NC_SHUFFLE;
     deflate = 1;
     deflate_level = 1;
     ...
     if ((retval = nc_create(FILE_NAME, NC_NETCDF4, &ncid)))
     ERR(retval);

     if ((retval = nc_def_dim(ncid, "x", NX, &x_dimid)))
     ERR(retval);
     if ((retval = nc_def_dim(ncid, "y", NY, &y_dimid)))
     ERR(retval);

     dimids[0] = x_dimid;
     dimids[1] = y_dimid;

     if ((retval = nc_def_var(ncid, "data", NC_INT, NDIMS,
     dimids, &varid)))
     ERR(retval);

     ...

     if ((retval = nc_def_var_deflate(ncid, varid, shuffle, deflate,
     deflate_level)))
     ERR(retval);
     ...
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70696):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_deflate(input_ncid input_varid input_shuffle input_deflate input_deflate_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-463)

  Source: [dvar.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L326) · [netcdf.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L959)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c58eea15c9cc8d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70555)

  Define the endianness of a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ID.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ELATEDEF This variable has already been the subject of a
  nc_enddef call. In netCDF-4 files nc_enddef will be called
  automatically for any data read or write. Once nc_enddef has been
  called after the nc_def_var call for a variable, it is impossible to
  set the chunking for that variable.
  ::NC_ENOTINDEFINE Not in define mode. This is returned for
  netCDF classic or 64-bit offset files, or for netCDF-4 files, when
  they were created with ::NC_CLASSIC_MODEL flag by nc_create().
  ::NC_EPERM Attempt to create object in read-only file.

  **Upstream example:**

  ```c
     #define NDIMS4 1
     #define DIM4_NAME "Joe"
     #define VAR_NAME4 "Ed"
     #define DIM4_LEN 10
     {
     int dimids[NDIMS4], dimids_in[NDIMS4];
     int varid;
     int ndims, nvars, natts, unlimdimid;
     nc_type xtype_in;
     char name_in[NC_MAX_NAME + 1];
     int data[DIM4_LEN], data_in[DIM4_LEN];
     int endian_in;
     int i;

     for (i = 0; i < DIM4_LEN; i++)
     data[i] = i;

     if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM4_NAME, DIM4_LEN, &dimids[0])) ERR;
     if (dimids[0] != 0) ERR;
     if (nc_def_var(ncid, VAR_NAME4, NC_INT, NDIMS4, dimids, &varid)) ERR;
     if (nc_def_var_endian(ncid, varid, NC_ENDIAN_BIG)) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L70555):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_endian(input_ncid input_varid input_endian)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-810)

  Source: [dvar.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L741) · [netcdf.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1005)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8c239c93b87a15a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75794)

  Define fill value behavior for a variable. This must be done after nc_def_var and before nc_enddef.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ID.
  ::NC_ENOTINDEFINE Not in define mode.  This is returned for
  netCDF classic, 64-bit offset, or 64-bit data files, or for
  netCDF-4 files, when they were created with ::NC_CLASSIC_MODEL flag by
  nc_create().
  ::NC_EPERM Attempt to create object in read-only file.
  ::NC_ELATEDEF (NetCDF-4 only). Returned when user attempts
  to set fill value after data are written.
  ::NC_EGLOBAL Attempt to set fill value on NC_GLOBAL.

  Warning: Using a vlen type as the fill value may lead to a memory
  leak.

  **Upstream example:**

  ```c
     #define DIM7_LEN 2
     #define DIM7_NAME "dim_7_from_Indiana"
     #define VAR7_NAME "var_7_from_Idaho"
     #define NDIMS 1
     int dimids[NDIMS];
     size_t index[NDIMS];
     int varid;
     int no_fill;
     unsigned short ushort_data = 42, ushort_data_in, fill_value_in;

     if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM7_NAME, DIM7_LEN, &dimids[0])) ERR;
     if (nc_def_var(ncid, VAR7_NAME, NC_USHORT, NDIMS, dimids,
     &varid)) ERR;
     if (nc_def_var_fill(ncid, varid, 1, NULL)) ERR;

     if (nc_inq_var_fill(ncid, varid, &no_fill, &fill_value_in)) ERR;
     if (!no_fill) ERR;

     index[0] = 1;
     if (nc_put_var1_ushort(ncid, varid, index, &ushort_data)) ERR;

     index[0] = 0;
     if (nc_get_var1_ushort(ncid, varid, index, &ushort_data_in)) ERR;

     if (nc_close(ncid)) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75794):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-311)

  Source: [dvar.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L229) · [netcdf.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_362115b1a5bbb586).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76809)

  Define a filter for a variable

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Variable must be chunked.
  ::NC_EBADID Bad ID.

  **Call shape [`nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76809):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_filter(input_ncid input_varid input_id input_nparams input_parms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-126)

  Source: [dfilter.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L108) · [netcdf.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1013)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c1bf7a7826c9acf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70573)

  Set fletcher32 checksum for a var. This must be done after nc_def_var and before nc_enddef.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
  not netCDF-4/HDF5.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
  netcdf-4 file.
  ::NC_ELATEDEF Too late to change settings for this variable.
  ::NC_EINVAL Invalid input

  **Call shape [`nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L70573):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_fletcher32(input_ncid input_varid input_fletcher32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-612)

  Source: [dvar.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L574) · [netcdf.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e621a9a185d11660).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70668)

  Set quantization settings for a variable. Quantizing data improves later compression. Must be called after nc_def_var and before nc_enddef.

  **Result:** ::NC_NOERR No error.
  ::NC_EGLOBAL Can't use ::NC_GLOBAL with this function.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
  not netCDF-4/HDF5.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
  netcdf-4 file.
  ::NC_ELATEDEF Too late to change settings for this variable.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L70668):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_quantize(input_ncid input_varid input_quantize_mode input_nsd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-563)

  Source: [dvar.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L471) · [netcdf.h:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L949)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_161b8e5f04a4fa21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L70624)

  Set szip compression for a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
  not netCDF-4/HDF5.
  ::NC_ELATEDEF Too late to change settings for this variable.
  ::NC_ENOTINDEFINE Not in define mode.
  ::NC_EINVAL Invalid input, or zlib filter already applied
  to this var.

  **Call shape [`nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L70624):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_szip(input_ncid input_varid input_options_mask input_pixels_per_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-868)

  Source: [dvar.c:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L818) · [netcdf.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L970)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_40c8e1c80552f50c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L70601)

  Note use of 'zstandard' instead of 'zstd'

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L70601):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_zstandard(input_ncid input_varid input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-310)

  Source: [dfilter.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L293) · [netcdf_filter.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eb7561ffadab822d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L77129)

  Are two types equal?

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer. This
  will occur if either of the types have not been committed to the file
  (with an nc_enddef()).

  **Call shape [`nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L77129):**

  ```lm2
  document\netcdf\netcdf\nc_inq_type_equal(input_ncid1 input_typeid1 input_ncid2 input_typeid2 input_equal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dtype.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-69)

  Source: [dtype.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L42) · [netcdf.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1eb69ffc8bc03653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76380)

  Learn whether Blosc compression is on for a variable, and, if so, the settings.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L76380):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_blosc(input_ncid input_varid input_hasfilterp input_subcompressorp input_levelp input_blocksizep input_addshufflep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-442)

  Source: [dfilter.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L419) · [netcdf_filter.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2f6269c497998aeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L76254)

  Learn whether bzip2 compression is on for a variable, and, if so, the level setting.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L76254):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_bzip2(input_ncid input_varid input_hasfilterp input_levelp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-271)

  Source: [dfilter.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L254) · [netcdf_filter.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5483fdcc1e1f077c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L76354)

  Inq chunking stuff for a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOTVAR Invalid variable ID.

  **Upstream example:**

  ```c
          printf("**** testing contiguous storage...");
          {
       #define NDIMS6 1
       #define DIM6_NAME "D5"
       #define VAR_NAME6 "V5"
       #define DIM6_LEN 100

             int dimids[NDIMS6], dimids_in[NDIMS6];
             int varid;
             int ndims, nvars, natts, unlimdimid;
             nc_type xtype_in;
             char name_in[NC_MAX_NAME + 1];
             int data[DIM6_LEN], data_in[DIM6_LEN];
             size_t chunksize_in[NDIMS6];
             int storage_in;
             int i, d;

             for (i = 0; i < DIM6_LEN; i++)
                data[i] = i;


             if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
             if (nc_def_dim(ncid, DIM6_NAME, DIM6_LEN, &dimids[0])) ERR;
             if (dimids[0] != 0) ERR;
             if (nc_def_var(ncid, VAR_NAME6, NC_INT, NDIMS6, dimids, &varid)) ERR;
             if (nc_def_var_chunking(ncid, varid, NC_CONTIGUOUS, NULL)) ERR;
             if (nc_put_var_int(ncid, varid, data)) ERR;


             if (nc_inq_var_chunking(ncid, 0, &storage_in, chunksize_in)) ERR;
             if (storage_in != NC_CONTIGUOUS) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L76354):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_chunking(input_ncid input_varid input_storagep input_chunksizesp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-466)

  Source: [dvarinq.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L404) · [netcdf.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L992)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ab8a83265040399).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L76332)

  Find out compression settings of a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L76332):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_deflate(input_ncid input_varid input_shufflep input_deflatep input_deflate_levelp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-295)

  Source: [dvarinq.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L258) · [netcdf.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4962ac6426ecf82f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L76134)

  Learn about the endianness of a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L76134):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_endian(input_ncid input_varid input_endianp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-583)

  Source: [dvarinq.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L561) · [netcdf.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1009)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b3efe86c7cca5d43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L76218)

  Inq fill value setting for a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L76218):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_fill(input_ncid input_varid input_no_fill input_fill_valuep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-502)

  Source: [dvarinq.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L478) · [netcdf.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e0465e3ca14fbd46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76651)

  Learn about the first filter on a variable

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L76651):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter(input_ncid input_varid input_idp input_nparams input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-167)

  Source: [dfilter.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L139) · [netcdf.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1017)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7d52961a8446bde3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76589)

  As is usual, it is expected that this will be called twice: once to get the number of filters, and then a second time to read the ids

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_EINVAL Invalid arguments

  **Call shape [`nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L76589):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-59)

  Source: [dfilter.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L39) · [netcdf_filter.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_98525674d546605c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76770)

  Learn about the filter with specified id wrt a variable

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ENOFILTER Specified filter not defined for this variable.

  **Call shape [`nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L76770):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-95)

  Source: [dfilter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L71) · [netcdf_filter.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e797dd2c9b42b6b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L76152)

  Inquire about fletcher32 checksum for a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L76152):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_fletcher32(input_ncid input_varid input_fletcher32p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-378)

  Source: [dvarinq.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L357) · [netcdf.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_25fcc724a31ca07e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76307)

  Find out quantization settings of a var.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L76307):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_quantize(input_ncid input_varid input_quantize_modep input_nsdp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-546)

  Source: [dvarinq.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L530) · [netcdf.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e1e778d135fb414).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L76289)

  Find out szip settings of a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_EFILTER Filter error.

  **Call shape [`nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L76289):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_szip(input_ncid input_varid input_options_maskp input_pixels_per_blockp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvarinq.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-733)

  Source: [dvarinq.c:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L687) · [netcdf.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4ef6730158b17e47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L76266)

  Learn whether Zstandard compression is on for a variable, and, if so, the level setting.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L76266):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_zstandard(input_ncid input_varid input_hasfilterp input_levelp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfilter.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-348)

  Source: [dfilter.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L331) · [netcdf_filter.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_33e3755842542838).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76725)

  Set the per-variable cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
  netcdf-4 file.
  ::NC_EINVAL Invalid input

  **Upstream example:**

  ```c
     printf("**** testing setting cache values for coordinate variables...");
     {
     #define RANK_1 1
     #define DIM0_NAME "d0"
     #define CACHE_SIZE 1000000
     #define CACHE_NELEMS 1009
     #define CACHE_PREEMPTION .90

     int ncid, dimid, varid;
     char name_in[NC_MAX_NAME + 1];

     if (nc_create(FILE_NAME, NC_CLASSIC_MODEL|NC_NETCDF4, &ncid)) ERR;
     if (nc_def_dim(ncid, DIM0_NAME, NC_UNLIMITED, &dimid)) ERR;
     if (nc_def_var(ncid, DIM0_NAME, NC_DOUBLE, 1, &dimid, &varid)) ERR;
     if (nc_set_var_chunk_cache(ncid, varid, CACHE_SIZE, CACHE_NELEMS, CACHE_PREEMPTION)) ERR;
     if (nc_close(ncid)) ERR;

     ...
     }
     SUMMARIZE_ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L76725):**

  ```lm2
  document\netcdf\netcdf\nc_set_var_chunk_cache(input_ncid input_varid input_size input_nelems input_preemption)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dvar.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1398)

  Source: [dvar.c:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1335) · [netcdf.h:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1038)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da8bfe0e26c036f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70642)

  Change a variable from independent (the default) to collective access.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.
  ::NC_ENOTVAR Invalid varid passed.
  ::NC_ENOPAR File was not opened with nc_open_par/nc_create_par.
  ::NC_EINVAL Invalid par_access specified, or attempt to set
  filtered variable to independent access.

  **Upstream example:**

  ```c
  #define NY 10
  #define NX 4

      #include <mpi.h>
      #include <netcdf.h>
      #include <netcdf_par.h>
          ...
      char filename[128];
      int err, ncid, cmode, varid, dimid, dimid[2], buf[NY][NX];
      size_t global_ny, global_nx, start[2], count[2];
          ...
      global_ny = NY;
      global_nx = NX * nprocs;
          ...
      cmode = NC_CLOBBER;
      err = nc_create_par(filename, cmode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
          ...
      err = nc_def_dim(ncid, "Y", global_ny, &dimid[0]); ERR
      err = nc_def_dim(ncid, "X", global_nx, &dimid[1]); ERR
      err = nc_def_var(ncid, "var", NC_INT, 2, dimid, &varid); ERR
          ...
          ... set collective I/O globally (for all variables)
      err = nc_var_par_access(ncid, NC_GLOBAL, NC_COLLECTIVE); ERR

      err = nc_enddef(ncid); ERR
          ...
      start[0] = 0;
      start[1] = NX * rank;
      count[0] = NY;
      count[1] = NX;

      err = nc_put_vara_int(ncid, varid, start, count, &buf[0][0]); ERR

  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L70642):**

  ```lm2
  document\netcdf\netcdf\nc_var_par_access(input_ncid input_varid input_par_access)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dparallel.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-381)

  Source: [dparallel.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L292) · [netcdf_par.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_611929f078aaa144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L81524)

  **Call shape [`ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L81524):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-241)

  Source: [pnetcdf.h.in:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L801) · [variable.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_98ad0ab0d042adb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L80219)

  this API is collective and can only be called in collective data mode

  **Call shape [`ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L80219):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_fill_var_rec(input_ncid input_varid input_recno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-541)

  Source: [variable.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L539) · [pnetcdf.h.in:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2135a21b4726326f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L96383)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L96383):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_num_fix_vars(input_ncid input_nvarsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [file.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2309)

  Source: [file.c:2307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2307) · [pnetcdf.h.in:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9390036dd809a723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L96390)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L96390):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_num_rec_vars(input_ncid input_nvarsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [file.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2347)

  Source: [file.c:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2345) · [pnetcdf.h.in:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4c81b34e7c4b67b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L90951)

  **Call shape [`ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L90951):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-513)

  Source: [pnetcdf.h.in:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L927) · [variable.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/variable.c#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2bce5e1237e23352).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L83358)

  **Call shape [`ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L83358):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varoffset(input_ncid input_varid input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [variable.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-486)

  Source: [pnetcdf.h.in:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L897) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58cbecb9e00a8ee3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncvardef`](../../docs/core_catalog/bindings/document.lm2#L71387)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvardef`](../../docs/core_catalog/bindings/document.lm2#L71387):**

  ```lm2
  document\netcdf\netcdf\ncvardef(input_ncid input_name input_xtype input_ndims input_dimidsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-856)

  Source: [dv2i.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L840) · [netcdf.h:2104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecce0d206bc512e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarid`](../../docs/core_catalog/bindings/document.lm2#L71322)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvarid`](../../docs/core_catalog/bindings/document.lm2#L71322):**

  ```lm2
  document\netcdf\netcdf\ncvarid(input_ncid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-887)

  Source: [dv2i.c:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L874) · [netcdf.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a2be2aa83bb08293).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
