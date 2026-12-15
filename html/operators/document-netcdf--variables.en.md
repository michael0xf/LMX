# Variable definitions

Variable definitions — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69552) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78687) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L76790)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L76790):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_varids(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-670)

  Source: [dnotnc4.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-659) · [netcdf_dispatch.h.in:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-227) · [LMX adapter: document.lm2:76762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_869a5ee4046bb2bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L70712)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_def_var`](../../docs/core_catalog/bindings/document.lm2#L70712):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  **C implementation:** [dreadonly.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-114)

  Source: [dreadonly.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-100) · [netcdf_dispatch.h.in:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-176) · [LMX adapter: document.lm2:70695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70695)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a9ce9e32baddc26f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71033)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71033):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_var(input_ncid input_varid input_name)
  ```

  **C implementation:** [dreadonly.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-149)

  Source: [dreadonly.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-138) · [netcdf_dispatch.h.in:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-178) · [LMX adapter: document.lm2:71023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71023)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7eb0ebe92b787783).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L93723)

  Returns the metadata of a variable, specified by its ID, 'varid'. The returned metadata includes the variable's name, external netCDF data type, number of dimensions, and a pointer to an arrays storing all the dimension IDs. Note users should not alter the contents pointed by arguments 'name' and 'dimids'.

  **Call shape [`cdl_hdr_inq_var`](../../docs/core_catalog/bindings/document.lm2#L93723):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_var(input_hid input_varid input_name input_xtype input_ndims input_dimids)
  ```

  **C implementation:** [cdl_header_parser.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-961)

  Source: [cdl_header_parser.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-955) · [pnetcdf.h.in:4596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4596) · [LMX adapter: document.lm2:93704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93704)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_470e3e63720d5a08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L70734)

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

  **Call shape [`nc_def_var`](../../docs/core_catalog/bindings/document.lm2#L70734):**

  ```lm2
  document\netcdf\netcdf\nc_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Define a new variable.

  This function adds a new variable to an open netCDF dataset or group.
  It returns (as an argument) a variable ID, given the netCDF ID,
  the variable name, the variable type, the number of dimensions, and a
  list of the dimension IDs.

  nc_def_var_example Example

  Here is an example using nc_def_var to create a variable named rh of
  type double with three dimensions, time, lat, and lon in a new netCDF
  dataset named foo.nc:

  </details>

  **C implementation:** [dvar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-216)

  Source: [dvar.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-141) · [netcdf.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1239) · [LMX adapter: document.lm2:70695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70695)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d37cf70c99e74823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L74981)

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

  **Call shape [`nc_inq_var`](../../docs/core_catalog/bindings/document.lm2#L74981):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example using nc_inq_var() to find out about a variable named
  rh in an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [dvarinq.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-124)

  Source: [dvarinq.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-68) · [netcdf.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1246) · [LMX adapter: document.lm2:74964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74964)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a3cc35a377878e4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L70887)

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

  **Call shape [`nc_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L70887):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varid(input_ncid input_name input_varidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example using nc_inq_varid to find out the ID of a variable
  named rh in an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [dvarinq.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-60)

  Source: [dvarinq.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-22) · [netcdf.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1250) · [LMX adapter: document.lm2:70875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70875)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f5aee3a7923cf9c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L76868)

  Get a list of ids for all the variables in a group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_varids`](../../docs/core_catalog/bindings/document.lm2#L76868):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varids(input_ncid input_nvars input_varids)
  ```

  **C implementation:** [dgroup.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-207)

  Source: [dgroup.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-197) · [netcdf.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-701) · [LMX adapter: document.lm2:76858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76858)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6386adb2874c50f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L74943)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L74943):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varname(input_ncid input_varid input_name)
  ```

  **C implementation:** [dvarinq.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-156)

  Source: [dvarinq.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-137) · [netcdf.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1253) · [LMX adapter: document.lm2:74932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5c55614b1020eda2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L75149)

  Learn how many attributes are associated with a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L75149):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varnatts(input_ncid input_varid input_nattsp)
  ```

  **C implementation:** [dvarinq.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-249)

  Source: [dvarinq.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-231) · [netcdf.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1265) · [LMX adapter: document.lm2:75138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1990d8bde4ea7808).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L75164)

  Learn how many dimensions are associated with a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L75164):**

  ```lm2
  document\netcdf\netcdf\nc_inq_varndims(input_ncid input_varid input_ndimsp)
  ```

  **C implementation:** [dvarinq.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-202)

  Source: [dvarinq.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-184) · [netcdf.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1259) · [LMX adapter: document.lm2:75153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04ab56fc199fc37d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L75373)

  Learn the type of a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L75373):**

  ```lm2
  document\netcdf\netcdf\nc_inq_vartype(input_ncid input_varid input_xtypep)
  ```

  **C implementation:** [dvarinq.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-178)

  Source: [dvarinq.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-162) · [netcdf.h:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1256) · [LMX adapter: document.lm2:75362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75362)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e95e65422892144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71057)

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

  **Call shape [`nc_rename_var`](../../docs/core_catalog/bindings/document.lm2#L71057):**

  ```lm2
  document\netcdf\netcdf\nc_rename_var(input_ncid input_varid input_name)
  ```

  <a id="worked-capi_8ed84bddddd0cca2"></a>
  **LMX example · `nc_rename_var`**

  Check whether `nc_rename_var` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_rename_var(ncid varid name)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  This function changes the name of a netCDF variable in an open netCDF
  file or group. You cannot rename a variable to have the name of any existing
  variable.

  For classic format, 64-bit offset format, and netCDF-4/HDF5 with
  classic mode, if the new name is longer than the old name, the netCDF
  dataset must be in define mode.

  For netCDF-4/HDF5 files, renaming the variable changes the order of
  the variables in the file. The renamed variable becomes the last
  variable in the file.

  nc_rename_var_example Example

  Here is an example using nc_rename_var to rename the variable rh to
  rel_hum in an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [dvar.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-948)

  Source: [dvar.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-890) · [netcdf.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1268) · [LMX adapter: document.lm2:71023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71023)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8ed84bddddd0cca2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L78970)

  **Call shape [`ncmpi_def_var`](../../docs/core_catalog/bindings/document.lm2#L78970):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
  ```

  **C implementation:** [variable.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-24)

  Source: [pnetcdf.h.in:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-814) · [LMX adapter: document.lm2:78954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78954) · [pnetcdf.m4:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ddb1e0d510fe79c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L82138)

  **Call shape [`ncmpi_inq_var`](../../docs/core_catalog/bindings/document.lm2#L82138):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  **C implementation:** [variable.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-311)

  Source: [pnetcdf.h.in:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-875) · [LMX adapter: document.lm2:82124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82124) · [variable.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85dd51e689f17e90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L78997)

  **Call shape [`ncmpi_inq_varid`](../../docs/core_catalog/bindings/document.lm2#L78997):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varid(input_ncid input_name input_varidp)
  ```

  **C implementation:** [variable.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-289)

  Source: [pnetcdf.h.in:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-879) · [LMX adapter: document.lm2:78988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78988) · [variable.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8896a1fa5c62cfff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L82088)

  **Call shape [`ncmpi_inq_varname`](../../docs/core_catalog/bindings/document.lm2#L82088):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varname(input_ncid input_varid input_name)
  ```

  **C implementation:** [variable.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-345)

  Source: [pnetcdf.h.in:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-882) · [LMX adapter: document.lm2:82080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82080) · [variable.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-342)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_98a0a6e0c507d8c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L88675)

  **Call shape [`ncmpi_inq_varnatts`](../../docs/core_catalog/bindings/document.lm2#L88675):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varnatts(input_ncid input_varid input_nattsp)
  ```

  **C implementation:** [variable.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-463)

  Source: [pnetcdf.h.in:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-894) · [LMX adapter: document.lm2:88667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88667) · [variable.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a6567e217ce48677).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L88687)

  **Call shape [`ncmpi_inq_varndims`](../../docs/core_catalog/bindings/document.lm2#L88687):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varndims(input_ncid input_varid input_ndimsp)
  ```

  **C implementation:** [variable.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-404)

  Source: [pnetcdf.h.in:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-888) · [LMX adapter: document.lm2:88679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88679) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0fbac260f3f9b604).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L93681)

  **Call shape [`ncmpi_inq_vartype`](../../docs/core_catalog/bindings/document.lm2#L93681):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_vartype(input_ncid input_varid input_xtypep)
  ```

  **C implementation:** [variable.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-372)

  Source: [pnetcdf.h.in:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-885) · [LMX adapter: document.lm2:93673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93673) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_12b108fcce8b74a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L79115)

  **Call shape [`ncmpi_rename_var`](../../docs/core_catalog/bindings/document.lm2#L79115):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_var(input_ncid input_varid input_name)
  ```

  **C implementation:** [variable.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-603)

  Source: [pnetcdf.h.in:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-821) · [LMX adapter: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79099) · [variable.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00f17b2dec580ede).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

<a id="example-capi_f5aee3a7923cf9c6"></a>
#### LMX example · `nc_inq_varid`

Look up `missing_variable` in an open, empty NetCDF dataset. Supply a C string and a slot for the identifier.

```lm2
MissingVariable:
    dataset :int
    const: name :@char
    variableId :@int
    return: int
    run:
        return: document\netcdf\netcdf\nc_inq_varid(dataset name variableId)
```

Code `NC_ENOTVAR` (−49) indicates an absent name. Read the identifier only on success.

[`nc_inq_varid`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f5aee3a7923cf9c6) · [Reference inputs](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2#L60) · [Call check](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2#L75)

**Practical examples**

- [Store measurements in classic netCDF](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#scenario-more_data_netcdf_values)

<a id="example-capi_8896a1fa5c62cfff"></a>
#### LMX example · `ncmpi_inq_varid`

Open an empty PnetCDF dataset in one MPI process with `MPI_COMM_SELF`. Request `missing_variable` and provide an output field for its identifier.

```lm2
ParallelLookup:
    dataset :int
    const: name :@char
    variableId :@int
    return: int
    run:
        return: document\netcdf\pnetcdf\ncmpi_inq_varid(dataset name variableId)
```

Code −49 means `NC_ENOTVAR`. Select an existing variable name before reading data.

[`ncmpi_inq_varid`](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8896a1fa5c62cfff) · [Reference inputs](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2#L72)

**Practical examples**

- [Perform collective PnetCDF I/O](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#scenario-more_data_pnetcdf_collective)

### Layout, fill and filters

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `nparams`, `id`, `params`, `filterids`, `nfilters`, `size`, `nelems`, `preemption` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `no_fill`, `fill_value`, `chunksizesp`, `storage`, `shuffle`, `deflate`, `deflate_level`, `endian` | Storage layout/chunk dimensions, fill, filters, byte order and quantization. Fill_value has the variable’s datatype. |

- [`document\netcdf\NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L75502)

  No-op for filter inquiry. Reports zero filters.

  **Result:** ::NC_NOERR No error.

  **Call shape [`NC_NOOP_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L75502):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  **C implementation:** [dnotnc4.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-122)

  Source: [dnotnc4.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-110) · [netcdf_dispatch.h.in:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-192) · [LMX adapter: document.lm2:75490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_855542a0a7d4e68e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L75671)

  No-op for filter info inquiry. Always returns NC_ENOFILTER.

  **Result:** ::NC_ENOFILTER No filter defined.

  **Call shape [`NC_NOOP_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L75671):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  **C implementation:** [dnotnc4.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-141)

  Source: [dnotnc4.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-128) · [netcdf_dispatch.h.in:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-193) · [LMX adapter: document.lm2:75657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75657)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1b166bce154036a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L74716)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L74716):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_chunking(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-527)

  Source: [dnotnc4.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-515) · [netcdf_dispatch.h.in:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-216) · [LMX adapter: document.lm2:74705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f6e0e3f51e5678df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L69716)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L69716):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_deflate(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-493)

  Source: [dnotnc4.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-480) · [netcdf_dispatch.h.in:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-214) · [LMX adapter: document.lm2:69705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72097f93d3f1d6c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L69669)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L69669):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_endian(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-544)

  Source: [dnotnc4.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-533) · [netcdf_dispatch.h.in:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-217) · [LMX adapter: document.lm2:69660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69660)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_53ac984006016a4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L75715)

  These functions are for dispatch layers that don't implement the enhanced model. They return NC_ENOTNC4.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

  **Call shape [`NC_NOTNC4_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L75715):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_filter(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Not implemented in some dispatch tables

  </details>

  **C implementation:** [dnotnc4.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-70)

  Source: [dnotnc4.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-57) · [netcdf_dispatch.h.in:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-186) · [LMX adapter: document.lm2:75701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75701)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b7ad7bba2cd8b6f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L69678)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L69678):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_fletcher32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-510)

  Source: [dnotnc4.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-499) · [netcdf_dispatch.h.in:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-215) · [LMX adapter: document.lm2:69660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69660)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72b8729ee81e3a99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L69701)

  Not implemented in some dispatch tables

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

  **Call shape [`NC_NOTNC4_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L69701):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-34)

  Source: [dnotnc4.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-22) · [netcdf_dispatch.h.in:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-232) · [LMX adapter: document.lm2:69691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69691)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c844d6239b7445c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L75512)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape [`NC_NOTNC4_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L75512):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  **C implementation:** [dnotnc4.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-87)

  Source: [dnotnc4.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-75) · [netcdf_dispatch.h.in:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-190) · [LMX adapter: document.lm2:75490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f0a90662feade137).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L75682)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape [`NC_NOTNC4_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L75682):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  **C implementation:** [dnotnc4.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-105)

  Source: [dnotnc4.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-92) · [netcdf_dispatch.h.in:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-191) · [LMX adapter: document.lm2:75657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75657)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7121ac3c167f796c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L75199)

  Not implemented in some dispatch tables

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

  **Call shape [`NC_NOTNC4_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L75199):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-51)

  Source: [dnotnc4.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-39) · [netcdf_dispatch.h.in:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-233) · [LMX adapter: document.lm2:75188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_44e006f847da6eb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75630)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75630):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_set_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-455)

  Source: [dnotnc4.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-442) · [netcdf_dispatch.h.in:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-218) · [LMX adapter: document.lm2:75617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75617)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_653cf386f607aa5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L69687)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L69687):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_var_par_access(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-560)

  Source: [dnotnc4.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-549) · [netcdf_dispatch.h.in:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-220) · [LMX adapter: document.lm2:69660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69660)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1239948be6926fa9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L74761)

  Not allowed for classic model access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L74761):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_var_fill(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dreadonly.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-133)

  Source: [dreadonly.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-121) · [netcdf_dispatch.h.in:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-170) · [LMX adapter: document.lm2:74750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_349173e1120e5b38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L69849)

  This will copy a variable that is an array of primitive type and its attributes from one file to another, assuming dimensions in the output file are already defined and have same dimension IDs and length. However it doesn't work for copying netCDF-4 variables of type string or a user-defined type.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_copy_var`](../../docs/core_catalog/bindings/document.lm2#L69849):**

  ```lm2
  document\netcdf\netcdf\nc_copy_var(input_ncid_in input_varid input_ncid_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function works even if the files are different formats,
  (for example, one netcdf classic, the other netcdf-4).

  If you're copying into a classic-model file, from a netcdf-4 file,
  you must be copying a variable of one of the six classic-model
  types, and similarly for the attributes.

  For large netCDF-3 files, this can be a very inefficient way to
  copy data from one file to another, because adding a new variable
  to the target file may require more space in the header and thus
  result in moving data for other variables in the target file. This
  is not a problem for netCDF-4 files, which support efficient
  addition of variables without moving data for other variables.

  </details>

  **C implementation:** [dcopy.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=en#line-282)

  Source: [dcopy.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=en#line-253) · [netcdf.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1271) · [LMX adapter: document.lm2:69838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69838)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d82a0b4864b355a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L75751)

  Turn on blosc for a variable.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_def_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L75751):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_blosc(input_ncid input_varid input_subcompressor input_level input_blocksize input_addshuffle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 4.9.0

  </details>

  **C implementation:** [dfilter.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-390)

  Source: [dfilter.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-374) · [netcdf_filter.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-110) · [LMX adapter: document.lm2:75738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b09f7ce46d6e96a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L69910)

  Functions for accessing standardized filters

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_def_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L69910):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_bzip2(input_ncid input_varid input_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Turn on bzip2 compression for a variable.

  since: 4.9.0

  </details>

  **C implementation:** [dfilter.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-238)

  Source: [dfilter.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-224) · [netcdf_filter.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-101) · [LMX adapter: document.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9ead0530927b2205).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L74745)

  Define chunking for a variable. This must be done after nc_def_var and before nc_enddef.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ID.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ELATEDEF This variable has already been the subject of
  a nc_enddef call. In netCDF-4 files nc_enddef will be called
  automatically for any data read or write. Once nc_enddef has been
  called after the nc_def_var call for a variable, it is impossible
  to set the chunking for that variable.
  ::NC_ENOTINDEFINE Not in define mode.

  This is returned for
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

  **Call shape [`nc_def_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L74745):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_chunking(input_ncid input_varid input_storage input_chunksizesp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Define storage and, if chunked storage is used, chunking parameters
  for a variable

  The storage may be set to NC_CONTIGUOUS, NC_COMPACT, or NC_CHUNKED.

  Contiguous storage means the variable is stored as one block of
  data in the file. This is the default storage.

  Compact storage means the variable is stored in the header record
  of the file. This can have large performance benefits on HPC system
  running many processors. Compact storage is only available for
  variables whose data are 64 KB or less. Attempting to turn on
  compact storage for a variable that is too large will result in the
  ::NC_EVARSIZE error.

  Chunked storage means the data are stored as chunks, of
  user-configurable size. Chunked storage is required for variable
  with one or more unlimited dimensions, or variable which use
  compression, or any other filter.

  The total size of a chunk must be less than 4 GiB. That is, the
  product of all chunksizes and the size of the data (or the size of
  nc_vlen_t for VLEN types) must be less than 4 GiB.

  This function may only be called after the variable is defined, but
  before nc_enddef is called. Once the chunking parameters are set for a
  variable, they cannot be changed.

  nc_def_var_chunking_example Example

  In this example from libsrc4/tst_vars2.c, chunksizes are set with
  nc_var_def_chunking, and checked with nc_var_inq_chunking.

  note: Scalar variables may have a storage of NC_CONTIGUOUS or
  NC_COMPACT. Attempts to set chunking on a scalar variable will
  cause ::NC_EINVAL to be returned. Only non-scalar variables can
  have chunking.

  </details>

  **C implementation:** [dvar.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-732)

  Source: [dvar.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-620) · [netcdf.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-987) · [LMX adapter: document.lm2:74720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74720)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_00e531642dc6ec99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70005)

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

  **Call shape [`nc_def_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L70005):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_deflate(input_ncid input_varid input_shuffle input_deflate input_deflate_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the zlib compression and shuffle settings for a variable in an
  netCDF/HDF5 file.

  This function must be called after nc_def_var and before nc_enddef
  or any functions which writes data to the file.

  Deflation and shuffle are only available for HDF5 files. Attempting
  to set them on non-HDF5 files will return ::NC_ENOTNC4.

  Deflation and shuffle require chunked data. If this function is
  called on a variable with contiguous data, then the data is changed
  to chunked data, with default chunksizes. Use nc_def_var_chunking()
  to tune performance with user-defined chunksizes.

  If this function is called on a scalar variable, ::NC_EINVAL is
  returned. Only chunked variables may use filters.

  Zlib compression cannot be used with szip compression. If this
  function is called on a variable which already has szip compression
  turned on, ::NC_EINVAL is returned.

  nc_def_var_deflate_example Example

  Here is an example from /examples/C/simple_xy_nc4_wr.c using
  nc_def_var_deflate to create a variable and then turn on the shuffle
  filter and compression.

  note: Parallel I/O reads work with compressed data. Parallel I/O
  writes work with compressed data in netcdf-c-4.7.4 and later
  releases, using hdf5-1.10.3 and later releases. Using the zlib,
  shuffle (or any other) filter requires that collective access be
  used with the variable. Turning on deflate and/or shuffle for a
  variable in a file opened for parallel I/O will automatically
  switch the access for that variable to collective access.

  note: The HDF5 manual has this to say about shuffle:

  The shuffle filter de-interlaces a block of data by reordering
  the bytes. All the bytes from one consistent byte position of
  each data element are placed together in one block; all bytes
  from a second consistent byte position of each data element are
  placed together a second block; etc. For example, given three
  data elements of a 4-byte datatype stored as 012301230123,
  shuffling will re-order data as 000111222333. This can be a
  valuable step in an effective compression algorithm because the
  bytes in each byte position are often closely related to each
  other and putting them together can increase the compression
  ratio.

  As implied above, the primary value of the shuffle filter lies
  in its coordinated use with a compression filter; it does not
  provide data compression when used alone. When the shuffle
  filter is applied to a dataset immediately prior to the use of a
  compression filter, the compression ratio achieved is often
  superior to that achieved by the use of a compression filter
  without the shuffle filter.

  note: The shuffle and deflate flags are ambiguous.

  In most cases, if the shuffle or deflate flag is zero, then it is interpreted
  to mean that shuffle or deflate should not be set. However, if the variable
  already has shuffle or deflate turned on, then it is unclear if a flag
  value of zero means leave the state as it is, or if it means
  that it should be turned off. Since currently no other filters can be
  disabled, it is assumed here that a zero value means to leave the
  state as it is.

  </details>

  **C implementation:** [dvar.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-463)

  Source: [dvar.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-326) · [netcdf.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-959) · [LMX adapter: document.lm2:69985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69985)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c58eea15c9cc8d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L69880)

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

  **Call shape [`nc_def_var_endian`](../../docs/core_catalog/bindings/document.lm2#L69880):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_endian(input_ncid input_varid input_endian)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Define endianness of a variable.

  With this function the endianness (i.e. order of bytes in integers) can
  be changed on a per-variable basis. By default, the endianness is the
  same as the default endianness of the platform. But with
  nc_def_var_endianness the endianness can be explicitly set for a
  variable.

  Warning: this function is only defined if the type of the variable
  is an atomic integer or float type.

  This function may only be called after the variable is defined, but
  before nc_enddef is called.

  nc_def_var_endian_example Example

  In this example from libsrc4/tst_vars2.c, a variable is created, and
  the endianness set to ::NC_ENDIAN_BIG.

  </details>

  **C implementation:** [dvar.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-810)

  Source: [dvar.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-741) · [netcdf.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1005) · [LMX adapter: document.lm2:69865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69865)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8c239c93b87a15a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L74783)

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

  **Call shape [`nc_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L74783):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the fill value for a variable.

  nc_def_var_fill_example Example

  In this example from libsrc4/tst_vars.c, a variable is defined, and
  the fill mode turned off. Then nc_inq_fill() is used to check that
  the setting is correct. Then some data are written to the
  variable. Since the data that are written do not cover the full
  extent of the variable, the missing values will just be random. If
  fill value mode was turned on, the missing values would get the
  fill value.

  note: For netCDF classic, 64-bit offset, and CDF5 formats, it is
  allowed (but not good practice) to set the fill value after data
  have been written to the variable. In this case, unless the
  variable has been completely specified (without gaps in the data),
  any existing filled values will not be recognized as fill values by
  applications reading the data. Best practice is to set the fill
  value after the variable has been defined, but before any data have
  been written to that variable. In NetCDF-4 files, this is enforced
  by the HDF5 library. For netCDF-4 files, an error is returned if
  the user attempts to set the fill value after writing data to the
  variable.

  </details>

  **C implementation:** [dvar.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-311)

  Source: [dvar.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-229) · [netcdf.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-996) · [LMX adapter: document.lm2:74765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74765)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_362115b1a5bbb586).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L75733)

  Define a filter for a variable

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Variable must be chunked.
  ::NC_EBADID Bad ID.

  **Call shape [`nc_def_var_filter`](../../docs/core_catalog/bindings/document.lm2#L75733):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_filter(input_ncid input_varid input_id input_nparams input_parms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Define a new variable filter
  Assumes HDF5 format using unsigned ints.
  Only variables with chunked storage can use filters.

  </details>

  **C implementation:** [dfilter.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-126)

  Source: [dfilter.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-108) · [netcdf.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1013) · [LMX adapter: document.lm2:75719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75719)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c1bf7a7826c9acf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L69896)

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

  **Call shape [`nc_def_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L69896):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_fletcher32(input_ncid input_varid input_fletcher32)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set checksum for a var.

  This function must be called after nc_def_var and before nc_enddef
  or any functions which writes data to the file.

  Checksums require chunked data. If this function is called on a
  variable with contiguous data, then the data is changed to chunked
  data, with default chunksizes. Use nc_def_var_chunking() to tune
  performance with user-defined chunksizes.

  note: Parallel I/O reads work with fletcher32 encoded
  data. Parallel I/O writes work with fletcher32 in netcdf-c-4.7.4
  and later releases, using hdf5-1.10.2 and later releases. Using the
  fletcher32 (or any) filter requires that collective access be used
  with the variable. Turning on fletcher32 for a variable in a file
  opened for parallel I/O will automatically switch the access for
  that variable to collective access.

  </details>

  **C implementation:** [dvar.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-612)

  Source: [dvar.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-574) · [netcdf.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-978) · [LMX adapter: document.lm2:69884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e621a9a185d11660).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L69981)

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

  **Call shape [`nc_def_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L69981):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_quantize(input_ncid input_varid input_quantize_mode input_nsd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Turn on quantization for a variable.

  The data are quantized by setting unneeded bits to zeros or ones
  so that they may compress well. BitGroom sets bits alternately to 1/0,
  while BitRound and Granular BitRound (GBR) round (more) bits to zeros
  Quantization is lossy (data are irretrievably altered), and it
  improves the compression ratio provided by a subsequent lossless
  compression filter. Quantization alone will not reduce the data size.
  Lossless compression like zlib must also be used (see nc_def_var_deflate()).

  Producers of large datasets may find that using quantize with
  compression will result in significant improvement in the final data
  size.

  A notable feature of all the quantization algorithms is data remain
  in IEEE754 format afterwards. Therefore quantization algorithms do
  nothing when data are read.

  Quantization is only available for variables of type NC_FLOAT or
  NC_DOUBLE. Attempts to set quantization for other variable
  types return an error (NC_EINVAL).

  Variables that use quantize will have added an attribute with name
  NC_QUANTIZE_[ALGORITHM_NAME]_ATT_NAME, which will contain the
  number of significant digits. Users should not delete or change this
  attribute. This is the only record that quantize has been applied
  to the data.

  Quantization is not applied to values equal to the value of the
  _FillValue attribute, if any. If the _FillValue attribute is not
  set, then quantization is not applied to values matching the
  default fill value.

  Quantization may be applied to scalar variables.

  When type conversion takes place during a write, then it occurs
  before quantization is applied. For example, if nc_put_var_double()
  is called on a variable of type NC_FLOAT, which has quantize
  turned on, then the data are first converted from double to float,
  then quantization is applied to the float values.

  As with the deflate settings, quantize settings may only be
  modified before the first call to nc_enddef(). Once nc_enddef() is
  called for the file, quantize settings for any variable in the file
  may not be changed.

  Use of quantization is fully backwards compatible with existing
  versions and packages that can read compressed netCDF data. A
  variable which has been quantized is readable to older versions of
  the netCDF libraries, and to netCDF-Java.

  For more information about quantization and the BitGroom filter,
  see `quantize`.

  note: Users new to quantization should start with Granular Bit
  Round, which results in the best compression. The Bit Groom
  algorithm is not as effective when compressing, but is faster than
  Granular Bit Round. The Bit Round algorithm accepts a number of
  bits to maintain, rather than a number of decimal digits, and is
  provided for users who are already performing some bit-based
  quantization, and wish to turn this task over to the netCDF
  library.

  since: 4.9.0

  </details>

  **C implementation:** [dvar.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-563)

  Source: [dvar.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-471) · [netcdf.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-949) · [LMX adapter: document.lm2:69962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69962)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_161b8e5f04a4fa21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L69942)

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

  **Call shape [`nc_def_var_szip`](../../docs/core_catalog/bindings/document.lm2#L69942):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_szip(input_ncid input_varid input_options_mask input_pixels_per_block)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set szip compression settings on a variable. Szip is an
  implementation of the extended-Rice lossless compression algorithm;
  it is reported to provide fast and effective compression. Szip is
  only available to netCDF if HDF5 was built with szip support.

  SZIP compression cannot be applied to variables with any
  user-defined type.

  If zlib compression has already be turned on for a variable, then
  this function will return ::NC_EINVAL.

  To learn the szip settings for a variable, use nc_inq_var_szip().

  note: The options_mask parameter may be either ::NC_SZIP_EC (entropy
  coding) or ::NC_SZIP_NN (nearest neighbor):
  * The entropy coding method is best suited for data that has been
  processed. The EC method works best for small numbers.
  * The nearest neighbor coding method preprocesses the data then the
  applies EC method as above.

  For more information about HDF5 and szip, see
  https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetSzip
  and
  https://support.hdfgroup.org/doc_resource/SZIP/index.html.

  since: 4.0.0

  </details>

  **C implementation:** [dvar.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-868)

  Source: [dvar.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-818) · [netcdf.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-970) · [LMX adapter: document.lm2:69926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_40c8e1c80552f50c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L69922)

  Note use of 'zstandard' instead of 'zstd'

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_def_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L69922):**

  ```lm2
  document\netcdf\netcdf\nc_def_var_zstandard(input_ncid input_varid input_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Turn on Zstandard compression for a variable.

  since: 4.9.0

  </details>

  **C implementation:** [dfilter.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-310)

  Source: [dfilter.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-293) · [netcdf_filter.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-106) · [LMX adapter: document.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eb7561ffadab822d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L76057)

  Are two types equal?

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer. This
  will occur if either of the types have not been committed to the file
  (with an nc_enddef()).

  **Call shape [`nc_inq_type_equal`](../../docs/core_catalog/bindings/document.lm2#L76057):**

  ```lm2
  document\netcdf\netcdf\nc_inq_type_equal(input_ncid1 input_typeid1 input_ncid2 input_typeid2 input_equal)
  ```

  **C implementation:** [dtype.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-69)

  Source: [dtype.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdtype.c&lang=en#line-42) · [netcdf.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-715) · [LMX adapter: document.lm2:76039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1eb69ffc8bc03653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L75329)

  Learn whether Blosc compression is on for a variable, and, if so, the settings.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_blosc`](../../docs/core_catalog/bindings/document.lm2#L75329):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_blosc(input_ncid input_varid input_hasfilterp input_subcompressorp input_levelp input_blocksizep input_addshufflep)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 4.9.0

  </details>

  **C implementation:** [dfilter.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-442)

  Source: [dfilter.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-419) · [netcdf_filter.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-111) · [LMX adapter: document.lm2:75312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2f6269c497998aeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L75215)

  Learn whether bzip2 compression is on for a variable, and, if so, the level setting.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_bzip2`](../../docs/core_catalog/bindings/document.lm2#L75215):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_bzip2(input_ncid input_varid input_hasfilterp input_levelp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 4.9.0

  </details>

  **C implementation:** [dfilter.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-271)

  Source: [dfilter.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-254) · [netcdf_filter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-104) · [LMX adapter: document.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5483fdcc1e1f077c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75307)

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

  **Call shape [`nc_inq_var_chunking`](../../docs/core_catalog/bindings/document.lm2#L75307):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_chunking(input_ncid input_varid input_storagep input_chunksizesp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_inq_var_chunking_example Example

  </details>

  **C implementation:** [dvarinq.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-466)

  Source: [dvarinq.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-404) · [netcdf.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-992) · [LMX adapter: document.lm2:75291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ab8a83265040399).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L75286)

  Find out compression settings of a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_deflate`](../../docs/core_catalog/bindings/document.lm2#L75286):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_deflate(input_ncid input_varid input_shufflep input_deflatep input_deflate_levelp)
  ```

  **C implementation:** [dvarinq.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-295)

  Source: [dvarinq.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-258) · [netcdf.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-965) · [LMX adapter: document.lm2:75269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75269)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4962ac6426ecf82f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L75104)

  Learn about the endianness of a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_endian`](../../docs/core_catalog/bindings/document.lm2#L75104):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_endian(input_ncid input_varid input_endianp)
  ```

  **C implementation:** [dvarinq.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-583)

  Source: [dvarinq.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-561) · [netcdf.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1009) · [LMX adapter: document.lm2:75090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75090)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b3efe86c7cca5d43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75183)

  Inq fill value setting for a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L75183):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_fill(input_ncid input_varid input_no_fill input_fill_valuep)
  ```

  **C implementation:** [dvarinq.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-502)

  Source: [dvarinq.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-478) · [netcdf.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1001) · [LMX adapter: document.lm2:75169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75169)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e0465e3ca14fbd46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L75584)

  Learn about the first filter on a variable

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_filter`](../../docs/core_catalog/bindings/document.lm2#L75584):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter(input_ncid input_varid input_idp input_nparams input_params)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the first filter (if any) associated with a variable.
  Assumes HDF5 format using unsigned int.

  </details>

  **C implementation:** [dfilter.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-167)

  Source: [dfilter.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-139) · [netcdf.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1017) · [LMX adapter: document.lm2:75566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75566)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7d52961a8446bde3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L75525)

  As is usual, it is expected that this will be called twice: once to get the number of filters, and then a second time to read the ids

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_EINVAL Invalid arguments

  **Call shape [`nc_inq_var_filter_ids`](../../docs/core_catalog/bindings/document.lm2#L75525):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the set of filters (if any) associated with a variable.
  Assumes HDF5 format using unsigned ints.

  </details>

  **C implementation:** [dfilter.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-59)

  Source: [dfilter.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-39) · [netcdf_filter.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-84) · [LMX adapter: document.lm2:75490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_98525674d546605c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L75696)

  Learn about the filter with specified id wrt a variable

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ENOFILTER Specified filter not defined for this variable.

  **Call shape [`nc_inq_var_filter_info`](../../docs/core_catalog/bindings/document.lm2#L75696):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the param info about filter (if any)
  associated with a variable and with specified id.
  Assumes HDF5 format using unsigned ints.

  </details>

  **C implementation:** [dfilter.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-95)

  Source: [dfilter.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-71) · [netcdf_filter.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-88) · [LMX adapter: document.lm2:75657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75657)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e797dd2c9b42b6b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L75121)

  Inquire about fletcher32 checksum for a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_var_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L75121):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_fletcher32(input_ncid input_varid input_fletcher32p)
  ```

  **C implementation:** [dvarinq.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-378)

  Source: [dvarinq.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-357) · [netcdf.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-983) · [LMX adapter: document.lm2:75108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_25fcc724a31ca07e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L75264)

  Find out quantization settings of a var.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_quantize`](../../docs/core_catalog/bindings/document.lm2#L75264):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_quantize(input_ncid input_varid input_quantize_modep input_nsdp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 4.9.0

  </details>

  **C implementation:** [dvarinq.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-546)

  Source: [dvarinq.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-530) · [netcdf.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-955) · [LMX adapter: document.lm2:75252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75252)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e1e778d135fb414).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L75248)

  Find out szip settings of a var.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_EFILTER Filter error.

  **Call shape [`nc_inq_var_szip`](../../docs/core_catalog/bindings/document.lm2#L75248):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_szip(input_ncid input_varid input_options_maskp input_pixels_per_blockp)
  ```

  **C implementation:** [dvarinq.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-733)

  Source: [dvarinq.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-687) · [netcdf.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-974) · [LMX adapter: document.lm2:75231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75231)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4ef6730158b17e47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L75227)

  Learn whether Zstandard compression is on for a variable, and, if so, the level setting.

  **Result:** 0 for success, error code otherwise.

  **Call shape [`nc_inq_var_zstandard`](../../docs/core_catalog/bindings/document.lm2#L75227):**

  ```lm2
  document\netcdf\netcdf\nc_inq_var_zstandard(input_ncid input_varid input_hasfilterp input_levelp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 4.9.0

  </details>

  **C implementation:** [dfilter.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-348)

  Source: [dfilter.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-331) · [netcdf_filter.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-108) · [LMX adapter: document.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_33e3755842542838).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75652)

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

  **Call shape [`nc_set_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75652):**

  ```lm2
  document\netcdf\netcdf\nc_set_var_chunk_cache(input_ncid input_varid input_size input_nelems input_preemption)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Change the cache settings for a chunked variable. This function allows
  users to control the amount of memory used in the per-variable chunk
  cache at the HDF5 level. Changing the chunk cache only has effect
  until the file is closed. Once re-opened, the variable chunk cache
  returns to its default value.

  Current cache settings for each var may be obtained with
  nc_get_var_chunk_cache().

  Default values for these settings may be changed for the whole file
  with nc_set_chunk_cache().

  nc_def_var_chunk_cache_example Example

  In this example from nc_test4/tst_coords.c, a variable is defined, and
  the chunk cache settings are changed for that variable.

  </details>

  **C implementation:** [dvar.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1398)

  Source: [dvar.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1335) · [netcdf.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1038) · [LMX adapter: document.lm2:75634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75634)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da8bfe0e26c036f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L69958)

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

  **Call shape [`nc_var_par_access`](../../docs/core_catalog/bindings/document.lm2#L69958):**

  ```lm2
  document\netcdf\netcdf\nc_var_par_access(input_ncid input_varid input_par_access)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_var_par_access_example Example

  Here is an example from examples/C/parallel_vara.c which changes
  the parallel access of a variable and then writes to it.

  </details>

  **C implementation:** [dparallel.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-381)

  Source: [dparallel.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-292) · [netcdf_par.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=en#line-44) · [LMX adapter: document.lm2:69946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_611929f078aaa144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L80321)

  **Call shape [`ncmpi_def_var_fill`](../../docs/core_catalog/bindings/document.lm2#L80321):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  **C implementation:** [variable.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-241)

  Source: [pnetcdf.h.in:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-801) · [LMX adapter: document.lm2:80311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80311) · [variable.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_98ad0ab0d042adb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L79082)

  this API is collective and can only be called in collective data mode

  **Call shape [`ncmpi_fill_var_rec`](../../docs/core_catalog/bindings/document.lm2#L79082):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_fill_var_rec(input_ncid input_varid input_recno)
  ```

  **C implementation:** [variable.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-541)

  Source: [variable.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-539) · [pnetcdf.h.in:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-804) · [LMX adapter: document.lm2:79073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79073)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2135a21b4726326f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L94163)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_num_fix_vars`](../../docs/core_catalog/bindings/document.lm2#L94163):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_num_fix_vars(input_ncid input_nvarsp)
  ```

  <a id="worked-capi_9390036dd809a723"></a>
  **LMX example · `ncmpi_inq_num_fix_vars`**

  Check whether `ncmpi_inq_num_fix_vars` succeeded.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_inq_num_fix_vars(ncid nvarsp)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [file.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2309)

  Source: [file.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2307) · [pnetcdf.h.in:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-854) · [LMX adapter: document.lm2:94155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9390036dd809a723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L94170)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_num_rec_vars`](../../docs/core_catalog/bindings/document.lm2#L94170):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_num_rec_vars(input_ncid input_nvarsp)
  ```

  **C implementation:** [file.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2347)

  Source: [file.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2345) · [pnetcdf.h.in:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-851) · [LMX adapter: document.lm2:94155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4c81b34e7c4b67b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L89028)

  **Call shape [`ncmpi_inq_var_fill`](../../docs/core_catalog/bindings/document.lm2#L89028):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_var_fill(input_ncid input_varid input_no_fill input_fill_value)
  ```

  **C implementation:** [variable.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-513)

  Source: [pnetcdf.h.in:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-927) · [LMX adapter: document.lm2:89018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89018) · [variable.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2bce5e1237e23352).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L81992)

  **Call shape [`ncmpi_inq_varoffset`](../../docs/core_catalog/bindings/document.lm2#L81992):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_varoffset(input_ncid input_varid input_offset)
  ```

  **C implementation:** [variable.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-486)

  Source: [pnetcdf.h.in:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-897) · [LMX adapter: document.lm2:81984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81984) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58cbecb9e00a8ee3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncvardef`](../../docs/core_catalog/bindings/document.lm2#L70690)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvardef`](../../docs/core_catalog/bindings/document.lm2#L70690):**

  ```lm2
  document\netcdf\netcdf\ncvardef(input_ncid input_name input_xtype input_ndims input_dimidsp)
  ```

  **C implementation:** [dv2i.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-856)

  Source: [dv2i.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-840) · [netcdf.h:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2104) · [LMX adapter: document.lm2:70676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70676)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecce0d206bc512e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarid`](../../docs/core_catalog/bindings/document.lm2#L70625)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvarid`](../../docs/core_catalog/bindings/document.lm2#L70625):**

  ```lm2
  document\netcdf\netcdf\ncvarid(input_ncid input_name)
  ```

  **C implementation:** [dv2i.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-887)

  Source: [dv2i.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-874) · [netcdf.h:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2108) · [LMX adapter: document.lm2:70610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70610)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a2be2aa83bb08293).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
