# Writing variables — 1

Writing variables — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69552) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78687) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-write"></a>
## Writing variables

The family selects the write region: var writes a whole variable, var1 one element, vara a rectangular block, vars a strided block, and varm a block with a memory mapping. The selected variant specifies the source representation.

### Multiple variables or regions

varn describes multiple rectangular regions, vard uses an MPI datatype, and mget/mput process multiple variables.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `buf`, `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `num`, `starts`, `varids`, `counts` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcounts`, `datatypes`, `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L80458)

  Begin of nonblocking bput_varn{kind}

  **Call shape [`ncmpi_bput_varn`](../../docs/core_catalog/bindings/document.lm2#L80458):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3401) · [LMX adapter: document.lm2:80434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80434) · [pnetcdf.h.in:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3404) · [LMX adapter: document.lm2:80434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d489a3f3f8bb477c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80379)

  **Call shape [`ncmpi_bput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80379):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_double(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3434) · [LMX adapter: document.lm2:80362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80362) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c086d2c4d853405).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80844)

  **Call shape [`ncmpi_bput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80844):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_float(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3429) · [LMX adapter: document.lm2:80827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80827) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c014020c2c7620ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80576)

  **Call shape [`ncmpi_bput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80576):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_int(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3424) · [LMX adapter: document.lm2:80559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80559) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d905af63014756ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80686)

  **Call shape [`ncmpi_bput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80686):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_long(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3463) · [LMX adapter: document.lm2:80669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80669) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7fe2a42d4c487279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80808)

  **Call shape [`ncmpi_bput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80808):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3439) · [LMX adapter: document.lm2:80791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80791) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_64f453586dacbf43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80650)

  **Call shape [`ncmpi_bput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80650):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3414) · [LMX adapter: document.lm2:80633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80633) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ae2e392406aeed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80343)

  **Call shape [`ncmpi_bput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80343):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_short(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3419) · [LMX adapter: document.lm2:80326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80326) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5a54203c205d7000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80415)

  **Call shape [`ncmpi_bput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80415):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_text(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3409) · [LMX adapter: document.lm2:80398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80398) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4ae8332206fcd2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80613)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_bput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80613):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3445) · [LMX adapter: document.lm2:80595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80595) · [pnetcdf.h.in:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3448) · [LMX adapter: document.lm2:80595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81893032d9402dcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80744)

  **Call shape [`ncmpi_bput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80744):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3458) · [LMX adapter: document.lm2:80727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80727) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_783ce3aa1892fa46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81295)

  **Call shape [`ncmpi_bput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81295):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3468) · [LMX adapter: document.lm2:81278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81278) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aac5faca08c156a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80540)

  **Call shape [`ncmpi_bput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80540):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3453) · [LMX adapter: document.lm2:80523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80523) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_aa88babd117fec23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L80477)

  Begin of nonblocking {iput,iget}_varn{kind}

  **Call shape [`ncmpi_iput_varn`](../../docs/core_catalog/bindings/document.lm2#L80477):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn(input_ncid input_varid input_num input_starts input_counts input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3255) · [LMX adapter: document.lm2:80434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80434) · [pnetcdf.h.in:3258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3258) · [LMX adapter: document.lm2:80434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca23d5acce988e8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80393)

  **Call shape [`ncmpi_iput_varn_double`](../../docs/core_catalog/bindings/document.lm2#L80393):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_double(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3293) · [LMX adapter: document.lm2:80362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80362) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c5ff7eac7031f2ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80858)

  **Call shape [`ncmpi_iput_varn_float`](../../docs/core_catalog/bindings/document.lm2#L80858):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_float(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3288) · [LMX adapter: document.lm2:80827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80827) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8d9a6a710a8cc91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80590)

  **Call shape [`ncmpi_iput_varn_int`](../../docs/core_catalog/bindings/document.lm2#L80590):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_int(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3283) · [LMX adapter: document.lm2:80559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80559) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1c150a1c02d3125e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80700)

  **Call shape [`ncmpi_iput_varn_long`](../../docs/core_catalog/bindings/document.lm2#L80700):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_long(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3322) · [LMX adapter: document.lm2:80669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80669) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0771494c9081926b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80822)

  **Call shape [`ncmpi_iput_varn_longlong`](../../docs/core_catalog/bindings/document.lm2#L80822):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_longlong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3298) · [LMX adapter: document.lm2:80791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80791) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b4c198ed06fb82d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80664)

  **Call shape [`ncmpi_iput_varn_schar`](../../docs/core_catalog/bindings/document.lm2#L80664):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_schar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3273) · [LMX adapter: document.lm2:80633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80633) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db1d7acf14896c7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80357)

  **Call shape [`ncmpi_iput_varn_short`](../../docs/core_catalog/bindings/document.lm2#L80357):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_short(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3278) · [LMX adapter: document.lm2:80326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80326) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_261a3a42a1b6b0d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80429)

  **Call shape [`ncmpi_iput_varn_text`](../../docs/core_catalog/bindings/document.lm2#L80429):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_text(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3268) · [LMX adapter: document.lm2:80398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80398) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_44d0820f30926459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80628)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_varn_uchar`](../../docs/core_catalog/bindings/document.lm2#L80628):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uchar(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3304) · [LMX adapter: document.lm2:80595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80595) · [pnetcdf.h.in:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3307) · [LMX adapter: document.lm2:80595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58b33d86e362f18c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80758)

  **Call shape [`ncmpi_iput_varn_uint`](../../docs/core_catalog/bindings/document.lm2#L80758):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_uint(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3317) · [LMX adapter: document.lm2:80727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80727) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_47818c2057219698).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81309)

  **Call shape [`ncmpi_iput_varn_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81309):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ulonglong(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3327) · [LMX adapter: document.lm2:81278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81278) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8991e283b28fad1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80554)

  **Call shape [`ncmpi_iput_varn_ushort`](../../docs/core_catalog/bindings/document.lm2#L80554):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varn_ushort(input_ncid input_varid input_num input_starts input_counts input_op input_req)
  ```

  Source: [pnetcdf.h.in:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3312) · [LMX adapter: document.lm2:80523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80523) · [var_getput.m4:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_620b7342745f272d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L93582)

  skip all mput/mget APIs as Fortran cannot handle array of buffers

  **Call shape [`ncmpi_mput_var`](../../docs/core_catalog/bindings/document.lm2#L93582):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var(input_ncid input_num input_varids input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3479) · [LMX adapter: document.lm2:93563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93563) · [pnetcdf.h.in:3482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3482) · [LMX adapter: document.lm2:93563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93563)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5bd5328a709ce3f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L93132)

  **Call shape [`ncmpi_mput_var1`](../../docs/core_catalog/bindings/document.lm2#L93132):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1(input_ncid input_num input_varids input_starts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3553) · [LMX adapter: document.lm2:93111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93111) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b1ec5bb6578e2102).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L93148)

  **Call shape [`ncmpi_mput_var1_all`](../../docs/core_catalog/bindings/document.lm2#L93148):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_all(input_ncid input_num input_varids input_starts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3557) · [LMX adapter: document.lm2:93111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93111) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_29039778508dcdce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89144)

  **Call shape [`ncmpi_mput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L89144):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3625) · [LMX adapter: document.lm2:89129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89129) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6ccc3eac32ec02a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89156)

  **Call shape [`ncmpi_mput_var1_double_all`](../../docs/core_catalog/bindings/document.lm2#L89156):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_double_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3628) · [LMX adapter: document.lm2:89129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89129) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e29ecdca9278d953).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89208)

  **Call shape [`ncmpi_mput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L89208):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3618) · [LMX adapter: document.lm2:89193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89193) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_047179a3394e4fa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89220)

  **Call shape [`ncmpi_mput_var1_float_all`](../../docs/core_catalog/bindings/document.lm2#L89220):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_float_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3621) · [LMX adapter: document.lm2:89193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89193) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d8b474916c3d9e47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L89272)

  **Call shape [`ncmpi_mput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L89272):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3597) · [LMX adapter: document.lm2:89257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89257) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d7812b94c1fe4c7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L89284)

  **Call shape [`ncmpi_mput_var1_int_all`](../../docs/core_catalog/bindings/document.lm2#L89284):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_int_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3600) · [LMX adapter: document.lm2:89257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89257) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5c78998e3a32efef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L89336)

  **Call shape [`ncmpi_mput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L89336):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3611) · [LMX adapter: document.lm2:89321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89321) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2dca88be62e59e28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L89348)

  **Call shape [`ncmpi_mput_var1_long_all`](../../docs/core_catalog/bindings/document.lm2#L89348):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_long_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3614) · [LMX adapter: document.lm2:89321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89321) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3d214542fac561ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L89401)

  **Call shape [`ncmpi_mput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L89401):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3632) · [LMX adapter: document.lm2:89385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89385) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5fb26715c98c84ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89414)

  **Call shape [`ncmpi_mput_var1_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89414):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_longlong_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3635) · [LMX adapter: document.lm2:89385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89385) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b954087e6cec09b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L92715)

  **Call shape [`ncmpi_mput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L92715):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3569) · [LMX adapter: document.lm2:92699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92699) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c49a2ae9e11f5988).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92728)

  **Call shape [`ncmpi_mput_var1_schar_all`](../../docs/core_catalog/bindings/document.lm2#L92728):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_schar_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3572) · [LMX adapter: document.lm2:92699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92699) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d3cc024f1d24a0ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L92780)

  **Call shape [`ncmpi_mput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L92780):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3583) · [LMX adapter: document.lm2:92765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92765) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f4675bd1cae52378).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L92792)

  **Call shape [`ncmpi_mput_var1_short_all`](../../docs/core_catalog/bindings/document.lm2#L92792):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_short_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3586) · [LMX adapter: document.lm2:92765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92765) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4ee7b4edc2cccbee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L89080)

  **Call shape [`ncmpi_mput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L89080):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3562) · [LMX adapter: document.lm2:89065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89065) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6121ce1624ebd00d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L89092)

  **Call shape [`ncmpi_mput_var1_text_all`](../../docs/core_catalog/bindings/document.lm2#L89092):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_text_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3565) · [LMX adapter: document.lm2:89065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89065) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e87946d5949e3cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L92847)

  **Call shape [`ncmpi_mput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L92847):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3576) · [LMX adapter: document.lm2:92831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92831) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5591b6a446a12a04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92860)

  **Call shape [`ncmpi_mput_var1_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L92860):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uchar_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3579) · [LMX adapter: document.lm2:92831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92831) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5c63ff4258e41a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L92915)

  **Call shape [`ncmpi_mput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L92915):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3604) · [LMX adapter: document.lm2:92899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92899) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_40c29cafc6ff46f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92928)

  **Call shape [`ncmpi_mput_var1_uint_all`](../../docs/core_catalog/bindings/document.lm2#L92928):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_uint_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3607) · [LMX adapter: document.lm2:92899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92899) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e97c9eb0a22e609b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92983)

  **Call shape [`ncmpi_mput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L92983):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3639) · [LMX adapter: document.lm2:92967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92967) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bb608f75ecf136f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92996)

  **Call shape [`ncmpi_mput_var1_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L92996):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ulonglong_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3642) · [LMX adapter: document.lm2:92967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92967) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_87e5622189b3f798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L93051)

  **Call shape [`ncmpi_mput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L93051):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3590) · [LMX adapter: document.lm2:93035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93035) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_806b2f9e577744e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93064)

  **Call shape [`ncmpi_mput_var1_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93064):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var1_ushort_all(input_ncid input_num input_varids input_starts input_buf)
  ```

  Source: [pnetcdf.h.in:3593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3593) · [LMX adapter: document.lm2:93035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93035) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_86f7aaf380ae2f42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L93596)

  **Call shape [`ncmpi_mput_var_all`](../../docs/core_catalog/bindings/document.lm2#L93596):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_all(input_ncid input_num input_varids input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3486) · [LMX adapter: document.lm2:93563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93563) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_be85d52947ce11f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L88785)

  **Call shape [`ncmpi_mput_var_double`](../../docs/core_catalog/bindings/document.lm2#L88785):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3536) · [LMX adapter: document.lm2:88773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88773) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_27a3fd26a13c4471).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88795)

  **Call shape [`ncmpi_mput_var_double_all`](../../docs/core_catalog/bindings/document.lm2#L88795):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_double_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3538) · [LMX adapter: document.lm2:88773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88773) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56325266dff6a566).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L88839)

  **Call shape [`ncmpi_mput_var_float`](../../docs/core_catalog/bindings/document.lm2#L88839):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3531) · [LMX adapter: document.lm2:88827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88827) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b427e7f9c9a6acf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88849)

  **Call shape [`ncmpi_mput_var_float_all`](../../docs/core_catalog/bindings/document.lm2#L88849):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_float_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3533) · [LMX adapter: document.lm2:88827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88827) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7d6de66e1037f8ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L88893)

  **Call shape [`ncmpi_mput_var_int`](../../docs/core_catalog/bindings/document.lm2#L88893):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int(input_ncid input_num input_varids input_buf)
  ```

  <a id="worked-capi_a9191ae210bf2798"></a>
  **LMX example · `ncmpi_mput_var_int`**

  Check whether `ncmpi_mput_var_int` succeeded.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_mput_var_int(ncid num varids buf)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  Source: [pnetcdf.h.in:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3516) · [LMX adapter: document.lm2:88881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88881) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9191ae210bf2798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88903)

  **Call shape [`ncmpi_mput_var_int_all`](../../docs/core_catalog/bindings/document.lm2#L88903):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_int_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3518) · [LMX adapter: document.lm2:88881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88881) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3881825fe64f4b7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L88947)

  **Call shape [`ncmpi_mput_var_long`](../../docs/core_catalog/bindings/document.lm2#L88947):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3526) · [LMX adapter: document.lm2:88935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88935) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee9708e2c7aa0faf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L88957)

  **Call shape [`ncmpi_mput_var_long_all`](../../docs/core_catalog/bindings/document.lm2#L88957):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_long_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3528) · [LMX adapter: document.lm2:88935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88935) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab378e11f8fa7604).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L89002)

  **Call shape [`ncmpi_mput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L89002):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3541) · [LMX adapter: document.lm2:88989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88989) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e1302ba884922d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89013)

  **Call shape [`ncmpi_mput_var_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89013):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_longlong_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3543) · [LMX adapter: document.lm2:88989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88989) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0f99a1b1b54bb835).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93224)

  **Call shape [`ncmpi_mput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L93224):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3495) · [LMX adapter: document.lm2:93211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93211) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_120135ff0240f097).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93235)

  **Call shape [`ncmpi_mput_var_schar_all`](../../docs/core_catalog/bindings/document.lm2#L93235):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_schar_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3497) · [LMX adapter: document.lm2:93211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93211) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5eca4c1663e70361).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L93279)

  **Call shape [`ncmpi_mput_var_short`](../../docs/core_catalog/bindings/document.lm2#L93279):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3505) · [LMX adapter: document.lm2:93267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93267) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cd5f09e65b682db5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93289)

  **Call shape [`ncmpi_mput_var_short_all`](../../docs/core_catalog/bindings/document.lm2#L93289):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_short_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3507) · [LMX adapter: document.lm2:93267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93267) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ffafb57306d9ccbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L88731)

  **Call shape [`ncmpi_mput_var_text`](../../docs/core_catalog/bindings/document.lm2#L88731):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3490) · [LMX adapter: document.lm2:88719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88719) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed513f3a1a9ddfc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L88741)

  **Call shape [`ncmpi_mput_var_text_all`](../../docs/core_catalog/bindings/document.lm2#L88741):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_text_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3492) · [LMX adapter: document.lm2:88719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88719) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5df81223e49c69d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93336)

  **Call shape [`ncmpi_mput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L93336):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3500) · [LMX adapter: document.lm2:93323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93323) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_caefc7ebec2d866b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93347)

  **Call shape [`ncmpi_mput_var_uchar_all`](../../docs/core_catalog/bindings/document.lm2#L93347):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uchar_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3502) · [LMX adapter: document.lm2:93323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93323) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_67d3959dfe33c4f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93394)

  **Call shape [`ncmpi_mput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L93394):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3521) · [LMX adapter: document.lm2:93381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93381) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dbe40954e08404f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93405)

  **Call shape [`ncmpi_mput_var_uint_all`](../../docs/core_catalog/bindings/document.lm2#L93405):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_uint_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3523) · [LMX adapter: document.lm2:93381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93381) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f4f9bf8f37cba5dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93452)

  **Call shape [`ncmpi_mput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L93452):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3546) · [LMX adapter: document.lm2:93439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93439) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3b194bb6756ac14e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93463)

  **Call shape [`ncmpi_mput_var_ulonglong_all`](../../docs/core_catalog/bindings/document.lm2#L93463):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ulonglong_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3549) · [LMX adapter: document.lm2:93439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93439) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a71314a91d1af58e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93510)

  **Call shape [`ncmpi_mput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L93510):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3510) · [LMX adapter: document.lm2:93497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93497) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c21d5057ee8891c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93521)

  **Call shape [`ncmpi_mput_var_ushort_all`](../../docs/core_catalog/bindings/document.lm2#L93521):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_var_ushort_all(input_ncid input_num input_varids input_buf)
  ```

  Source: [pnetcdf.h.in:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3512) · [LMX adapter: document.lm2:93497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93497) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2924ceb34ed2495).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L92062)

  **Call shape [`ncmpi_mput_vara`](../../docs/core_catalog/bindings/document.lm2#L92062):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara(input_ncid input_num input_varids input_starts input_counts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3647) · [LMX adapter: document.lm2:92039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92039) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7b5734aaf96e4c8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L92080)

  **Call shape [`ncmpi_mput_vara_all`](../../docs/core_catalog/bindings/document.lm2#L92080):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_all(input_ncid input_num input_varids input_starts input_counts input_buf input_bufcounts input_datatypes)
  ```

  Source: [pnetcdf.h.in:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3651) · [LMX adapter: document.lm2:92039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-92039) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_be8571905251b77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L90648)

  **Call shape [`ncmpi_mput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L90648):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3737) · [LMX adapter: document.lm2:90631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90631) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5ed373b6f62bd2d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L90662)

  **Call shape [`ncmpi_mput_vara_double_all`](../../docs/core_catalog/bindings/document.lm2#L90662):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_double_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3741) · [LMX adapter: document.lm2:90631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90631) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cc6f85240548d50e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89666)

  **Call shape [`ncmpi_mput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L89666):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3728) · [LMX adapter: document.lm2:89649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89649) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_425357da1b815113).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L89680)

  **Call shape [`ncmpi_mput_vara_float_all`](../../docs/core_catalog/bindings/document.lm2#L89680):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_float_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3732) · [LMX adapter: document.lm2:89649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89649) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c97288c53a592b37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L90684)

  **Call shape [`ncmpi_mput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L90684):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3701) · [LMX adapter: document.lm2:90667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90667) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_022e27cad8f3e3a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L90698)

  **Call shape [`ncmpi_mput_vara_int_all`](../../docs/core_catalog/bindings/document.lm2#L90698):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_int_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3705) · [LMX adapter: document.lm2:90667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90667) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2922e1089722c0e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L91926)

  **Call shape [`ncmpi_mput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L91926):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3719) · [LMX adapter: document.lm2:91909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91909) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a96c78737da3d21c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L91940)

  **Call shape [`ncmpi_mput_vara_long_all`](../../docs/core_catalog/bindings/document.lm2#L91940):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_long_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3723) · [LMX adapter: document.lm2:91909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-91909) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56a2e72f2fdf3519).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89881)

  **Call shape [`ncmpi_mput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L89881):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3746) · [LMX adapter: document.lm2:89863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89863) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0a264825965e6993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89896)

  **Call shape [`ncmpi_mput_vara_longlong_all`](../../docs/core_catalog/bindings/document.lm2#L89896):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_longlong_all(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3750) · [LMX adapter: document.lm2:89863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-89863) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8237a09ce5972cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L90043)

  **Call shape [`ncmpi_mput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L90043):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_mput_vara_schar(input_ncid input_num input_varids input_starts input_counts input_buf)
  ```

  Source: [pnetcdf.h.in:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3665) · [LMX adapter: document.lm2:90025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90025) · [var_getput.m4:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7fd8a90bd957d88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### One element

The index contains one coordinate for each variable dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `indexp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L74336)

  Write one value.

  **Call shape [`nc_put_var1`](../../docs/core_catalog/bindings/document.lm2#L74336):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1(input_ncid input_varid input_indexp input_op)
  ```

  <a id="worked-capi_0e65af8e3e8bb5d8"></a>
  **LMX example · `nc_put_var1`**

  Check whether `nc_put_var1` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_put_var1(ncid varid indexp op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-783)

  Source: [netcdf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-904) · [LMX adapter: document.lm2:74324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74324) · [netcdf.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-906) · [LMX adapter: document.lm2:74324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0e65af8e3e8bb5d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L72194)

  **Call shape [`nc_put_var1_double`](../../docs/core_catalog/bindings/document.lm2#L72194):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_double(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-831)

  Source: [netcdf.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1330) · [LMX adapter: document.lm2:72183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72183) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_26c7b209d53cd3a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L72210)

  **Call shape [`nc_put_var1_float`](../../docs/core_catalog/bindings/document.lm2#L72210):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_float(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-825)

  Source: [netcdf.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1324) · [LMX adapter: document.lm2:72199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72199) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0f3fb3be19ae7fba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L72226)

  **Call shape [`nc_put_var1_int`](../../docs/core_catalog/bindings/document.lm2#L72226):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_int(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-813)

  Source: [netcdf.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1312) · [LMX adapter: document.lm2:72215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72215) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7a60a4a0c99ebb1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L72242)

  **Call shape [`nc_put_var1_long`](../../docs/core_catalog/bindings/document.lm2#L72242):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_long(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-819)

  Source: [netcdf.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1318) · [LMX adapter: document.lm2:72231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72231) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_79325b498fb649ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L72258)

  **Call shape [`nc_put_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L72258):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_longlong(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-855)

  Source: [netcdf.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1352) · [LMX adapter: document.lm2:72247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72247) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f36296f0dde88893).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L72274)

  **Call shape [`nc_put_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L72274):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_schar(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-795)

  Source: [netcdf.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1296) · [LMX adapter: document.lm2:72263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72263) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72469a1f8411edef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L72290)

  **Call shape [`nc_put_var1_short`](../../docs/core_catalog/bindings/document.lm2#L72290):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_short(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-807)

  Source: [netcdf.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1304) · [LMX adapter: document.lm2:72279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72279) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d02c41003ebfc26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L72178)

  **Call shape [`nc_put_var1_string`](../../docs/core_catalog/bindings/document.lm2#L72178):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_string(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-867)

  Source: [netcdf.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1368) · [LMX adapter: document.lm2:72167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72167) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e498384723b9fabe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L72162)

  Begin {put,get}_var1

  **Call shape [`nc_put_var1_text`](../../docs/core_catalog/bindings/document.lm2#L72162):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_text(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-789)

  Source: [netcdf.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1279) · [LMX adapter: document.lm2:72150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72150) · [netcdf.h:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1282) · [LMX adapter: document.lm2:72150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ef2193a767e418f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74258)

  **Call shape [`nc_put_var1_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74258):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ubyte(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-837)

  Source: [netcdf.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1909) · [LMX adapter: document.lm2:74246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74246) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ad25bf415c38d35c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74268)

  **Call shape [`nc_put_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L74268):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uchar(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-801)

  Source: [netcdf.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1288) · [LMX adapter: document.lm2:74246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74246) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c44ce604ae02b3f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74285)

  **Call shape [`nc_put_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L74285):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_uint(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-849)

  Source: [netcdf.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1344) · [LMX adapter: document.lm2:74273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74273) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fd5505d3f5ae778d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74302)

  **Call shape [`nc_put_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74302):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ulonglong(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-861)

  Source: [netcdf.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1360) · [LMX adapter: document.lm2:74290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74290) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_167dbf546830a2aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74319)

  **Call shape [`nc_put_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L74319):**

  ```lm2
  document\netcdf\netcdf\nc_put_var1_ushort(input_ncid input_varid input_indexp input_op)
  ```

  **C implementation:** [dvarput.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-843)

  Source: [netcdf.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1336) · [LMX adapter: document.lm2:74307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74307) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1be12ab7e20fbbab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L82861)

  **Call shape [`ncmpi_bput_var1`](../../docs/core_catalog/bindings/document.lm2#L82861):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2437) · [LMX adapter: document.lm2:82841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82841) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_51a115799f68939a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82237)

  **Call shape [`ncmpi_bput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82237):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_double(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2461) · [LMX adapter: document.lm2:82223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82223) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_021cb39af5fb1ccb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82292)

  **Call shape [`ncmpi_bput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82292):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_float(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2457) · [LMX adapter: document.lm2:82278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82278) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb684facb21d822c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82347)

  **Call shape [`ncmpi_bput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82347):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_int(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2453) · [LMX adapter: document.lm2:82333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82333) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d56dd4ed6e651ce1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82402)

  **Call shape [`ncmpi_bput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82402):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2524) · [LMX adapter: document.lm2:82388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82388) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b225f0e9ba32de2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82457)

  **Call shape [`ncmpi_bput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82457):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_longlong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2465) · [LMX adapter: document.lm2:82443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82443) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3ae284f816cd1391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82512)

  **Call shape [`ncmpi_bput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82512):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_schar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2445) · [LMX adapter: document.lm2:82498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82498) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1f1959a41ff1778c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82567)

  **Call shape [`ncmpi_bput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82567):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_short(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2449) · [LMX adapter: document.lm2:82553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82553) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d6a295b4e936b586).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82182)

  **Call shape [`ncmpi_bput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82182):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_text(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2441) · [LMX adapter: document.lm2:82168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82168) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cbfe2c7b99d06fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82623)

  **Call shape [`ncmpi_bput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82623):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uchar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2512) · [LMX adapter: document.lm2:82609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82609) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ad74cf63ecd011c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82679)

  **Call shape [`ncmpi_bput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82679):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_uint(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2520) · [LMX adapter: document.lm2:82665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82665) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ab256124765df0a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82734)

  **Call shape [`ncmpi_bput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82734):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ulonglong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2528) · [LMX adapter: document.lm2:82720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82720) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_68b8994c75aad0b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82789)

  **Call shape [`ncmpi_bput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82789):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var1_ushort(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2516) · [LMX adapter: document.lm2:82775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82775) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d84ab7267d226bb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L82877)

  Begin {iput,iget,bput}_var1

  **Call shape [`ncmpi_iput_var1`](../../docs/core_catalog/bindings/document.lm2#L82877):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1(input_ncid input_varid input_start input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2369) · [LMX adapter: document.lm2:82841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82841) · [pnetcdf.h.in:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2372) · [LMX adapter: document.lm2:82841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4dbe572680b2dcd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82248)

  **Call shape [`ncmpi_iput_var1_double`](../../docs/core_catalog/bindings/document.lm2#L82248):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_double(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2397) · [LMX adapter: document.lm2:82223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82223) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_46de9dc137341655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82303)

  **Call shape [`ncmpi_iput_var1_float`](../../docs/core_catalog/bindings/document.lm2#L82303):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_float(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2393) · [LMX adapter: document.lm2:82278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82278) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_049fc9ac1a690695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82358)

  **Call shape [`ncmpi_iput_var1_int`](../../docs/core_catalog/bindings/document.lm2#L82358):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_int(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2389) · [LMX adapter: document.lm2:82333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82333) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9db224411a5cc374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82413)

  **Call shape [`ncmpi_iput_var1_long`](../../docs/core_catalog/bindings/document.lm2#L82413):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_long(input_ncid input_varid input_start input_ip input_req)
  ```

  Source: [pnetcdf.h.in:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2484) · [LMX adapter: document.lm2:82388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82388) · [pnetcdf.m4:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ff1779ab906bf0e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82468)

  **Call shape [`ncmpi_iput_var1_longlong`](../../docs/core_catalog/bindings/document.lm2#L82468):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_longlong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2401) · [LMX adapter: document.lm2:82443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82443) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_437285a9aca35ebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82523)

  **Call shape [`ncmpi_iput_var1_schar`](../../docs/core_catalog/bindings/document.lm2#L82523):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_schar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2381) · [LMX adapter: document.lm2:82498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82498) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4f5f57d04c778f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82578)

  **Call shape [`ncmpi_iput_var1_short`](../../docs/core_catalog/bindings/document.lm2#L82578):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_short(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2385) · [LMX adapter: document.lm2:82553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82553) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_deaa57d098ca5c51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82193)

  **Call shape [`ncmpi_iput_var1_text`](../../docs/core_catalog/bindings/document.lm2#L82193):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_text(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2377) · [LMX adapter: document.lm2:82168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82168) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8870a47df253e8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82635)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_var1_uchar`](../../docs/core_catalog/bindings/document.lm2#L82635):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uchar(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2469) · [LMX adapter: document.lm2:82609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82609) · [pnetcdf.h.in:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2472) · [LMX adapter: document.lm2:82609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e055cbd3e81e8f16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82690)

  **Call shape [`ncmpi_iput_var1_uint`](../../docs/core_catalog/bindings/document.lm2#L82690):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_uint(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2480) · [LMX adapter: document.lm2:82665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82665) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d1c69b60249d319f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82745)

  **Call shape [`ncmpi_iput_var1_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L82745):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ulonglong(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2488) · [LMX adapter: document.lm2:82720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82720) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3e214239e5956670).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82800)

  **Call shape [`ncmpi_iput_var1_ushort`](../../docs/core_catalog/bindings/document.lm2#L82800):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var1_ushort(input_ncid input_varid input_start input_op input_req)
  ```

  Source: [pnetcdf.h.in:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2476) · [LMX adapter: document.lm2:82775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-82775) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d191781d86c422e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Rectangular blocks

start specifies the origin; count gives the number of elements along each axis.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op`, `value` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73962)

  **Call shape [`NC_RO_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73962):**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_vara(input_ncid input_varid input_start input_count input_value input_arg6)
  ```

  **C implementation:** [dreadonly.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-168)

  Source: [netcdf_dispatch.h.in:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-179) · [LMX adapter: document.lm2:73946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73946) · [dreadonly.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2a9b435e0f2014c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73941)

  Write an array of values.

  **Call shape [`nc_put_vara`](../../docs/core_catalog/bindings/document.lm2#L73941):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara(input_ncid input_varid input_startp input_countp input_op)
  ```

  <a id="worked-capi_c839cd27849faf59"></a>
  **LMX example · `nc_put_vara`**

  Check whether `nc_put_vara` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_put_vara(ncid varid startp countp op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-633)

  Source: [netcdf.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-913) · [LMX adapter: document.lm2:73927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73927) · [netcdf.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-915) · [LMX adapter: document.lm2:73927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c839cd27849faf59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L72345)

  **Call shape [`nc_put_vara_double`](../../docs/core_catalog/bindings/document.lm2#L72345):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_double(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-702)

  Source: [netcdf.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1435) · [LMX adapter: document.lm2:72332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72332) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db39e07f68c68dfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L72363)

  **Call shape [`nc_put_vara_float`](../../docs/core_catalog/bindings/document.lm2#L72363):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_float(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-694)

  Source: [netcdf.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1427) · [LMX adapter: document.lm2:72350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72350) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2879f84372d9381a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L72381)

  **Call shape [`nc_put_vara_int`](../../docs/core_catalog/bindings/document.lm2#L72381):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_int(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-678)

  Source: [netcdf.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1411) · [LMX adapter: document.lm2:72368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72368) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_41e96f4e4d6a1f0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L72399)

  **Call shape [`nc_put_vara_long`](../../docs/core_catalog/bindings/document.lm2#L72399):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_long(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-686)

  Source: [netcdf.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1419) · [LMX adapter: document.lm2:72386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72386) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_37698ac5061b2777).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L72417)

  **Call shape [`nc_put_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L72417):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_longlong(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-734)

  Source: [netcdf.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1459) · [LMX adapter: document.lm2:72404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72404) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bdcb7fab8a1299e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L73816)

  **Call shape [`nc_put_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L73816):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_schar(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-654)

  Source: [netcdf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1395) · [LMX adapter: document.lm2:73803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73803) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_580e5594aefd24d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73834)

  **Call shape [`nc_put_vara_short`](../../docs/core_catalog/bindings/document.lm2#L73834):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_short(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-670)

  Source: [netcdf.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1403) · [LMX adapter: document.lm2:73821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73821) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_04cf3ef355159d95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L72327)

  **Call shape [`nc_put_vara_string`](../../docs/core_catalog/bindings/document.lm2#L72327):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_string(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-750)

  Source: [netcdf.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1475) · [LMX adapter: document.lm2:72314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72314) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_07f58ba0a17c0142).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L72309)

  Begin {put,get}_vara

  **Call shape [`nc_put_vara_text`](../../docs/core_catalog/bindings/document.lm2#L72309):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_text(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-646)

  Source: [netcdf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1376) · [LMX adapter: document.lm2:72295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72295) · [netcdf.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1379) · [LMX adapter: document.lm2:72295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72295)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e759c4be5d2e7508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73853)

  **Call shape [`nc_put_vara_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73853):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ubyte(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-710)

  Source: [netcdf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1915) · [LMX adapter: document.lm2:73839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73839) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_63fc7bedf91e7e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73865)

  **Call shape [`nc_put_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L73865):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uchar(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-662)

  Source: [netcdf.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1387) · [LMX adapter: document.lm2:73839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73839) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7456a781804fc3fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L73884)

  **Call shape [`nc_put_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L73884):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_uint(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-726)

  Source: [netcdf.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1451) · [LMX adapter: document.lm2:73870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73870) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e79a39c52e3c98a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73903)

  **Call shape [`nc_put_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73903):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ulonglong(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-742)

  Source: [netcdf.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1467) · [LMX adapter: document.lm2:73889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73889) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_16f535464358e122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L73922)

  **Call shape [`nc_put_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L73922):**

  ```lm2
  document\netcdf\netcdf\nc_put_vara_ushort(input_ncid input_varid input_startp input_countp input_op)
  ```

  **C implementation:** [dvarput.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-718)

  Source: [netcdf.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1443) · [LMX adapter: document.lm2:73908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73908) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3c567c40cf6750d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L83766)

  **Call shape [`ncmpi_bput_vara`](../../docs/core_catalog/bindings/document.lm2#L83766):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2735) · [LMX adapter: document.lm2:83744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83744) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ca7a8b9c1f8f829).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83094)

  **Call shape [`ncmpi_bput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83094):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_double(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2760) · [LMX adapter: document.lm2:83078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83078) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fe6178f3366f5f94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83157)

  **Call shape [`ncmpi_bput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83157):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_float(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2756) · [LMX adapter: document.lm2:83141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83141) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f8e02ec5f3a07220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83220)

  **Call shape [`ncmpi_bput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83220):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_int(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2752) · [LMX adapter: document.lm2:83204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83204) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f976fe3ceda9f68e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83283)

  **Call shape [`ncmpi_bput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83283):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_long(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2824) · [LMX adapter: document.lm2:83267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83267) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dccddb57c7b3892e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83346)

  **Call shape [`ncmpi_bput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83346):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_longlong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2764) · [LMX adapter: document.lm2:83330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83330) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6c5340f1a4ecd6e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83409)

  **Call shape [`ncmpi_bput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83409):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_schar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2740) · [LMX adapter: document.lm2:83393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83393) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_df6cffa322f78176).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83472)

  **Call shape [`ncmpi_bput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83472):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_short(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2748) · [LMX adapter: document.lm2:83456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83456) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a491cc9affebf042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83031)

  **Call shape [`ncmpi_bput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83031):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_text(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2744) · [LMX adapter: document.lm2:83015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83015) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_17ec7d33e3de1475).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83536)

  **Call shape [`ncmpi_bput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83536):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uchar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2812) · [LMX adapter: document.lm2:83520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83520) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_37df0793dba63f20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83600)

  **Call shape [`ncmpi_bput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83600):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_uint(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2820) · [LMX adapter: document.lm2:83584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83584) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_01b4f6891d726aef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83663)

  **Call shape [`ncmpi_bput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83663):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ulonglong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2828) · [LMX adapter: document.lm2:83647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83647) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e849d8fad15bba3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83726)

  **Call shape [`ncmpi_bput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83726):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vara_ushort(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2816) · [LMX adapter: document.lm2:83710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83710) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ca0c10b91cbb7220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L83784)

  Begin {iput,iget,bput}_vara

  **Call shape [`ncmpi_iput_vara`](../../docs/core_catalog/bindings/document.lm2#L83784):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara(input_ncid input_varid input_start input_count input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2666) · [LMX adapter: document.lm2:83744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83744) · [pnetcdf.h.in:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2669) · [LMX adapter: document.lm2:83744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83744)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3bc5df134be2ac0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83107)

  **Call shape [`ncmpi_iput_vara_double`](../../docs/core_catalog/bindings/document.lm2#L83107):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_double(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2694) · [LMX adapter: document.lm2:83078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83078) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b520fc7cec1ecf09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83170)

  **Call shape [`ncmpi_iput_vara_float`](../../docs/core_catalog/bindings/document.lm2#L83170):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_float(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2690) · [LMX adapter: document.lm2:83141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83141) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5132b6c508d7674e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83233)

  **Call shape [`ncmpi_iput_vara_int`](../../docs/core_catalog/bindings/document.lm2#L83233):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_int(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2686) · [LMX adapter: document.lm2:83204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83204) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_73a38b82e2d74157).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83296)

  **Call shape [`ncmpi_iput_vara_long`](../../docs/core_catalog/bindings/document.lm2#L83296):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_long(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2783) · [LMX adapter: document.lm2:83267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83267) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0bab6108cb44c3cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83359)

  **Call shape [`ncmpi_iput_vara_longlong`](../../docs/core_catalog/bindings/document.lm2#L83359):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_longlong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2698) · [LMX adapter: document.lm2:83330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83330) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fa47e0762a88dee0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83422)

  **Call shape [`ncmpi_iput_vara_schar`](../../docs/core_catalog/bindings/document.lm2#L83422):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_schar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2674) · [LMX adapter: document.lm2:83393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83393) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b4c773066ac9b997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83485)

  **Call shape [`ncmpi_iput_vara_short`](../../docs/core_catalog/bindings/document.lm2#L83485):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_short(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2682) · [LMX adapter: document.lm2:83456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83456) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f5b5950f917fb5b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83044)

  **Call shape [`ncmpi_iput_vara_text`](../../docs/core_catalog/bindings/document.lm2#L83044):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_text(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2678) · [LMX adapter: document.lm2:83015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83015) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_397b04466ed8e9b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83550)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_vara_uchar`](../../docs/core_catalog/bindings/document.lm2#L83550):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uchar(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2768) · [LMX adapter: document.lm2:83520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83520) · [pnetcdf.h.in:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2771) · [LMX adapter: document.lm2:83520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83520)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a7fef58c33f7351b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83613)

  **Call shape [`ncmpi_iput_vara_uint`](../../docs/core_catalog/bindings/document.lm2#L83613):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_uint(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2779) · [LMX adapter: document.lm2:83584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83584) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_00919b6beadb550c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83676)

  **Call shape [`ncmpi_iput_vara_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L83676):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ulonglong(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2787) · [LMX adapter: document.lm2:83647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83647) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4024064b9c7c710f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83739)

  **Call shape [`ncmpi_iput_vara_ushort`](../../docs/core_catalog/bindings/document.lm2#L83739):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vara_ushort(input_ncid input_varid input_start input_count input_op input_req)
  ```

  Source: [pnetcdf.h.in:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2775) · [LMX adapter: document.lm2:83710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83710) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_533b3c55e88076bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Strided blocks

stride selects the distance between adjacent elements along each file dimension.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `stridep` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L73428)

  Write slices of an array of values.

  **Call shape [`nc_put_vars`](../../docs/core_catalog/bindings/document.lm2#L73428):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  <a id="worked-capi_cbe044c35f1a5049"></a>
  **LMX example · `nc_put_vars`**

  Check whether `nc_put_vars` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_put_vars(ncid varid startp countp stridep op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1048)

  Source: [netcdf.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-923) · [LMX adapter: document.lm2:73411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73411) · [netcdf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-925) · [LMX adapter: document.lm2:73411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73411)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbe044c35f1a5049).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73178)

  **Call shape [`nc_put_vars_double`](../../docs/core_catalog/bindings/document.lm2#L73178):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1124)

  Source: [netcdf.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1556) · [LMX adapter: document.lm2:73162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73162) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5d4cd1806a999c41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73199)

  **Call shape [`nc_put_vars_float`](../../docs/core_catalog/bindings/document.lm2#L73199):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1114)

  Source: [netcdf.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1546) · [LMX adapter: document.lm2:73183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73183) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1679ba527cf90511).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73220)

  **Call shape [`nc_put_vars_int`](../../docs/core_catalog/bindings/document.lm2#L73220):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1094)

  Source: [netcdf.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1526) · [LMX adapter: document.lm2:73204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73204) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5eed9b0e07b8eebc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73241)

  **Call shape [`nc_put_vars_long`](../../docs/core_catalog/bindings/document.lm2#L73241):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1104)

  Source: [netcdf.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1536) · [LMX adapter: document.lm2:73225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73225) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_785bd341612e8110).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73262)

  **Call shape [`nc_put_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L73262):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1164)

  Source: [netcdf.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1586) · [LMX adapter: document.lm2:73246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73246) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4a27ddb5070b4ab1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73283)

  **Call shape [`nc_put_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L73283):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1065)

  Source: [netcdf.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1506) · [LMX adapter: document.lm2:73267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73267) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_55a7138402b39aed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73304)

  **Call shape [`nc_put_vars_short`](../../docs/core_catalog/bindings/document.lm2#L73304):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1084)

  Source: [netcdf.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1516) · [LMX adapter: document.lm2:73288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73288) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_37079110469ab295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73157)

  **Call shape [`nc_put_vars_string`](../../docs/core_catalog/bindings/document.lm2#L73157):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1184)

  Source: [netcdf.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1606) · [LMX adapter: document.lm2:73141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73141) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab2d03b39bb6276f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73136)

  Begin {put,get}_vars

  **Call shape [`nc_put_vars_text`](../../docs/core_catalog/bindings/document.lm2#L73136):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1056)

  Source: [netcdf.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1483) · [LMX adapter: document.lm2:73119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73119) · [netcdf.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1486) · [LMX adapter: document.lm2:73119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e7f60fbf9747d967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73326)

  **Call shape [`nc_put_vars_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73326):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1134)

  Source: [netcdf.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1921) · [LMX adapter: document.lm2:73309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73309) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b4e6abba1cea451b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73340)

  **Call shape [`nc_put_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L73340):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1074)

  Source: [netcdf.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1496) · [LMX adapter: document.lm2:73309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73309) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab18b33c1b4f2f53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73362)

  **Call shape [`nc_put_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L73362):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1154)

  Source: [netcdf.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1576) · [LMX adapter: document.lm2:73345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73345) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_18b6ad228f421465).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73384)

  **Call shape [`nc_put_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73384):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1174)

  Source: [netcdf.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1596) · [LMX adapter: document.lm2:73367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73367) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ade7ed717bf1a98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73406)

  **Call shape [`nc_put_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L73406):**

  ```lm2
  document\netcdf\netcdf\nc_put_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_op)
  ```

  **C implementation:** [dvarput.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1144)

  Source: [netcdf.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1566) · [LMX adapter: document.lm2:73389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73389) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5a559ab4e30553f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L84299)

  **Call shape [`ncmpi_bput_vars`](../../docs/core_catalog/bindings/document.lm2#L84299):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2920) · [LMX adapter: document.lm2:84275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84275) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_81f4d009e1335d4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84417)

  **Call shape [`ncmpi_bput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84417):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_double(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2951) · [LMX adapter: document.lm2:84399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84399) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e0a6b3b81f3cf158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84750)

  **Call shape [`ncmpi_bput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84750):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_float(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2946) · [LMX adapter: document.lm2:84732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84732) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_451e0d80a75544e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86898)

  **Call shape [`ncmpi_bput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86898):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_int(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2941) · [LMX adapter: document.lm2:86880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86880) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16d128fa8fe051f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85166)

  **Call shape [`ncmpi_bput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85166):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_long(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3029) · [LMX adapter: document.lm2:85148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85148) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4cef4d903833badf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84342)

  **Call shape [`ncmpi_bput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84342):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2956) · [LMX adapter: document.lm2:84324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84324) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_476677ef96c78eae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85266)

  **Call shape [`ncmpi_bput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85266):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_schar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2926) · [LMX adapter: document.lm2:85248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85248) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8122db79851d2a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87081)

  **Call shape [`ncmpi_bput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87081):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_short(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2936) · [LMX adapter: document.lm2:87063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87063) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fc61fc9766523df0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86119)

  **Call shape [`ncmpi_bput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86119):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_text(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2931) · [LMX adapter: document.lm2:86101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86101) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a98b1033c286c4b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87309)

  **Call shape [`ncmpi_bput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87309):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3014) · [LMX adapter: document.lm2:87291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87291) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b387de7ec3ba1427).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85858)

  **Call shape [`ncmpi_bput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85858):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_uint(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3024) · [LMX adapter: document.lm2:85840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85840) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7f181af7901640b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87445)

  **Call shape [`ncmpi_bput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87445):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3034) · [LMX adapter: document.lm2:87427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87427) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_683175096c5a5189).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86719)

  **Call shape [`ncmpi_bput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86719):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3019) · [LMX adapter: document.lm2:86701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86701) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_65baa80daaa3ce76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L84319)

  Begin {iput,iget,bput}_vars

  **Call shape [`ncmpi_iput_vars`](../../docs/core_catalog/bindings/document.lm2#L84319):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars(input_ncid input_varid input_start input_count input_stride input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2836) · [LMX adapter: document.lm2:84275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84275) · [pnetcdf.h.in:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2839) · [LMX adapter: document.lm2:84275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84275)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a89aa74bf22da588).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84432)

  **Call shape [`ncmpi_iput_vars_double`](../../docs/core_catalog/bindings/document.lm2#L84432):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_double(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2870) · [LMX adapter: document.lm2:84399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84399) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e4ad294d55bc9885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84765)

  **Call shape [`ncmpi_iput_vars_float`](../../docs/core_catalog/bindings/document.lm2#L84765):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_float(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2865) · [LMX adapter: document.lm2:84732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84732) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3af78c316b400c0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86913)

  **Call shape [`ncmpi_iput_vars_int`](../../docs/core_catalog/bindings/document.lm2#L86913):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_int(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2860) · [LMX adapter: document.lm2:86880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86880) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3eb507d744c61b66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85181)

  **Call shape [`ncmpi_iput_vars_long`](../../docs/core_catalog/bindings/document.lm2#L85181):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_long(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2979) · [LMX adapter: document.lm2:85148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85148) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9ec8219ce40f6e1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84357)

  **Call shape [`ncmpi_iput_vars_longlong`](../../docs/core_catalog/bindings/document.lm2#L84357):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_longlong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2875) · [LMX adapter: document.lm2:84324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84324) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3c411446a6252c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85281)

  **Call shape [`ncmpi_iput_vars_schar`](../../docs/core_catalog/bindings/document.lm2#L85281):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_schar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2845) · [LMX adapter: document.lm2:85248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85248) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c6bf903e4530f505).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87096)

  **Call shape [`ncmpi_iput_vars_short`](../../docs/core_catalog/bindings/document.lm2#L87096):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_short(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2855) · [LMX adapter: document.lm2:87063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87063) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6ac3e7c0dd5b8f00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86134)

  **Call shape [`ncmpi_iput_vars_text`](../../docs/core_catalog/bindings/document.lm2#L86134):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_text(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2850) · [LMX adapter: document.lm2:86101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86101) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_18f6036896c9a662).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87325)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_vars_uchar`](../../docs/core_catalog/bindings/document.lm2#L87325):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uchar(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2961) · [LMX adapter: document.lm2:87291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87291) · [pnetcdf.h.in:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2964) · [LMX adapter: document.lm2:87291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a18293b6f2a0599c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85873)

  **Call shape [`ncmpi_iput_vars_uint`](../../docs/core_catalog/bindings/document.lm2#L85873):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_uint(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2974) · [LMX adapter: document.lm2:85840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85840) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f596b76f3fcf2ca0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87460)

  **Call shape [`ncmpi_iput_vars_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87460):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ulonglong(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2984) · [LMX adapter: document.lm2:87427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87427) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4973bd3e57d0d5ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86734)

  **Call shape [`ncmpi_iput_vars_ushort`](../../docs/core_catalog/bindings/document.lm2#L86734):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_vars_ushort(input_ncid input_varid input_start input_count input_stride input_op input_req)
  ```

  Source: [pnetcdf.h.in:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2969) · [LMX adapter: document.lm2:86701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86701) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f314eb337f4d9cde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Mapping a block in memory

imap specifies per-axis element spacing in memory, separately from file strides.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `memtype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `op`, `value0` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `start`, `count`, `startp`, `countp` | Indexp/start selects 0-based initial coordinates; count gives elements along each axis. Varn uses num starts/counts pairs; mget/mput uses num entries in varids. |
| `stride`, `imap`, `imapp`, `stridep` | Stride sets spacing in file coordinates. Imap sets per-axis memory spacing in element units, not bytes; array forms correspond to individual variables. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72884)

  This function only does anything for netcdf-3 files.

  **Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

  **Call shape [`NC_NOTNC3_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72884):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC3_put_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
  ```

  <a id="worked-capi_e4bdd0f8ad60c9ba"></a>
  **LMX example · `NC_NOTNC3_put_varm`**

  Compare the result of `NC_NOTNC3_put_varm` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\netcdf\netcdf\NC_NOTNC3_put_varm(ncid varid start edges stride imapp value0 memtype)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dnotnc3.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-51)

  Source: [dnotnc3.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc3.c&lang=en#line-35) · [netcdf_dispatch.h.in:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-246) · [LMX adapter: document.lm2:72866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e4bdd0f8ad60c9ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72537)

  Write mapped slices of an array of values.

  **Call shape [`nc_put_varm`](../../docs/core_catalog/bindings/document.lm2#L72537):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1243)

  Source: [netcdf.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-935) · [LMX adapter: document.lm2:72518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72518) · [netcdf.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-937) · [LMX adapter: document.lm2:72518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6d48329350e69b9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72790)

  **Call shape [`nc_put_varm_double`](../../docs/core_catalog/bindings/document.lm2#L72790):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1320)

  Source: [netcdf.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1689) · [LMX adapter: document.lm2:72772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72772) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1427550fef33cabf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72656)

  **Call shape [`nc_put_varm_float`](../../docs/core_catalog/bindings/document.lm2#L72656):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1310)

  Source: [netcdf.h:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1679) · [LMX adapter: document.lm2:72638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72638) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_524bf85180a8e6d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L72727)

  **Call shape [`nc_put_varm_int`](../../docs/core_catalog/bindings/document.lm2#L72727):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1290)

  Source: [netcdf.h:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1659) · [LMX adapter: document.lm2:72709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72709) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_60016076b4bbc8a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72955)

  **Call shape [`nc_put_varm_long`](../../docs/core_catalog/bindings/document.lm2#L72955):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1300)

  Source: [netcdf.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1669) · [LMX adapter: document.lm2:72937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72937) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ffb52f692b54d4e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L72861)

  **Call shape [`nc_put_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L72861):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1360)

  Source: [netcdf.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1719) · [LMX adapter: document.lm2:72843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72843) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_58d8832afaedb96f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73026)

  **Call shape [`nc_put_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L73026):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1260)

  Source: [netcdf.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1639) · [LMX adapter: document.lm2:73008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73008) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_175f4b593dea77ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73451)

  **Call shape [`nc_put_varm_short`](../../docs/core_catalog/bindings/document.lm2#L73451):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1280)

  Source: [netcdf.h:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1649) · [LMX adapter: document.lm2:73433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73433) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_31ae203d94245f99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72440)

  **Call shape [`nc_put_varm_string`](../../docs/core_catalog/bindings/document.lm2#L72440):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1380)

  Source: [netcdf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1739) · [LMX adapter: document.lm2:72422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72422) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6e62221957414c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72979)

  Begin {put,get}_varm

  **Call shape [`nc_put_varm_text`](../../docs/core_catalog/bindings/document.lm2#L72979):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1251)

  Source: [netcdf.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1616) · [LMX adapter: document.lm2:72960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72960) · [netcdf.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1619) · [LMX adapter: document.lm2:72960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72960)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_54c7354e2366437e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73050)

  **Call shape [`nc_put_varm_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73050):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1330)

  Source: [netcdf.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1929) · [LMX adapter: document.lm2:73031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73031) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_85a7c08085c194a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73066)

  **Call shape [`nc_put_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L73066):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1270)

  Source: [netcdf.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1629) · [LMX adapter: document.lm2:73031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73031) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f84c178b3dcc7273).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72609)

  **Call shape [`nc_put_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L72609):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1350)

  Source: [netcdf.h:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1709) · [LMX adapter: document.lm2:72590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72590) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4561601d1b3a8a95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72814)

  **Call shape [`nc_put_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72814):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1370)

  Source: [netcdf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1729) · [LMX adapter: document.lm2:72795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72795) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_260a51b0ca474002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72680)

  **Call shape [`nc_put_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L72680):**

  ```lm2
  document\netcdf\netcdf\nc_put_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
  ```

  **C implementation:** [dvarput.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1340)

  Source: [netcdf.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1699) · [LMX adapter: document.lm2:72661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72661) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9e1dcccbf8c75443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L85434)

  **Call shape [`ncmpi_bput_varm`](../../docs/core_catalog/bindings/document.lm2#L85434):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3128) · [LMX adapter: document.lm2:85408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85408) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_72120e885fe2f110).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85051)

  **Call shape [`ncmpi_bput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85051):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3159) · [LMX adapter: document.lm2:85031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85031) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e74429780c8db077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85093)

  **Call shape [`ncmpi_bput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85093):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3154) · [LMX adapter: document.lm2:85073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85073) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_88e121230bbf6071).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84939)

  **Call shape [`ncmpi_bput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84939):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3149) · [LMX adapter: document.lm2:84919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84919) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0e5b706cecaad9e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86656)

  **Call shape [`ncmpi_bput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86656):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3241) · [LMX adapter: document.lm2:86636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86636) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_173d0afbc482baf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84457)

  **Call shape [`ncmpi_bput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84457):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3164) · [LMX adapter: document.lm2:84437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84437) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_59bbd7fb05a342c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86159)

  **Call shape [`ncmpi_bput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86159):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3134) · [LMX adapter: document.lm2:86139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86139) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3eee8af9099d1860).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84860)

  **Call shape [`ncmpi_bput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84860):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3144) · [LMX adapter: document.lm2:84840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84840) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_dd50f35baa9e1186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86938)

  **Call shape [`ncmpi_bput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86938):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3139) · [LMX adapter: document.lm2:86918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86918) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7851fe71417a62a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87040)

  **Call shape [`ncmpi_bput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87040):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3223) · [LMX adapter: document.lm2:87020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87020) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b8b42c7e6b0b1067).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86317)

  **Call shape [`ncmpi_bput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86317):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3235) · [LMX adapter: document.lm2:86297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86297) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_75779c0b5b87360c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87485)

  **Call shape [`ncmpi_bput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87485):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3246) · [LMX adapter: document.lm2:87465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87465) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7e392ba4b673010f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86415)

  **Call shape [`ncmpi_bput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86415):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3229) · [LMX adapter: document.lm2:86395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86395) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6592220b351ccedc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L85456)

  Begin {iput,iget,bput}_varm

  **Call shape [`ncmpi_iput_varm`](../../docs/core_catalog/bindings/document.lm2#L85456):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm(input_ncid input_varid input_start input_count input_stride input_imap input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3042) · [LMX adapter: document.lm2:85408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85408) · [pnetcdf.h.in:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3045) · [LMX adapter: document.lm2:85408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85408)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f14d13823e960fcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85068)

  **Call shape [`ncmpi_iput_varm_double`](../../docs/core_catalog/bindings/document.lm2#L85068):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_double(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3077) · [LMX adapter: document.lm2:85031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85031) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9062faf86811986e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85110)

  **Call shape [`ncmpi_iput_varm_float`](../../docs/core_catalog/bindings/document.lm2#L85110):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_float(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3072) · [LMX adapter: document.lm2:85073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-85073) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9972d62d98659cef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84956)

  **Call shape [`ncmpi_iput_varm_int`](../../docs/core_catalog/bindings/document.lm2#L84956):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_int(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3067) · [LMX adapter: document.lm2:84919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84919) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c173c77e4fa37f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86673)

  **Call shape [`ncmpi_iput_varm_long`](../../docs/core_catalog/bindings/document.lm2#L86673):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_long(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3187) · [LMX adapter: document.lm2:86636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86636) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_99df27f8d3f2b2fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84474)

  **Call shape [`ncmpi_iput_varm_longlong`](../../docs/core_catalog/bindings/document.lm2#L84474):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_longlong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3082) · [LMX adapter: document.lm2:84437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84437) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8765d449d0a3e12f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86176)

  **Call shape [`ncmpi_iput_varm_schar`](../../docs/core_catalog/bindings/document.lm2#L86176):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_schar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3051) · [LMX adapter: document.lm2:86139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86139) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_399ef0ea3e97df79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84877)

  **Call shape [`ncmpi_iput_varm_short`](../../docs/core_catalog/bindings/document.lm2#L84877):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_short(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3062) · [LMX adapter: document.lm2:84840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-84840) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a18d414551dfa268).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86955)

  **Call shape [`ncmpi_iput_varm_text`](../../docs/core_catalog/bindings/document.lm2#L86955):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_text(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3057) · [LMX adapter: document.lm2:86918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86918) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c205a40b29f96c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87058)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_varm_uchar`](../../docs/core_catalog/bindings/document.lm2#L87058):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uchar(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3169) · [LMX adapter: document.lm2:87020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87020) · [pnetcdf.h.in:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3172) · [LMX adapter: document.lm2:87020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87020)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_39a0f3a42032abbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86334)

  **Call shape [`ncmpi_iput_varm_uint`](../../docs/core_catalog/bindings/document.lm2#L86334):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_uint(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3182) · [LMX adapter: document.lm2:86297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86297) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_835ecadd2c6d0555).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87502)

  **Call shape [`ncmpi_iput_varm_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L87502):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ulonglong(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3192) · [LMX adapter: document.lm2:87465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-87465) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_01f5f9975ae81e52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86432)

  **Call shape [`ncmpi_iput_varm_ushort`](../../docs/core_catalog/bindings/document.lm2#L86432):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_varm_ushort(input_ncid input_varid input_start input_count input_stride input_imap input_op input_req)
  ```

  Source: [pnetcdf.h.in:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-3177) · [LMX adapter: document.lm2:86395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-86395) · [pnetcdf.m4:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2a8691f3d2d09c94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Whole variables

PnetCDF _all variants are collective; iget/iput return requests for later completion.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `op` | Write source: a value buffer or buffer array. The typed variant specifies the source elements’ in-memory representation. |
| `bufcount`, `buftype` | Generic PnetCDF interfaces describe memory using a count and MPI datatype; filetype defines file placement for vard. |
| `req` | Receives a nonblocking request ID to pass to wait/wait_all. Retain the request’s buffer until completion. |

- [`document\netcdf\nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L74663)

  Write entire var of any type.

  **Call shape [`nc_put_var`](../../docs/core_catalog/bindings/document.lm2#L74663):**

  ```lm2
  document\netcdf\netcdf\nc_put_var(input_ncid input_varid input_op)
  ```

  <a id="worked-capi_fbb74916c051a8c7"></a>
  **LMX example · `nc_put_var`**

  Check whether `nc_put_var` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\nc_put_var(ncid varid op), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvarput.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-922)

  Source: [netcdf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-896) · [LMX adapter: document.lm2:74654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74654) · [netcdf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-898) · [LMX adapter: document.lm2:74654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74654)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fbb74916c051a8c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L71927)

  **Call shape [`nc_put_var_double`](../../docs/core_catalog/bindings/document.lm2#L71927):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_double(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-970)

  Source: [netcdf.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1794) · [LMX adapter: document.lm2:71919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71919) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1242e5a89d5a12ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L71940)

  **Call shape [`nc_put_var_float`](../../docs/core_catalog/bindings/document.lm2#L71940):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_float(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-964)

  Source: [netcdf.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1788) · [LMX adapter: document.lm2:71932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71932) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0b6619bd583fc5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L71953)

  **Call shape [`nc_put_var_int`](../../docs/core_catalog/bindings/document.lm2#L71953):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_int(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-952)

  Source: [netcdf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1776) · [LMX adapter: document.lm2:71945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71945) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2efa108038890ad2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

  <a id="scenario-more_data_netcdf_values"></a>
  **Store measurements in classic netCDF**

  Define a sample dimension of length three and an integer readings variable. nc_enddef switches from defining the file structure to writing values.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_netcdf.lm2"

  NetcdfValues:
      return: int
      run:
          int: file dimension variable
          [3]int:
              input := [5, 10, 15]
              output
          Standard\assert(document\netcdf\nc_create("readings.nc", NetcdfNative\NC_CLOBBER(), @file) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_def_dim(file, "sample", 3, @dimension) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_def_var(file, "readings", NetcdfNative\NC_INT(), 1, @dimension, @variable) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_enddef(file) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_put_var_int(file, variable, @input[0]) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_close(file) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_open("readings.nc", NetcdfNative\NC_NOWRITE(), @file) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_inq_varid(file, "readings", @variable) = NetcdfNative\NC_NOERR())
          Standard\assert(document\netcdf\nc_get_var_int(file, variable, @output[0]) = NetcdfNative\NC_NOERR())
          Standard\assert(Standard\memcmp(@input[0], @output[0], 3 * sizeof(input[0])) = 0)
          Standard\assert(document\netcdf\nc_close(file) = NetcdfNative\NC_NOERR() && Standard\remove("readings.nc") = 0)
          Standard\puts("netCDF readings: 5, 10, 15")
          return: 0
  ```

  Reopening finds the variable by name and restores 5, 10, 15. Compare the arrays, then close and delete the file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_netcdf_values.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_netcdf_values.lm3&lang=en&ref=main#line-1)

- [`document\netcdf\nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L71966)

  **Call shape [`nc_put_var_long`](../../docs/core_catalog/bindings/document.lm2#L71966):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_long(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-958)

  Source: [netcdf.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1782) · [LMX adapter: document.lm2:71958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71958) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ecc50dd14c949114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72119)

  **Call shape [`nc_put_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L72119):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_longlong(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-994)

  Source: [netcdf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1812) · [LMX adapter: document.lm2:72111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72111) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7006effbc3cf1be1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L72132)

  **Call shape [`nc_put_var_schar`](../../docs/core_catalog/bindings/document.lm2#L72132):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_schar(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-934)

  Source: [netcdf.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1764) · [LMX adapter: document.lm2:72124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72124) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_475a97cb4a6fdeaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L72145)

  **Call shape [`nc_put_var_short`](../../docs/core_catalog/bindings/document.lm2#L72145):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_short(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-946)

  Source: [netcdf.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1770) · [LMX adapter: document.lm2:72137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72137) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ac76c64d3b9296dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L71491)

  **Call shape [`nc_put_var_string`](../../docs/core_catalog/bindings/document.lm2#L71491):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_string(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1006)

  Source: [netcdf.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1824) · [LMX adapter: document.lm2:71483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71483) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f740ee1176140d21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L71086)

  Begin {put,get}_var

  **Call shape [`nc_put_var_text`](../../docs/core_catalog/bindings/document.lm2#L71086):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_text(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-928)

  Source: [netcdf.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1749) · [LMX adapter: document.lm2:71077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71077) · [netcdf.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1752) · [LMX adapter: document.lm2:71077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71077)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5890863367ed3b36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74599)

  **Call shape [`nc_put_var_ubyte`](../../docs/core_catalog/bindings/document.lm2#L74599):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ubyte(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-976)

  Source: [netcdf.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1937) · [LMX adapter: document.lm2:74590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74590) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c8b8bccd2667545f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L74607)

  **Call shape [`nc_put_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L74607):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uchar(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-940)

  Source: [netcdf.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1758) · [LMX adapter: document.lm2:74590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74590) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_35f6559489961d68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L74621)

  **Call shape [`nc_put_var_uint`](../../docs/core_catalog/bindings/document.lm2#L74621):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_uint(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-988)

  Source: [netcdf.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1806) · [LMX adapter: document.lm2:74612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74612) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_090f058fefb61fd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74635)

  **Call shape [`nc_put_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L74635):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ulonglong(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-1000)

  Source: [netcdf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1818) · [LMX adapter: document.lm2:74626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74626) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec372efccb0ca21b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L74649)

  **Call shape [`nc_put_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L74649):**

  ```lm2
  document\netcdf\netcdf\nc_put_var_ushort(input_ncid input_varid input_op)
  ```

  **C implementation:** [dvarput.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarput.c&lang=en#line-982)

  Source: [netcdf.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1800) · [LMX adapter: document.lm2:74640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74640) · [dvarget.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarget.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b4c06a52b498625a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L80265)

  **Call shape [`ncmpi_bput_var`](../../docs/core_catalog/bindings/document.lm2#L80265):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var(input_ncid input_varid input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2588) · [LMX adapter: document.lm2:80248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80248) · [var_getput.m4:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/var_getput.m4#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_119393e41b132389).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79751)

  **Call shape [`ncmpi_bput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79751):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_double(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2607) · [LMX adapter: document.lm2:79740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79740) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91cea71f013a7f1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79796)

  **Call shape [`ncmpi_bput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79796):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_float(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2604) · [LMX adapter: document.lm2:79785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79785) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_03b2b3e1f3a652df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79841)

  **Call shape [`ncmpi_bput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79841):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_int(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2601) · [LMX adapter: document.lm2:79830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79830) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_486d7629e115fda4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79886)

  **Call shape [`ncmpi_bput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79886):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_long(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2656) · [LMX adapter: document.lm2:79875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79875) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b494e186d074360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79931)

  **Call shape [`ncmpi_bput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79931):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_longlong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2610) · [LMX adapter: document.lm2:79920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79920) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ee1d71415845e46f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79976)

  **Call shape [`ncmpi_bput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79976):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_schar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2592) · [LMX adapter: document.lm2:79965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79965) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1b2d85e0ddadba8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80021)

  **Call shape [`ncmpi_bput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80021):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_short(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2598) · [LMX adapter: document.lm2:80010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80010) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e2c480355caab966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79545)

  **Call shape [`ncmpi_bput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79545):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_text(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2595) · [LMX adapter: document.lm2:79534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79534) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c91eb8128f270e18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80067)

  **Call shape [`ncmpi_bput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80067):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uchar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2647) · [LMX adapter: document.lm2:80056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80056) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8bc6dd4599f6d08f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80113)

  **Call shape [`ncmpi_bput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80113):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_uint(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2653) · [LMX adapter: document.lm2:80102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80102) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_156ce377c7ef96b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80158)

  **Call shape [`ncmpi_bput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80158):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ulonglong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2659) · [LMX adapter: document.lm2:80147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80147) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_068e1f47e78e88d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80203)

  **Call shape [`ncmpi_bput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80203):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_bput_var_ushort(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2650) · [LMX adapter: document.lm2:80192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80192) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f9b6efe21676cbb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L80279)

  Begin {iput,iget,bput}_var

  **Call shape [`ncmpi_iput_var`](../../docs/core_catalog/bindings/document.lm2#L80279):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var(input_ncid input_varid input_op input_bufcount input_buftype input_req)
  ```

  Source: [pnetcdf.h.in:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2535) · [LMX adapter: document.lm2:80248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80248) · [pnetcdf.h.in:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2538) · [LMX adapter: document.lm2:80248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_671ea1884b223e23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79760)

  **Call shape [`ncmpi_iput_var_double`](../../docs/core_catalog/bindings/document.lm2#L79760):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_double(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2557) · [LMX adapter: document.lm2:79740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79740) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f369ffe235fede07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79805)

  **Call shape [`ncmpi_iput_var_float`](../../docs/core_catalog/bindings/document.lm2#L79805):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_float(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2554) · [LMX adapter: document.lm2:79785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79785) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_823241a51487afa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79850)

  **Call shape [`ncmpi_iput_var_int`](../../docs/core_catalog/bindings/document.lm2#L79850):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_int(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2551) · [LMX adapter: document.lm2:79830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79830) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7c4ec33667aa187c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79895)

  **Call shape [`ncmpi_iput_var_long`](../../docs/core_catalog/bindings/document.lm2#L79895):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_long(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2625) · [LMX adapter: document.lm2:79875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79875) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c7955a768e811bdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79940)

  **Call shape [`ncmpi_iput_var_longlong`](../../docs/core_catalog/bindings/document.lm2#L79940):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_longlong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2560) · [LMX adapter: document.lm2:79920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79920) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a8a8f18297a3e663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79985)

  **Call shape [`ncmpi_iput_var_schar`](../../docs/core_catalog/bindings/document.lm2#L79985):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_schar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2542) · [LMX adapter: document.lm2:79965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79965) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_062f1b9166e9cbe8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80030)

  **Call shape [`ncmpi_iput_var_short`](../../docs/core_catalog/bindings/document.lm2#L80030):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_short(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2548) · [LMX adapter: document.lm2:80010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80010) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_44d787fad23388c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79554)

  **Call shape [`ncmpi_iput_var_text`](../../docs/core_catalog/bindings/document.lm2#L79554):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_text(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2545) · [LMX adapter: document.lm2:79534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79534) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e6c4c4bd3f75de9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80077)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_iput_var_uchar`](../../docs/core_catalog/bindings/document.lm2#L80077):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uchar(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2613) · [LMX adapter: document.lm2:80056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80056) · [pnetcdf.h.in:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2616) · [LMX adapter: document.lm2:80056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80056)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b7eb930cd1242750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80122)

  **Call shape [`ncmpi_iput_var_uint`](../../docs/core_catalog/bindings/document.lm2#L80122):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_uint(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2622) · [LMX adapter: document.lm2:80102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80102) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_58a94560a5967373).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80167)

  **Call shape [`ncmpi_iput_var_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80167):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ulonglong(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2628) · [LMX adapter: document.lm2:80147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80147) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2cd2ded52ea533ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80212)

  **Call shape [`ncmpi_iput_var_ushort`](../../docs/core_catalog/bindings/document.lm2#L80212):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_iput_var_ushort(input_ncid input_varid input_op input_req)
  ```

  Source: [pnetcdf.h.in:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2619) · [LMX adapter: document.lm2:80192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80192) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_b0e8425cb102d0ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Variable-length data, caches and format interfaces

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `typeid1` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vlen_element`, `len`, `data`, `typeid1` | A variable-length value, its element count and data. get_vlen_element reads its contents; put_vlen_element constructs a value of the given type. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | In NC_NOTNC4_get/put_vlen_element signatures, arg1–5 corresponds to ncid, typeid1, vlen_element, len and data. Get takes len as result storage; put takes it as an element count. |

- [`document\netcdf\NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74876)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

  **Call shape [`NC_NOTNC4_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74876):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_put_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [dnotnc4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-417)

  Source: [dnotnc4.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-404) · [netcdf_dispatch.h.in:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-207) · [LMX adapter: document.lm2:74862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74862)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_75c2c788e1ed3430).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74896)

  Put or get one element in a vlen array.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad `ncid`.
  ::NC_EBADTYPE Bad type id.
  ::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
  ::NC_EHDFERR An error was reported by the HDF5 layer.
  ::NC_EPERM Attempt to write to a read-only file.

  **Call shape [`nc_put_vlen_element`](../../docs/core_catalog/bindings/document.lm2#L74896):**

  ```lm2
  document\netcdf\netcdf\nc_put_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
  ```

  <a id="worked-capi_d846a8435725ec33"></a>
  **LMX example · `nc_put_vlen_element`**

  Check whether `nc_put_vlen_element` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_put_vlen_element(ncid typeid1 vlen_element len data)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dvlen.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-150)

  Source: [dvlen.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvlen.c&lang=en#line-130) · [netcdf.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-829) · [LMX adapter: document.lm2:74880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-74880)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d846a8435725ec33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
