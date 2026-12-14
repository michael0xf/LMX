# Reading variables — 1

Reading variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69552) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78687) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-read"></a>
## Reading variables

The family selects the read region: var reads a whole variable, var1 one element, vara a rectangular block, vars a strided block, and varm a block with a memory mapping. A type suffix selects the result representation.

### Multiple variables or regions

varn describes multiple rectangular regions, vard uses an MPI datatype, and mget/mput process multiple variables.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `starts`, `counts`, `num` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype`, `filetype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L79055)

  Begin {put,get}_vard

  **Call shape [`ncmpi_get_vard`](../../docs/core_catalog/bindings/document.lm2#L79055):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vard(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  <a id="worked-capi_f2348fdc9e63b128"></a>
  **LMX example · `ncmpi_get_vard`**

  Check whether `ncmpi_get_vard` succeeded.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_get_vard(ncid varid filetype ip bufcount buftype)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:2325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2325) · [LMX adapter: document.lm2:79037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79037) · [pnetcdf.h.in:2327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2327) · [LMX adapter: document.lm2:79037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79037)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f2348fdc9e63b128).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L79068)

  **Call shape [`ncmpi_get_vard_all`](../../docs/core_catalog/bindings/document.lm2#L79068):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vard_all(input_ncid input_varid input_filetype input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2330) · [LMX adapter: document.lm2:79037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79037) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ae3d0e201e628dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L80502)

  **Call shape [`ncmpi_get_varn`](../../docs/core_catalog/bindings/document.lm2#L80502):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2089) · [LMX adapter: document.lm2:80482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80482) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_afb0539728a356a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L80518)

  **Call shape [`ncmpi_get_varn_all`](../../docs/core_catalog/bindings/document.lm2#L80518):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_all(input_ncid input_varid input_num input_starts input_counts input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2093) · [LMX adapter: document.lm2:80482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80482) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8cd48eea3895bfb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81383)

  **Call shape [`ncmpi_get_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81383):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2256) · [LMX adapter: document.lm2:81369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81369) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3da64b594d1f8ccf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L81395)

  **Call shape [`ncmpi_get_varn_double_all`](../../docs/core_catalog/bindings/document.lm2#L81395):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_double_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2260) · [LMX adapter: document.lm2:81369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81369) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bdeedfb42ee677ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81436)

  **Call shape [`ncmpi_get_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81436):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2247) · [LMX adapter: document.lm2:81422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81422) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ec9a18fecf0ff5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L81448)

  **Call shape [`ncmpi_get_varn_float_all`](../../docs/core_catalog/bindings/document.lm2#L81448):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_float_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2251) · [LMX adapter: document.lm2:81422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81422) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5d5858ae1d8140a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81489)

  **Call shape [`ncmpi_get_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81489):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2238) · [LMX adapter: document.lm2:81475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81475) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4eea748245024060).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L81501)

  **Call shape [`ncmpi_get_varn_int_all`](../../docs/core_catalog/bindings/document.lm2#L81501):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_int_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2242) · [LMX adapter: document.lm2:81475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81475) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_891cfcda9eafdbd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81541)

  **Call shape [`ncmpi_get_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81541):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2304) · [LMX adapter: document.lm2:81527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81527) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_26c366c73860dc62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81553)

  **Call shape [`ncmpi_get_varn_long_all`](../../docs/core_catalog/bindings/document.lm2#L81553):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_long_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2308) · [LMX adapter: document.lm2:81527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81527) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ae590a16f905af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81594)

  **Call shape [`ncmpi_get_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81594):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2265) · [LMX adapter: document.lm2:81580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81580) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7056f378fad99a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81606)

  **Call shape [`ncmpi_get_varn_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L81606):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_longlong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2269) · [LMX adapter: document.lm2:81580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81580) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_480ff2d3e62d22f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81647)

  **Call shape [`ncmpi_get_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81647):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2220) · [LMX adapter: document.lm2:81633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81633) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e5fda81dd7014681).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81659)

  **Call shape [`ncmpi_get_varn_schar_all`](../../docs/core_catalog/bindings/document.lm2#L81659):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_schar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2224) · [LMX adapter: document.lm2:81633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81633) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ab63f9c0cf12ff9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81700)

  **Call shape [`ncmpi_get_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81700):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2229) · [LMX adapter: document.lm2:81686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81686) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5877813906f62dc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L81712)

  **Call shape [`ncmpi_get_varn_short_all`](../../docs/core_catalog/bindings/document.lm2#L81712):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_short_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2233) · [LMX adapter: document.lm2:81686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81686) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8dd73d92cefd4c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81329)

  End Skip Prototypes for Fortran binding

  **Call shape [`ncmpi_get_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81329):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2208) · [LMX adapter: document.lm2:81314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81314) · [pnetcdf.h.in:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2211) · [LMX adapter: document.lm2:81314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3b2be7e0ceb2571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81341)

  **Call shape [`ncmpi_get_varn_text_all`](../../docs/core_catalog/bindings/document.lm2#L81341):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_text_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2215) · [LMX adapter: document.lm2:81314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81314) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_25f1778ec57451df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81754)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_get_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81754):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2274) · [LMX adapter: document.lm2:81739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81739) · [pnetcdf.h.in:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2277) · [LMX adapter: document.lm2:81739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81739)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_df2864906fe64074).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81766)

  **Call shape [`ncmpi_get_varn_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L81766):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uchar_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2281) · [LMX adapter: document.lm2:81739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81739) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0c8895c4320e54c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81808)

  **Call shape [`ncmpi_get_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L81808):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uint(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2295) · [LMX adapter: document.lm2:81794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81794) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c1d0fb6408822c4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81820)

  **Call shape [`ncmpi_get_varn_uint_all`](../../docs/core_catalog/bindings/document.lm2#L81820):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_uint_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2299) · [LMX adapter: document.lm2:81794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81794) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a01fadda13600ec4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81861)

  **Call shape [`ncmpi_get_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81861):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2313) · [LMX adapter: document.lm2:81847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81847) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16124ebab61a9e12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81873)

  **Call shape [`ncmpi_get_varn_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L81873):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ulonglong_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2317) · [LMX adapter: document.lm2:81847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81847) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6fbaa379e4b782f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81892)

  **Call shape [`ncmpi_get_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L81892):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2286) · [LMX adapter: document.lm2:81878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81878) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fdf24fae86416fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81904)

  **Call shape [`ncmpi_get_varn_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L81904):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varn_ushort_all(input_ncid input_varid input_num input_starts input_counts input_ip)
  ```

  Source: [pnetcdf.h.in:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2290) · [LMX adapter: document.lm2:81878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81878) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1ecb3073310e64fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L80786)

  **Call shape [`ncmpi_iget_varn`](../../docs/core_catalog/bindings/document.lm2#L80786):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3263) · [LMX adapter: document.lm2:80763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80763) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_010329751e030bbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81417)

  **Call shape [`ncmpi_iget_varn_double`](../../docs/core_catalog/bindings/document.lm2#L81417):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_double(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3359) · [LMX adapter: document.lm2:81400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81400) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_55695e2488f4e303).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81470)

  **Call shape [`ncmpi_iget_varn_float`](../../docs/core_catalog/bindings/document.lm2#L81470):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_float(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3354) · [LMX adapter: document.lm2:81453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81453) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4a58d6ebe4da9b90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81522)

  **Call shape [`ncmpi_iget_varn_int`](../../docs/core_catalog/bindings/document.lm2#L81522):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_int(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3349) · [LMX adapter: document.lm2:81506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81506) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c5ed44aac06617d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81575)

  **Call shape [`ncmpi_iget_varn_long`](../../docs/core_catalog/bindings/document.lm2#L81575):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_long(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3388) · [LMX adapter: document.lm2:81558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81558) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_165fdbda84fe6654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81628)

  **Call shape [`ncmpi_iget_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L81628):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3364) · [LMX adapter: document.lm2:81611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81611) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a78d687d4ae3b8b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81681)

  **Call shape [`ncmpi_iget_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L81681):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_schar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3339) · [LMX adapter: document.lm2:81664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81664) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec3c7ce39b1c5ef1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81734)

  **Call shape [`ncmpi_iget_varn_short`](../../docs/core_catalog/bindings/document.lm2#L81734):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_short(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3344) · [LMX adapter: document.lm2:81717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81717) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f58970224bbba885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81364)

  End Skip Prototypes for Fortran binding

  **Call shape [`ncmpi_iget_varn_text`](../../docs/core_catalog/bindings/document.lm2#L81364):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_text(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3331) · [LMX adapter: document.lm2:81346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81346) · [pnetcdf.h.in:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3334) · [LMX adapter: document.lm2:81346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81346)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db8a0c73a9703a9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81789)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iget_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L81789):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3370) · [LMX adapter: document.lm2:81771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81771) · [pnetcdf.h.in:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3373) · [LMX adapter: document.lm2:81771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_faf99d4fc477041a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L74354)

  Read one value.

  **Call shape [`nc_get_var1`](../../docs/core_catalog/bindings/document.lm2#L74354):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1(input_ncid input_varid input_indexp input_ip)
  ```

  <a id="worked-capi_a471243a43cccbbb"></a>
  **LMX example · `nc_get_var1`**

  Check whether `nc_get_var1` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_get_var1(ncid varid indexp ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-894)

  Source: [netcdf.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-909) · [LMX adapter: document.lm2:74341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74341) · [netcdf.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-911) · [LMX adapter: document.lm2:74341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74341)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a471243a43cccbbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L74388)

  **Call shape [`nc_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L74388):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_double(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-944)

  Source: [netcdf.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1333) · [LMX adapter: document.lm2:74376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74376) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_65b2ee01a98d8ba4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L74405)

  **Call shape [`nc_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L74405):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_float(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-937)

  Source: [netcdf.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1327) · [LMX adapter: document.lm2:74393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74393) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_154cbf128e3297a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L74422)

  **Call shape [`nc_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L74422):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_int(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-924)

  Source: [netcdf.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1315) · [LMX adapter: document.lm2:74410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74410) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af34312d994bb2e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L74439)

  **Call shape [`nc_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L74439):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_long(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-930)

  Source: [netcdf.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1321) · [LMX adapter: document.lm2:74427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74427) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_50a04881e8545ff4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L74456)

  **Call shape [`nc_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L74456):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_longlong(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-972)

  Source: [netcdf.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1356) · [LMX adapter: document.lm2:74444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74444) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ccade67a83b0b08e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74490)

  **Call shape [`nc_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L74490):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_schar(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-906)

  Source: [netcdf.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1300) · [LMX adapter: document.lm2:74478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74478) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_820e0204f8611fad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L74507)

  **Call shape [`nc_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L74507):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_short(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-918)

  Source: [netcdf.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1308) · [LMX adapter: document.lm2:74495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74495) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c5c05cab3bff13a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L74473)

  **Call shape [`nc_get_var1_string`](../../docs/core_catalog/bindings/document.lm2#L74473):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_string(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-986)

  Source: [netcdf.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1372) · [LMX adapter: document.lm2:74461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74461) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b76023b5b5fe675d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L74371)

  **Call shape [`nc_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L74371):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_text(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-900)

  Source: [netcdf.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1285) · [LMX adapter: document.lm2:74359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74359) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f12d93e4c42a82ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74524)

  **Call shape [`nc_get_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74524):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ubyte(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-951)

  Source: [netcdf.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1912) · [LMX adapter: document.lm2:74512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74512) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7d2b02b2a4361f1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74534)

  **Call shape [`nc_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74534):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_uchar(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-912)

  Source: [netcdf.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1292) · [LMX adapter: document.lm2:74512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74512) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dc8751494f569cee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74551)

  **Call shape [`nc_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74551):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_uint(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-965)

  Source: [netcdf.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1348) · [LMX adapter: document.lm2:74539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74539) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e681ca87d6ae1718).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74568)

  **Call shape [`nc_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74568):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ulonglong(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-979)

  Source: [netcdf.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1364) · [LMX adapter: document.lm2:74556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74556) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ea9a22701d4ad59a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74585)

  **Call shape [`nc_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74585):**

  ```lm2
  document\netcdf\netcdf\nc_get_var1_ushort(input_ncid input_varid input_indexp input_ip)
  ```

  **C implementation:** [dvarget.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-958)

  Source: [netcdf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1340) · [LMX adapter: document.lm2:74573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74573) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_28509043defc9c5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L82899)

  **Call shape [`ncmpi_get_var1`](../../docs/core_catalog/bindings/document.lm2#L82899):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1127) · [LMX adapter: document.lm2:82882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82882) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9aa616035240f632).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L82912)

  **Call shape [`ncmpi_get_var1_all`](../../docs/core_catalog/bindings/document.lm2#L82912):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_all(input_ncid input_varid input_start input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1130) · [LMX adapter: document.lm2:82882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82882) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fdca5d4a07d12fc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88067)

  **Call shape [`ncmpi_get_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88067):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_double(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1169) · [LMX adapter: document.lm2:88056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88056) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_922cc24a1a079d36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88076)

  **Call shape [`ncmpi_get_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L88076):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_double_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1172) · [LMX adapter: document.lm2:88056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88056) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_872ef64ca00bc9d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88111)

  **Call shape [`ncmpi_get_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88111):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_float(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1162) · [LMX adapter: document.lm2:88100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88100) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_394dae5b4f3aec41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88120)

  **Call shape [`ncmpi_get_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L88120):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_float_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1165) · [LMX adapter: document.lm2:88100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88100) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd1e28ed75830c5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88155)

  **Call shape [`ncmpi_get_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88155):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_int(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1155) · [LMX adapter: document.lm2:88144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88144) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_57858b6eae7dabff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88164)

  **Call shape [`ncmpi_get_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L88164):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_int_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1158) · [LMX adapter: document.lm2:88144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88144) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aee8ef1bb42eac2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88198)

  **Call shape [`ncmpi_get_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88198):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_long(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1242) · [LMX adapter: document.lm2:88187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88187) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e35fabbfddf9805c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88207)

  **Call shape [`ncmpi_get_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L88207):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_long_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1245) · [LMX adapter: document.lm2:88187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88187) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71d7042bd390612).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88242)

  **Call shape [`ncmpi_get_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88242):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_longlong(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1176) · [LMX adapter: document.lm2:88231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88231) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_204b0dc681ac0c89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88251)

  **Call shape [`ncmpi_get_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L88251):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_longlong_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1179) · [LMX adapter: document.lm2:88231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88231) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_015f0f3ea91df7b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88286)

  **Call shape [`ncmpi_get_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88286):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_schar(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1141) · [LMX adapter: document.lm2:88275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88275) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_548c3a392f19191e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88295)

  **Call shape [`ncmpi_get_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L88295):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_schar_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1144) · [LMX adapter: document.lm2:88275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88275) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_04e5297e6af893f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88330)

  **Call shape [`ncmpi_get_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88330):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_short(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1148) · [LMX adapter: document.lm2:88319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88319) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_402eb989caaa8292).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88339)

  **Call shape [`ncmpi_get_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L88339):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_short_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1151) · [LMX adapter: document.lm2:88319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88319) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a268fb3bd55c2cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82953)

  **Call shape [`ncmpi_get_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82953):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_text(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1134) · [LMX adapter: document.lm2:82942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82942) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_696659d870d52165).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L82962)

  **Call shape [`ncmpi_get_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L82962):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_text_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1137) · [LMX adapter: document.lm2:82942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82942) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97e1a1f8759a66b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88374)

  **Call shape [`ncmpi_get_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88374):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uchar(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1221) · [LMX adapter: document.lm2:88363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88363) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cf36ae57108f1a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88383)

  **Call shape [`ncmpi_get_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L88383):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uchar_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1224) · [LMX adapter: document.lm2:88363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88363) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8c1b92faa39273a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88418)

  **Call shape [`ncmpi_get_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88418):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uint(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1235) · [LMX adapter: document.lm2:88407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88407) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56bdc3059f574e91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88427)

  **Call shape [`ncmpi_get_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L88427):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_uint_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1238) · [LMX adapter: document.lm2:88407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88407) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_30135a6b5bdb6411).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88462)

  **Call shape [`ncmpi_get_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88462):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ulonglong(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1249) · [LMX adapter: document.lm2:88451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88451) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80fbd92e8f214fbc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88471)

  **Call shape [`ncmpi_get_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L88471):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ulonglong_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1252) · [LMX adapter: document.lm2:88451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88451) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_901ed9fbebcee6cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88506)

  **Call shape [`ncmpi_get_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88506):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ushort(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1228) · [LMX adapter: document.lm2:88495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88495) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_28c7ffa26e81ef66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88515)

  **Call shape [`ncmpi_get_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88515):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var1_ushort_all(input_ncid input_varid input_start input_ip)
  ```

  Source: [pnetcdf.h.in:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1231) · [LMX adapter: document.lm2:88495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88495) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e34b9f6198754189).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L82937)

  **Call shape [`ncmpi_iget_var1`](../../docs/core_catalog/bindings/document.lm2#L82937):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1(input_ncid input_varid input_start input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2405) · [LMX adapter: document.lm2:82917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82917) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_88c5d52ea5bfa67a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88095)

  **Call shape [`ncmpi_iget_var1_double`](../../docs/core_catalog/bindings/document.lm2#L88095):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_double(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2429) · [LMX adapter: document.lm2:88081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88081) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2a580899dc09142).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88139)

  **Call shape [`ncmpi_iget_var1_float`](../../docs/core_catalog/bindings/document.lm2#L88139):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_float(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2425) · [LMX adapter: document.lm2:88125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88125) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_814ea5586f996585).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88182)

  **Call shape [`ncmpi_iget_var1_int`](../../docs/core_catalog/bindings/document.lm2#L88182):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_int(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2421) · [LMX adapter: document.lm2:88169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88169) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_09342f776c2d5077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88226)

  **Call shape [`ncmpi_iget_var1_long`](../../docs/core_catalog/bindings/document.lm2#L88226):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2504) · [LMX adapter: document.lm2:88212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88212) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ef780992bb843873).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88270)

  **Call shape [`ncmpi_iget_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L88270):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_longlong(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2433) · [LMX adapter: document.lm2:88256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88256) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f0e891a59b9aceb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88314)

  **Call shape [`ncmpi_iget_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L88314):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_schar(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2409) · [LMX adapter: document.lm2:88300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88300) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5428c63aeefaef28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88358)

  **Call shape [`ncmpi_iget_var1_short`](../../docs/core_catalog/bindings/document.lm2#L88358):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_short(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2417) · [LMX adapter: document.lm2:88344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88344) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_02b1fc7896af1f7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82981)

  **Call shape [`ncmpi_iget_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82981):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_text(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2413) · [LMX adapter: document.lm2:82967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82967) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_736102db7f65278b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88402)

  **Call shape [`ncmpi_iget_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L88402):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_uchar(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2492) · [LMX adapter: document.lm2:88388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88388) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_36631699e94d596f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88446)

  **Call shape [`ncmpi_iget_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L88446):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_uint(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2500) · [LMX adapter: document.lm2:88432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88432) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1336da3fbbe03540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88490)

  **Call shape [`ncmpi_iget_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88490):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_ulonglong(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2508) · [LMX adapter: document.lm2:88476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88476) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ca09308a6a05bc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88534)

  **Call shape [`ncmpi_iget_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L88534):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var1_ushort(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2496) · [LMX adapter: document.lm2:88520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88520) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5b3db5c36a6b8c7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L73982)

  Read an array of values.

  **Call shape [`nc_get_vara`](../../docs/core_catalog/bindings/document.lm2#L73982):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara(input_ncid input_varid input_startp input_countp input_ip)
  ```

  <a id="worked-capi_3331d2877bd62314"></a>
  **LMX example · `nc_get_vara`**

  Check whether `nc_get_vara` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_get_vara(ncid varid startp countp ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-746)

  Source: [netcdf.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-918) · [LMX adapter: document.lm2:73967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73967) · [netcdf.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-920) · [LMX adapter: document.lm2:73967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3331d2877bd62314).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L74020)

  **Call shape [`nc_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L74020):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_double(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-808)

  Source: [netcdf.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1439) · [LMX adapter: document.lm2:74006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74006) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9303683bf308d7f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74039)

  **Call shape [`nc_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L74039):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_float(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-801)

  Source: [netcdf.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1431) · [LMX adapter: document.lm2:74025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74025) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_153347aea144ab65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L74058)

  **Call shape [`nc_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L74058):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_int(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-787)

  Source: [netcdf.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1415) · [LMX adapter: document.lm2:74044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74044) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d15d238a9de600d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74077)

  **Call shape [`nc_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L74077):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_long(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-794)

  Source: [netcdf.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1423) · [LMX adapter: document.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74063) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_29311d6659fbf454).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L74096)

  **Call shape [`nc_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L74096):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_longlong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-836)

  Source: [netcdf.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1463) · [LMX adapter: document.lm2:74082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74082) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6edffdf4b92f6bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L74134)

  **Call shape [`nc_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L74134):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_schar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-766)

  Source: [netcdf.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1399) · [LMX adapter: document.lm2:74120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74120) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_78a6d425402ab53d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74153)

  **Call shape [`nc_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L74153):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_short(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-780)

  Source: [netcdf.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1407) · [LMX adapter: document.lm2:74139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74139) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fb7d368498ebff92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L74115)

  **Call shape [`nc_get_vara_string`](../../docs/core_catalog/bindings/document.lm2#L74115):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_string(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-850)

  Source: [netcdf.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1479) · [LMX adapter: document.lm2:74101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74101) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_490f42b1f5b34333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74001)

  **Call shape [`nc_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L74001):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_text(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-759)

  Source: [netcdf.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1383) · [LMX adapter: document.lm2:73987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73987) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_14f1c0d75910d5ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74172)

  **Call shape [`nc_get_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74172):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ubyte(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-815)

  Source: [netcdf.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1918) · [LMX adapter: document.lm2:74158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74158) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_97337955dddadd26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L74184)

  **Call shape [`nc_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L74184):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_uchar(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-773)

  Source: [netcdf.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1391) · [LMX adapter: document.lm2:74158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74158) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d00c2940483953d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74203)

  **Call shape [`nc_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L74203):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_uint(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-829)

  Source: [netcdf.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1455) · [LMX adapter: document.lm2:74189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74189) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c0b4d8ac3b6f187).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74222)

  **Call shape [`nc_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74222):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ulonglong(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-843)

  Source: [netcdf.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1471) · [LMX adapter: document.lm2:74208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74208) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_006e227b973fbd89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L74241)

  **Call shape [`nc_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L74241):**

  ```lm2
  document\netcdf\netcdf\nc_get_vara_ushort(input_ncid input_varid input_startp input_countp input_ip)
  ```

  **C implementation:** [dvarget.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-822)

  Source: [netcdf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1447) · [LMX adapter: document.lm2:74227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74227) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_95dea61f39bff82a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L83875)

  **Call shape [`ncmpi_get_vara`](../../docs/core_catalog/bindings/document.lm2#L83875):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1463) · [LMX adapter: document.lm2:83856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83856) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e1e720860c97c2b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L83890)

  **Call shape [`ncmpi_get_vara_all`](../../docs/core_catalog/bindings/document.lm2#L83890):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_all(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1467) · [LMX adapter: document.lm2:83856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83856) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5d856e8cc1b34d59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87520)

  **Call shape [`ncmpi_get_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87520):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_double(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1507) · [LMX adapter: document.lm2:87507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87507) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f648541785a160e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L87531)

  **Call shape [`ncmpi_get_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L87531):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_double_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1510) · [LMX adapter: document.lm2:87507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87507) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53d67dac3251ce42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87570)

  **Call shape [`ncmpi_get_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87570):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_float(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1500) · [LMX adapter: document.lm2:87557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87557) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8a4065236f57da7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L87581)

  **Call shape [`ncmpi_get_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L87581):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_float_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1503) · [LMX adapter: document.lm2:87557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87557) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_905a84804c3cb3c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87620)

  **Call shape [`ncmpi_get_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87620):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_int(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1493) · [LMX adapter: document.lm2:87607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87607) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_97509db9e5d4943e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L87631)

  **Call shape [`ncmpi_get_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L87631):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_int_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1496) · [LMX adapter: document.lm2:87607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87607) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea74f9950be02d27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87669)

  **Call shape [`ncmpi_get_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87669):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_long(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1580) · [LMX adapter: document.lm2:87656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87656) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c8bcd0b8084d99f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L87680)

  **Call shape [`ncmpi_get_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L87680):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_long_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1583) · [LMX adapter: document.lm2:87656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87656) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a58e697892e6b582).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87719)

  **Call shape [`ncmpi_get_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87719):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_longlong(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1514) · [LMX adapter: document.lm2:87706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87706) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8aec1f2b2e7d2eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87730)

  **Call shape [`ncmpi_get_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L87730):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_longlong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1517) · [LMX adapter: document.lm2:87706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87706) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc595dc6a7f840d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87769)

  **Call shape [`ncmpi_get_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87769):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_schar(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1479) · [LMX adapter: document.lm2:87756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87756) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d968d3be9309c0f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87780)

  **Call shape [`ncmpi_get_vara_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87780):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_schar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1482) · [LMX adapter: document.lm2:87756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87756) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_13636eeadf93770f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87819)

  **Call shape [`ncmpi_get_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87819):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_short(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1486) · [LMX adapter: document.lm2:87806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87806) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ece339801443803).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L87830)

  **Call shape [`ncmpi_get_vara_short_all`](../../docs/core_catalog/bindings/document.lm2#L87830):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_short_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1489) · [LMX adapter: document.lm2:87806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87806) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b6925bb7ce7b12eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83908)

  **Call shape [`ncmpi_get_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83908):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_text(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1472) · [LMX adapter: document.lm2:83895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83895) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_514974af164bef7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L83919)

  **Call shape [`ncmpi_get_vara_text_all`](../../docs/core_catalog/bindings/document.lm2#L83919):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_text_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1475) · [LMX adapter: document.lm2:83895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83895) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6a0a6bee52b4b75e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87869)

  **Call shape [`ncmpi_get_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87869):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uchar(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1559) · [LMX adapter: document.lm2:87856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87856) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ddfe15675b350f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87880)

  **Call shape [`ncmpi_get_vara_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L87880):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uchar_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1562) · [LMX adapter: document.lm2:87856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87856) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eacf54748b257d77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87919)

  **Call shape [`ncmpi_get_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87919):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uint(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1573) · [LMX adapter: document.lm2:87906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87906) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8bfbc095dddf4ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87930)

  **Call shape [`ncmpi_get_vara_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87930):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_uint_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1576) · [LMX adapter: document.lm2:87906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87906) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_84727e78fe6667ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87969)

  **Call shape [`ncmpi_get_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87969):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ulonglong(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1587) · [LMX adapter: document.lm2:87956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87956) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e8decd7c218fbd87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87980)

  **Call shape [`ncmpi_get_vara_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L87980):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ulonglong_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1590) · [LMX adapter: document.lm2:87956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87956) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_93f23c8a7ba9a489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88019)

  **Call shape [`ncmpi_get_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88019):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ushort(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1566) · [LMX adapter: document.lm2:88006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88006) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d143d6ba33274d60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88030)

  **Call shape [`ncmpi_get_vara_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L88030):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vara_ushort_all(input_ncid input_varid input_start input_count input_ip)
  ```

  Source: [pnetcdf.h.in:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1569) · [LMX adapter: document.lm2:88006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88006) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4eabf02c9483132b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L83851)

  **Call shape [`ncmpi_iget_vara`](../../docs/core_catalog/bindings/document.lm2#L83851):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara(input_ncid input_varid input_start input_count input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2702) · [LMX adapter: document.lm2:83829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83829) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_839a6c7365955220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87552)

  **Call shape [`ncmpi_iget_vara_double`](../../docs/core_catalog/bindings/document.lm2#L87552):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_double(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2727) · [LMX adapter: document.lm2:87536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87536) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a4f78784c84e072).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87602)

  **Call shape [`ncmpi_iget_vara_float`](../../docs/core_catalog/bindings/document.lm2#L87602):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_float(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2723) · [LMX adapter: document.lm2:87586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87586) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9113d97fe95a49df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87651)

  **Call shape [`ncmpi_iget_vara_int`](../../docs/core_catalog/bindings/document.lm2#L87651):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_int(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2719) · [LMX adapter: document.lm2:87636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87636) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38d295e069eaa462).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87701)

  **Call shape [`ncmpi_iget_vara_long`](../../docs/core_catalog/bindings/document.lm2#L87701):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_long(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2804) · [LMX adapter: document.lm2:87685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87685) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_952eb52e838b3243).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87751)

  **Call shape [`ncmpi_iget_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L87751):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_longlong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2731) · [LMX adapter: document.lm2:87735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87735) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_107517a768862e07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87801)

  **Call shape [`ncmpi_iget_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L87801):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_schar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2707) · [LMX adapter: document.lm2:87785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87785) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_32597bd295fafdcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87851)

  **Call shape [`ncmpi_iget_vara_short`](../../docs/core_catalog/bindings/document.lm2#L87851):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_short(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2715) · [LMX adapter: document.lm2:87835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87835) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a1e33e6fa311689d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83940)

  **Call shape [`ncmpi_iget_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83940):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_text(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2711) · [LMX adapter: document.lm2:83924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83924) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d65cf93e2e3054a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87901)

  **Call shape [`ncmpi_iget_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L87901):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_uchar(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2792) · [LMX adapter: document.lm2:87885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87885) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea84a904bf7203b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87951)

  **Call shape [`ncmpi_iget_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L87951):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_uint(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2800) · [LMX adapter: document.lm2:87935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87935) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8624778209ec5750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88001)

  **Call shape [`ncmpi_iget_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L88001):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_ulonglong(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2808) · [LMX adapter: document.lm2:87985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87985) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_85fe0aa8a92bd10b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88051)

  **Call shape [`ncmpi_iget_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L88051):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_vara_ushort(input_ncid input_varid input_start input_count input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2796) · [LMX adapter: document.lm2:88035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88035) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6fa828e8a02cafa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `stridep` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |

- [`document\netcdf\nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L73498)

  Read slices of an array of values.

  **Call shape [`nc_get_vars`](../../docs/core_catalog/bindings/document.lm2#L73498):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  <a id="worked-capi_e8141bdc3075ef89"></a>
  **LMX example · `nc_get_vars`**

  Check whether `nc_get_vars` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_get_vars(ncid varid startp countp stridep ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1173)

  Source: [netcdf.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-929) · [LMX adapter: document.lm2:73480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73480) · [netcdf.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-931) · [LMX adapter: document.lm2:73480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e8141bdc3075ef89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73542)

  **Call shape [`nc_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73542):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1245)

  Source: [netcdf.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1561) · [LMX adapter: document.lm2:73525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73525) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e4caa6fa01973266).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73564)

  **Call shape [`nc_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73564):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1236)

  Source: [netcdf.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1551) · [LMX adapter: document.lm2:73547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73547) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1845a114802777ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73586)

  **Call shape [`nc_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73586):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1218)

  Source: [netcdf.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1531) · [LMX adapter: document.lm2:73569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73569) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d19971c7e7214344).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73608)

  **Call shape [`nc_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73608):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1227)

  Source: [netcdf.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1541) · [LMX adapter: document.lm2:73591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73591) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c13c95162afa149c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73630)

  **Call shape [`nc_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73630):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1281)

  Source: [netcdf.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1591) · [LMX adapter: document.lm2:73613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73613) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_36a7308548d207f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73674)

  **Call shape [`nc_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73674):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1191)

  Source: [netcdf.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1511) · [LMX adapter: document.lm2:73657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73657) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_58d87e7f678ae7f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73696)

  **Call shape [`nc_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73696):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1209)

  Source: [netcdf.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1521) · [LMX adapter: document.lm2:73679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73679) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_347db1c0a940bbd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73652)

  **Call shape [`nc_get_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73652):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1299)

  Source: [netcdf.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1611) · [LMX adapter: document.lm2:73635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73635) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04dde6303bfd1f60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73520)

  **Call shape [`nc_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73520):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1182)

  Source: [netcdf.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1491) · [LMX adapter: document.lm2:73503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73503) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_82968208d987a89c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73718)

  **Call shape [`nc_get_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73718):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1254)

  Source: [netcdf.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1925) · [LMX adapter: document.lm2:73701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73701) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c9a4fbb445eaa706).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73732)

  **Call shape [`nc_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73732):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1200)

  Source: [netcdf.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1501) · [LMX adapter: document.lm2:73701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73701) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_88360c96f22d26c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73754)

  **Call shape [`nc_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73754):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1272)

  Source: [netcdf.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1581) · [LMX adapter: document.lm2:73737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73737) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d7b6dd899aa1e69a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73776)

  **Call shape [`nc_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73776):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1290)

  Source: [netcdf.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1601) · [LMX adapter: document.lm2:73759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73759) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc05a12022fe9283).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73798)

  **Call shape [`nc_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73798):**

  ```lm2
  document\netcdf\netcdf\nc_get_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_ip)
  ```

  **C implementation:** [dvarget.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1263)

  Source: [netcdf.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1571) · [LMX adapter: document.lm2:73781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73781) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d4803545d2cb362).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L85932)

  **Call shape [`ncmpi_get_vars`](../../docs/core_catalog/bindings/document.lm2#L85932):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1672) · [LMX adapter: document.lm2:85911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85911) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_037f8a0d1d9f0aac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L85949)

  **Call shape [`ncmpi_get_vars_all`](../../docs/core_catalog/bindings/document.lm2#L85949):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_all(input_ncid input_varid input_start input_count input_stride input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1676) · [LMX adapter: document.lm2:85911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85911) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_881e15e2b0ce21e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L83993)

  **Call shape [`ncmpi_get_vars_double`](../../docs/core_catalog/bindings/document.lm2#L83993):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_double(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1718) · [LMX adapter: document.lm2:83978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83978) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fee0660f64bb0052).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L84006)

  **Call shape [`ncmpi_get_vars_double_all`](../../docs/core_catalog/bindings/document.lm2#L84006):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_double_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1721) · [LMX adapter: document.lm2:83978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83978) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b13c9a3e40186bca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84026)

  **Call shape [`ncmpi_get_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84026):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_float(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1711) · [LMX adapter: document.lm2:84011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84011) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_965ee5f2a159a299).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L84039)

  **Call shape [`ncmpi_get_vars_float_all`](../../docs/core_catalog/bindings/document.lm2#L84039):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_float_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1714) · [LMX adapter: document.lm2:84011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84011) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8c0ca5f061e378d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L84059)

  **Call shape [`ncmpi_get_vars_int`](../../docs/core_catalog/bindings/document.lm2#L84059):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_int(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1704) · [LMX adapter: document.lm2:84044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84044) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ecd7a15cd428605).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L84072)

  **Call shape [`ncmpi_get_vars_int_all`](../../docs/core_catalog/bindings/document.lm2#L84072):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_int_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1707) · [LMX adapter: document.lm2:84044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84044) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb9307434fde394d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L84092)

  **Call shape [`ncmpi_get_vars_long`](../../docs/core_catalog/bindings/document.lm2#L84092):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_long(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1809) · [LMX adapter: document.lm2:84077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84077) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1b1ba5d33b09ffde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L84105)

  **Call shape [`ncmpi_get_vars_long_all`](../../docs/core_catalog/bindings/document.lm2#L84105):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_long_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1813) · [LMX adapter: document.lm2:84077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84077) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bd88e04ba3ca5dd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85893)

  **Call shape [`ncmpi_get_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L85893):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_longlong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1725) · [LMX adapter: document.lm2:85878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85878) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47031b4f3fd8a3cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85906)

  **Call shape [`ncmpi_get_vars_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L85906):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_longlong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1729) · [LMX adapter: document.lm2:85878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85878) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eefc6c6172a33048).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84125)

  **Call shape [`ncmpi_get_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L84125):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_schar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1681) · [LMX adapter: document.lm2:84110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84110) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_65842e59410aade4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84138)

  **Call shape [`ncmpi_get_vars_schar_all`](../../docs/core_catalog/bindings/document.lm2#L84138):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_schar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1685) · [LMX adapter: document.lm2:84110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84110) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea73c0363e146589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84158)

  **Call shape [`ncmpi_get_vars_short`](../../docs/core_catalog/bindings/document.lm2#L84158):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_short(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1697) · [LMX adapter: document.lm2:84143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84143) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91ef83b1f600dd30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84171)

  **Call shape [`ncmpi_get_vars_short_all`](../../docs/core_catalog/bindings/document.lm2#L84171):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_short_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1700) · [LMX adapter: document.lm2:84143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84143) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5b2f0aa8d67269e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L83960)

  **Call shape [`ncmpi_get_vars_text`](../../docs/core_catalog/bindings/document.lm2#L83960):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_text(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1690) · [LMX adapter: document.lm2:83945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83945) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6f4fbcaaeb81e0f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L83973)

  **Call shape [`ncmpi_get_vars_text_all`](../../docs/core_catalog/bindings/document.lm2#L83973):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_text_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1693) · [LMX adapter: document.lm2:83945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83945) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c603d2b3dedce4be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L84191)

  **Call shape [`ncmpi_get_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L84191):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uchar(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1782) · [LMX adapter: document.lm2:84176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84176) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_95337bf8bfac4a2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84204)

  **Call shape [`ncmpi_get_vars_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L84204):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uchar_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1786) · [LMX adapter: document.lm2:84176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84176) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5b646d372a9729b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L84224)

  **Call shape [`ncmpi_get_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L84224):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uint(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1800) · [LMX adapter: document.lm2:84209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84209) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9473003d3de9b053).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84237)

  **Call shape [`ncmpi_get_vars_uint_all`](../../docs/core_catalog/bindings/document.lm2#L84237):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_uint_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1804) · [LMX adapter: document.lm2:84209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84209) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80bfee7484ae6971).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84531)

  **Call shape [`ncmpi_get_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84531):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1818) · [LMX adapter: document.lm2:84516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84516) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_015f1803f76c661e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84544)

  **Call shape [`ncmpi_get_vars_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84544):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1822) · [LMX adapter: document.lm2:84516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84516) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b2da4cfcd6c6adf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L84257)

  **Call shape [`ncmpi_get_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L84257):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ushort(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1791) · [LMX adapter: document.lm2:84242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84242) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0fd8a79ac5d8e9a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84270)

  **Call shape [`ncmpi_get_vars_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84270):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_vars_ushort_all(input_ncid input_varid input_start input_count input_stride input_ip)
  ```

  Source: [pnetcdf.h.in:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1795) · [LMX adapter: document.lm2:84242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84242) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_20af33bff8f98ac3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Mapping a block in memory

imap specifies per-axis element spacing in memory, separately from file strides.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `memtype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `ip`, `value0` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `imap`, `imapp`, `stridep` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73090)

  These functions are for dispatch layers that don't want to implement the deprecated varm functions. They return NC_ENOTNC3.

  **Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

  **Call shape [`NC_NOTNC3_get_varm`](../../docs/core_catalog/bindings/document.lm2#L73090):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_get_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function only does anything for netcdf-3 files.

  </details>

  **C implementation:** [dnotnc3.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-28)

  Source: [dnotnc3.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-12) · [netcdf_dispatch.h.in:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-240) · [LMX adapter: document.lm2:73071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_89dd6b64e108e650).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L72465)

  Read mapped slices of an array of values.

  **Call shape [`nc_get_varm`](../../docs/core_catalog/bindings/document.lm2#L72465):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  <a id="worked-capi_4458c297146ec4d4"></a>
  **LMX example · `nc_get_varm`**

  Check whether `nc_get_varm` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_get_varm(ncid varid startp countp stridep imapp ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1370)

  Source: [netcdf.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-941) · [LMX adapter: document.lm2:72445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72445) · [netcdf.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-943) · [LMX adapter: document.lm2:72445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72445)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4458c297146ec4d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72489)

  **Call shape [`nc_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72489):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1432)

  Source: [netcdf.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1694) · [LMX adapter: document.lm2:72470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72470) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_65eca8f57e721b99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72932)

  **Call shape [`nc_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72932):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1423)

  Source: [netcdf.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1684) · [LMX adapter: document.lm2:72913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72913) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cb3fb1868cd5bc30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73003)

  **Call shape [`nc_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L73003):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1405)

  Source: [netcdf.h:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1664) · [LMX adapter: document.lm2:72984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72984) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6bd5b192cf92721f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72633)

  **Call shape [`nc_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72633):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1414)

  Source: [netcdf.h:1674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1674) · [LMX adapter: document.lm2:72614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72614) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_067c28d5a699a2f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L73114)

  **Call shape [`nc_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L73114):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1471)

  Source: [netcdf.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1724) · [LMX adapter: document.lm2:73095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73095) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9378fae2c103d6ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L72908)

  **Call shape [`nc_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L72908):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1378)

  Source: [netcdf.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1644) · [LMX adapter: document.lm2:72889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72889) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5ece48cf4cf9cdd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73475)

  **Call shape [`nc_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73475):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1397)

  Source: [netcdf.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1654) · [LMX adapter: document.lm2:73456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73456) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_15a4540577edb28e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72838)

  **Call shape [`nc_get_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72838):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1499)

  Source: [netcdf.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1744) · [LMX adapter: document.lm2:72819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72819) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_599fe5c498abfbc8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72513)

  **Call shape [`nc_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72513):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1490)

  Source: [netcdf.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1624) · [LMX adapter: document.lm2:72494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72494) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_107aaa0b2bced2db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72751)

  **Call shape [`nc_get_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72751):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1441)

  Source: [netcdf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1933) · [LMX adapter: document.lm2:72732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72732) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_77df858f1fe6fa2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L72767)

  **Call shape [`nc_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L72767):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1388)

  Source: [netcdf.h:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1634) · [LMX adapter: document.lm2:72732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72732) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_06d98ccb64ba8278).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72585)

  **Call shape [`nc_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72585):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1461)

  Source: [netcdf.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1714) · [LMX adapter: document.lm2:72566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72566) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_327b279bf2da909e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72561)

  **Call shape [`nc_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72561):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1480)

  Source: [netcdf.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1734) · [LMX adapter: document.lm2:72542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72542) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4ff5f4fe763c0a75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72704)

  **Call shape [`nc_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72704):**

  ```lm2
  document\netcdf\netcdf\nc_get_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
  ```

  **C implementation:** [dvarget.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1451)

  Source: [netcdf.h:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1704) · [LMX adapter: document.lm2:72685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72685) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b975e91eb6f251a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L85734)

  **Call shape [`ncmpi_get_varm`](../../docs/core_catalog/bindings/document.lm2#L85734):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1907) · [LMX adapter: document.lm2:85711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85711) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0cde8682920ca1da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85753)

  **Call shape [`ncmpi_get_varm_all`](../../docs/core_catalog/bindings/document.lm2#L85753):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1912) · [LMX adapter: document.lm2:85711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85711) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_229786e3f0b33916).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86044)

  **Call shape [`ncmpi_get_varm_double`](../../docs/core_catalog/bindings/document.lm2#L86044):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1963) · [LMX adapter: document.lm2:86027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86027) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f8dbd418d48ec2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L86059)

  **Call shape [`ncmpi_get_varm_double_all`](../../docs/core_catalog/bindings/document.lm2#L86059):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_double_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1967) · [LMX adapter: document.lm2:86027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86027) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ebdc7e6c9d1d746).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85549)

  **Call shape [`ncmpi_get_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85549):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1954) · [LMX adapter: document.lm2:85532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85532) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f3682410e2c32654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85564)

  **Call shape [`ncmpi_get_varm_float_all`](../../docs/core_catalog/bindings/document.lm2#L85564):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_float_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1958) · [LMX adapter: document.lm2:85532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85532) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8627485bb4fe2912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84679)

  **Call shape [`ncmpi_get_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84679):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1945) · [LMX adapter: document.lm2:84662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84662) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_21569cd3ff506e8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L84694)

  **Call shape [`ncmpi_get_varm_int_all`](../../docs/core_catalog/bindings/document.lm2#L84694):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_int_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1949) · [LMX adapter: document.lm2:84662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84662) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c22c264d39230c9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86616)

  **Call shape [`ncmpi_get_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86616):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2056) · [LMX adapter: document.lm2:86599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86599) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9f826adc656f609).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86631)

  **Call shape [`ncmpi_get_varm_long_all`](../../docs/core_catalog/bindings/document.lm2#L86631):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_long_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2060) · [LMX adapter: document.lm2:86599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86599) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4f15d5a21f041c99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86977)

  **Call shape [`ncmpi_get_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L86977):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1972) · [LMX adapter: document.lm2:86960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86960) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f449cbe917dd419).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86992)

  **Call shape [`ncmpi_get_varm_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L86992):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_longlong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1976) · [LMX adapter: document.lm2:86960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86960) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3dec4efe11f8c513).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87238)

  **Call shape [`ncmpi_get_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87238):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1918) · [LMX adapter: document.lm2:87221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87221) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_afe4a04890a1268d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87253)

  **Call shape [`ncmpi_get_varm_schar_all`](../../docs/core_catalog/bindings/document.lm2#L87253):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_schar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1922) · [LMX adapter: document.lm2:87221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87221) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c1bd9f8f7a242143).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L85011)

  **Call shape [`ncmpi_get_varm_short`](../../docs/core_catalog/bindings/document.lm2#L85011):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1936) · [LMX adapter: document.lm2:84994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84994) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6a888f0b39545e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L85026)

  **Call shape [`ncmpi_get_varm_short_all`](../../docs/core_catalog/bindings/document.lm2#L85026):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_short_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1940) · [LMX adapter: document.lm2:84994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84994) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed42121a5081819e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L87201)

  **Call shape [`ncmpi_get_varm_text`](../../docs/core_catalog/bindings/document.lm2#L87201):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1927) · [LMX adapter: document.lm2:87184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87184) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb209dcabfd79dfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L87216)

  **Call shape [`ncmpi_get_varm_text_all`](../../docs/core_catalog/bindings/document.lm2#L87216):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_text_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1931) · [LMX adapter: document.lm2:87184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87184) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_255bbcce4a607080).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86800)

  **Call shape [`ncmpi_get_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L86800):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2029) · [LMX adapter: document.lm2:86783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86783) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dcc8833bce5b585c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86815)

  **Call shape [`ncmpi_get_varm_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L86815):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uchar_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2033) · [LMX adapter: document.lm2:86783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86783) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_13d9a1a77a9f0f13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87118)

  **Call shape [`ncmpi_get_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87118):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2047) · [LMX adapter: document.lm2:87101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87101) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81012e68d6eefc0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87133)

  **Call shape [`ncmpi_get_varm_uint_all`](../../docs/core_catalog/bindings/document.lm2#L87133):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_uint_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2051) · [LMX adapter: document.lm2:87101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87101) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47878b0577c41881).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84820)

  **Call shape [`ncmpi_get_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L84820):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2065) · [LMX adapter: document.lm2:84803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84803) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fcaa3d61445c127).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84835)

  **Call shape [`ncmpi_get_varm_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L84835):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ulonglong_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2069) · [LMX adapter: document.lm2:84803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84803) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2e05f7943cfff3c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L84899)

  **Call shape [`ncmpi_get_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L84899):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2038) · [LMX adapter: document.lm2:84882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84882) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c15aee46846c74b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84914)

  **Call shape [`ncmpi_get_varm_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L84914):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_varm_ushort_all(input_ncid input_varid input_start input_count input_stride input_imap input_ip)
  ```

  Source: [pnetcdf.h.in:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2042) · [LMX adapter: document.lm2:84882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84882) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_835e41d89a2d35f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L85595)

  **Call shape [`ncmpi_iget_varm`](../../docs/core_catalog/bindings/document.lm2#L85595):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3087) · [LMX adapter: document.lm2:85569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85569) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e88fdc92097d865e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85811)

  **Call shape [`ncmpi_iget_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85811):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3118) · [LMX adapter: document.lm2:85791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85791) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb107943dc96f2e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L87350)

  **Call shape [`ncmpi_iget_varm_float`](../../docs/core_catalog/bindings/document.lm2#L87350):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3113) · [LMX adapter: document.lm2:87330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87330) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca0ae2e30040a689).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L85835)

  **Call shape [`ncmpi_iget_varm_int`](../../docs/core_catalog/bindings/document.lm2#L85835):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3108) · [LMX adapter: document.lm2:85816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85816) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f081d1e18134523a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86230)

  **Call shape [`ncmpi_iget_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86230):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3213) · [LMX adapter: document.lm2:86210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86210) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b1e75104c1bb4e9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85974)

  **Call shape [`ncmpi_iget_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L85974):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3123) · [LMX adapter: document.lm2:85954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85954) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ef5ee847a2a12429).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87400)

  **Call shape [`ncmpi_iget_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L87400):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3093) · [LMX adapter: document.lm2:87380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87380) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ed3149c40b6c7c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86022)

  **Call shape [`ncmpi_iget_varm_short`](../../docs/core_catalog/bindings/document.lm2#L86022):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3103) · [LMX adapter: document.lm2:86002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86002) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fbaff516abb32d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86561)

  **Call shape [`ncmpi_iget_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86561):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3098) · [LMX adapter: document.lm2:86541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86541) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b7bc9df631c1271b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L85243)

  **Call shape [`ncmpi_iget_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L85243):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3198) · [LMX adapter: document.lm2:85223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85223) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0c07a77093440a04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87375)

  **Call shape [`ncmpi_iget_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L87375):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3208) · [LMX adapter: document.lm2:87355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87355) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80840096d7302afa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86536)

  **Call shape [`ncmpi_iget_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L86536):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3218) · [LMX adapter: document.lm2:86516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86516) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b00e63d9df45c2c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86292)

  **Call shape [`ncmpi_iget_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86292):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_ip input_req)
  ```

  Source: [pnetcdf.h.in:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3203) · [LMX adapter: document.lm2:86272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86272) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3149ab4e5be47dd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `ip` | Read destination: one variable’s buffer or an array of buffers for multiple variables. The typed suffix selects the in-memory element representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75462)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75462):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_get_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-474)

  Source: [dnotnc4.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-461) · [netcdf_dispatch.h.in:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-219) · [LMX adapter: document.lm2:75449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75449)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dd43b7680f3ed37a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L74828)

  Read entire var of any type.

  **Call shape [`nc_get_var`](../../docs/core_catalog/bindings/document.lm2#L74828):**

  ```lm2
  document\netcdf\netcdf\nc_get_var(input_ncid input_varid input_ip)
  ```

  <a id="worked-capi_80ad593fed319566"></a>
  **LMX example · `nc_get_var`**

  Check whether `nc_get_var` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_get_var(ncid varid ip), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarget.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1038)

  Source: [netcdf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-900) · [LMX adapter: document.lm2:74818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74818) · [netcdf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-902) · [LMX adapter: document.lm2:74818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74818)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_80ad593fed319566).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75485)

  Get the per-variable cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.
  ::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
  netcdf-4 file.
  ::NC_EINVAL Invalid input

  **Call shape [`nc_get_var_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L75485):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_chunk_cache(input_ncid input_varid input_sizep input_nelemsp input_preemptionp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the per-variable chunk cache settings from the HDF5
  layer. These settings may be changed with nc_set_var_chunk_cache().

  See nc_set_chunk_cache() for a full discussion of these settings.

  </details>

  **C implementation:** [dvar.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1439)

  Source: [dvar.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvar.c&lang=en#line-1408) · [netcdf.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1043) · [LMX adapter: document.lm2:75466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75466)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0cfa80e658569fcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L75029)

  **Call shape [`nc_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L75029):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_double(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1086)

  Source: [netcdf.h:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1797) · [LMX adapter: document.lm2:75020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75020) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5bfe1173aa04125f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L75043)

  **Call shape [`nc_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L75043):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_float(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1080)

  Source: [netcdf.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1791) · [LMX adapter: document.lm2:75034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75034) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e499176b4a2eccae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L75134)

  **Call shape [`nc_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L75134):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_int(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1068)

  Source: [netcdf.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1779) · [LMX adapter: document.lm2:75125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75125) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc94b88ea2f4b979).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L75343)

  **Call shape [`nc_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L75343):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_long(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1074)

  Source: [netcdf.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1785) · [LMX adapter: document.lm2:75334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75334) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_47bb6c12512e554c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L75357)

  **Call shape [`nc_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L75357):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_longlong(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1110)

  Source: [netcdf.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1815) · [LMX adapter: document.lm2:75348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75348) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7a1a4eb4141ecbd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L75401)

  **Call shape [`nc_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L75401):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_schar(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1050)

  Source: [netcdf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1767) · [LMX adapter: document.lm2:75392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75392) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5358a5d57f6227b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L75415)

  **Call shape [`nc_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L75415):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_short(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1062)

  Source: [netcdf.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1773) · [LMX adapter: document.lm2:75406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75406) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_698b1a72ff375499).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L75387)

  **Call shape [`nc_get_var_string`](../../docs/core_catalog/bindings/document.lm2#L75387):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_string(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1122)

  Source: [netcdf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1827) · [LMX adapter: document.lm2:75378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75378) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c13b5150ed48b72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L74928)

  **Call shape [`nc_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L74928):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_text(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1044)

  Source: [netcdf.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1755) · [LMX adapter: document.lm2:74919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74919) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0a8e1f39cd7602d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75539)

  **Call shape [`nc_get_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L75539):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ubyte(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1092)

  Source: [netcdf.h:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1940) · [LMX adapter: document.lm2:75530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75530) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2f8327af9bbf754a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L75547)

  **Call shape [`nc_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L75547):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_uchar(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1056)

  Source: [netcdf.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1761) · [LMX adapter: document.lm2:75530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75530) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_38f54e2d765bda83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L75561)

  **Call shape [`nc_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L75561):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_uint(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1104)

  Source: [netcdf.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1809) · [LMX adapter: document.lm2:75552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75552) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e1a0c46b2b335657).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75598)

  **Call shape [`nc_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L75598):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1116)

  Source: [netcdf.h:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1821) · [LMX adapter: document.lm2:75589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75589) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa0821a90e7e11fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L75612)

  **Call shape [`nc_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L75612):**

  ```lm2
  document\netcdf\netcdf\nc_get_var_ushort(input_ncid input_varid input_ip)
  ```

  **C implementation:** [dvarget.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-1098)

  Source: [netcdf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1803) · [LMX adapter: document.lm2:75603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-75603) · [dvarget.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4e49869f7a046fd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L82011)

  **Call shape [`ncmpi_get_var`](../../docs/core_catalog/bindings/document.lm2#L82011):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1304) · [LMX adapter: document.lm2:81997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81997) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_417778e22e681813).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L82022)

  **Call shape [`ncmpi_get_var_all`](../../docs/core_catalog/bindings/document.lm2#L82022):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_all(input_ncid input_varid input_ip input_bufcount input_buftype)
  ```

  Source: [pnetcdf.h.in:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1307) · [LMX adapter: document.lm2:81997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81997) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bcacf15c72dde8a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L88547)

  **Call shape [`ncmpi_get_var_double`](../../docs/core_catalog/bindings/document.lm2#L88547):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_double(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1336) · [LMX adapter: document.lm2:88539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88539) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_64774a8bcf6c90c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88554)

  **Call shape [`ncmpi_get_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88554):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_double_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1338) · [LMX adapter: document.lm2:88539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88539) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_421fa412cf9548ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L88583)

  **Call shape [`ncmpi_get_var_float`](../../docs/core_catalog/bindings/document.lm2#L88583):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_float(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1331) · [LMX adapter: document.lm2:88575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88575) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_deeb923396e41b5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88590)

  **Call shape [`ncmpi_get_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88590):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_float_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1333) · [LMX adapter: document.lm2:88575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88575) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9157bdf95646650e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L88656)

  **Call shape [`ncmpi_get_var_int`](../../docs/core_catalog/bindings/document.lm2#L88656):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_int(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1326) · [LMX adapter: document.lm2:88648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88648) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9a51ddcb261bbe96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88663)

  **Call shape [`ncmpi_get_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88663):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_int_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1328) · [LMX adapter: document.lm2:88648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88648) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f8d9e8f0bdc1410).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L93609)

  **Call shape [`ncmpi_get_var_long`](../../docs/core_catalog/bindings/document.lm2#L93609):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_long(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1389) · [LMX adapter: document.lm2:93601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93601) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_177b786d0a79d78a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L93616)

  **Call shape [`ncmpi_get_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L93616):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_long_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1391) · [LMX adapter: document.lm2:93601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93601) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b33212d1010984a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93645)

  **Call shape [`ncmpi_get_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93645):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_longlong(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1341) · [LMX adapter: document.lm2:93637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93637) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_26a45c3fdc9bb8f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L93652)

  **Call shape [`ncmpi_get_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L93652):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_longlong_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1343) · [LMX adapter: document.lm2:93637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93637) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_90dc7ebb03c0454c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93736)

  **Call shape [`ncmpi_get_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93736):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_schar(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1316) · [LMX adapter: document.lm2:93728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93728) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ac40a6872136e74d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93743)

  **Call shape [`ncmpi_get_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93743):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_schar_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1318) · [LMX adapter: document.lm2:93728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93728) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a34978dec666a423).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L93772)

  **Call shape [`ncmpi_get_var_short`](../../docs/core_catalog/bindings/document.lm2#L93772):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_short(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1321) · [LMX adapter: document.lm2:93764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93764) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5af84fe96c543ae7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93779)

  **Call shape [`ncmpi_get_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93779):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_short_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1323) · [LMX adapter: document.lm2:93764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93764) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d62283652b18fbc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L82069)

  **Call shape [`ncmpi_get_var_text`](../../docs/core_catalog/bindings/document.lm2#L82069):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_text(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1311) · [LMX adapter: document.lm2:82061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82061) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cf1dff04ee785108).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L82076)

  **Call shape [`ncmpi_get_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L82076):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_text_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1313) · [LMX adapter: document.lm2:82061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82061) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_63e1c96e55d86844).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93808)

  **Call shape [`ncmpi_get_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93808):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uchar(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1374) · [LMX adapter: document.lm2:93800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93800) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4abea0ef97a00a92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93815)

  **Call shape [`ncmpi_get_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93815):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uchar_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1376) · [LMX adapter: document.lm2:93800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93800) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bba11f10cd2c19cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93844)

  **Call shape [`ncmpi_get_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93844):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uint(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1384) · [LMX adapter: document.lm2:93836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93836) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6e111c7c1ea1e465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93851)

  **Call shape [`ncmpi_get_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93851):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_uint_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1386) · [LMX adapter: document.lm2:93836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93836) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9976dbd4deb86827).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93880)

  **Call shape [`ncmpi_get_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93880):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ulonglong(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1394) · [LMX adapter: document.lm2:93872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93872) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a3ae95b294e01a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93887)

  **Call shape [`ncmpi_get_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93887):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ulonglong_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1396) · [LMX adapter: document.lm2:93872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93872) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67f1dd68a449c9c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93916)

  **Call shape [`ncmpi_get_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93916):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ushort(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1379) · [LMX adapter: document.lm2:93908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93908) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_08e67c11833cee9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93923)

  **Call shape [`ncmpi_get_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93923):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_var_ushort_all(input_ncid input_varid input_ip)
  ```

  Source: [pnetcdf.h.in:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1381) · [LMX adapter: document.lm2:93908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93908) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_53474226b103c33b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L82044)

  **Call shape [`ncmpi_iget_var`](../../docs/core_catalog/bindings/document.lm2#L82044):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var(input_ncid input_varid input_ip input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2563) · [LMX adapter: document.lm2:82027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82027) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea39df38e72b3034).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L88570)

  **Call shape [`ncmpi_iget_var_double`](../../docs/core_catalog/bindings/document.lm2#L88570):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_double(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2582) · [LMX adapter: document.lm2:88559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88559) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_92bf6a4af16d484e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L88606)

  **Call shape [`ncmpi_iget_var_float`](../../docs/core_catalog/bindings/document.lm2#L88606):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_float(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2579) · [LMX adapter: document.lm2:88595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88595) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3609806d99f95bb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L93177)

  **Call shape [`ncmpi_iget_var_int`](../../docs/core_catalog/bindings/document.lm2#L93177):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_int(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2576) · [LMX adapter: document.lm2:93167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93167) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8497842c7fc990f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L93632)

  **Call shape [`ncmpi_iget_var_long`](../../docs/core_catalog/bindings/document.lm2#L93632):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_long(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2641) · [LMX adapter: document.lm2:93621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93621) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_15f99c8cc446235e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93668)

  **Call shape [`ncmpi_iget_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L93668):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_longlong(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2585) · [LMX adapter: document.lm2:93657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93657) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7b5a55ade35c41e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93759)

  **Call shape [`ncmpi_iget_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93759):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_schar(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2567) · [LMX adapter: document.lm2:93748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93748) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_471884245d7086e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L93795)

  **Call shape [`ncmpi_iget_var_short`](../../docs/core_catalog/bindings/document.lm2#L93795):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_short(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2573) · [LMX adapter: document.lm2:93784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93784) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_221108e6ca89a12a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L82119)

  **Call shape [`ncmpi_iget_var_text`](../../docs/core_catalog/bindings/document.lm2#L82119):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_text(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2570) · [LMX adapter: document.lm2:82108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82108) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7d347a7964cae941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93831)

  **Call shape [`ncmpi_iget_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93831):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_uchar(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2632) · [LMX adapter: document.lm2:93820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93820) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8f4c21d38c8fc9eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93867)

  **Call shape [`ncmpi_iget_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93867):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_uint(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2638) · [LMX adapter: document.lm2:93856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93856) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_60eb570226dc37db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93903)

  **Call shape [`ncmpi_iget_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93903):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_ulonglong(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2644) · [LMX adapter: document.lm2:93892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93892) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7dfb07dfb7f88900).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93939)

  **Call shape [`ncmpi_iget_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93939):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iget_var_ushort(input_ncid input_varid input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2635) · [LMX adapter: document.lm2:93928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93928) · [pnetcdf.m4:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cb73e696a581c63f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vlen_element`, `len`, `data`, `typeid1` | A variable-length value, its element count and data. get_vlen_element reads its contents; put_vlen_element constructs a value of the given type. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | In NC_NOTNC4_get/put_vlen_element signatures, arg1–5 corresponds to ncid, typeid1, vlen_element, len and data. Get takes len as result storage; put takes it as an element count. |

- [`document\netcdf\NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74682)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74682):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <a id="worked-capi_e0c5f9110dca339a"></a>
  **LMX example · `NC_NOTNC4_get_vlen_element`**

  Test a request for a variable-length element through a dispatch table without netCDF-4 support.

  ```lm2
  int:
      status := document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(fileId typeId element lengthAddress buffer)
      unsupported := status = -111
  ```

  This function always returns `NC_ENOTNC4`, whose value is −111. It writes no data to the output buffer.

  **C implementation:** [dnotnc4.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-436)

  Source: [dnotnc4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-423) · [netcdf_dispatch.h.in:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-208) · [LMX adapter: document.lm2:74668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74668)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e0c5f9110dca339a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74700)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Call shape [`nc_get_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74700):**

  ```lm2
  document\netcdf\netcdf\nc_get_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  **C implementation:** [dvlen.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-178)

  Source: [dvlen.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-158) · [netcdf.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-835) · [LMX adapter: document.lm2:74686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cb7f0194e63ae30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
